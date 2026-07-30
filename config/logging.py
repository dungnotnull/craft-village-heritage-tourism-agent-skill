"""
Structured logging system for craft-village-heritage-tourism.

Provides production-grade structured logging with context propagation,
performance tracking, and graceful degradation when the logging subsystem
itself fails. Loggers emit structured :class:`LogEntry` records to console
and/or file, and also broadcast a ``SYSTEM_LOG_EMIT`` hook so external
consumers (metrics, audit) can subscribe.
"""
import json
import logging
import sys
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional


class LogCategory(str, Enum):
    """Categories for structured log entries."""
    SYSTEM = "system"
    SKILL = "skill"
    SUBSKILL = "subskill"
    GATE = "gate"
    DATA = "data"
    KNOWLEDGE = "knowledge"
    ERROR = "error"
    PERFORMANCE = "performance"
    DEGRADATION = "degradation"
    API = "api"
    LLM = "llm"


class LogLevel(int, Enum):
    """Log levels aligned with the standard ``logging`` module."""
    DEBUG = logging.DEBUG
    INFO = logging.INFO
    WARNING = logging.WARNING
    ERROR = logging.ERROR
    CRITICAL = logging.CRITICAL


@dataclass
class LogEntry:
    """A structured log entry."""
    timestamp: datetime
    level: LogLevel
    category: LogCategory
    message: str
    context: Dict[str, Any] = field(default_factory=dict)
    source: str = ""
    execution_id: Optional[str] = None
    parent_id: Optional[str] = None
    duration_ms: Optional[float] = None

    def to_dict(self) -> Dict[str, Any]:
        data = asdict(self)
        data["timestamp"] = self.timestamp.isoformat()
        data["level"] = self.level.name
        data["category"] = self.category.value
        return data

    def to_json(self) -> str:
        return json.dumps(self.to_dict())

    def to_log_line(self) -> str:
        timestamp = self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        level = self.level.name.ljust(8)
        category = f"[{self.category.value}]".ljust(15)
        return f"{timestamp} | {level} | {category} | {self.message}"


@dataclass
class PerformanceMetrics:
    """Performance tracking metrics for a single operation."""
    operation_name: str
    start_time: datetime
    end_time: Optional[datetime] = None
    duration_ms: Optional[float] = None
    tokens_used: Optional[int] = None
    memory_mb: Optional[float] = None
    success: bool = True
    error_message: Optional[str] = None

    def complete(self, success: bool = True, error_message: Optional[str] = None) -> None:
        """Mark the operation complete and compute duration."""
        self.end_time = datetime.utcnow()
        self.duration_ms = (self.end_time - self.start_time).total_seconds() * 1000.0
        self.success = success
        self.error_message = error_message


class StructuredLogger:
    """Structured logger with context and performance tracking."""

    def __init__(
        self,
        name: str,
        level: LogLevel = LogLevel.INFO,
        log_file: Optional[Path] = None,
        enable_console: bool = True,
    ) -> None:
        self.name = name
        self.level = level
        self.log_file = log_file
        self.enable_console = enable_console
        self._execution_id: Optional[str] = None
        self._parent_id: Optional[str] = None
        self._context: Dict[str, Any] = {}
        self._performance_metrics: List[PerformanceMetrics] = []

        self._logger = logging.getLogger(name)
        self._logger.setLevel(level.value)
        self._logger.handlers.clear()
        self._logger.propagate = False

        if enable_console:
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setLevel(level.value)
            console_handler.setFormatter(
                logging.Formatter(
                    "%(asctime)s | %(levelname)-8s | %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S",
                )
            )
            self._logger.addHandler(console_handler)

        if log_file:
            try:
                log_file.parent.mkdir(parents=True, exist_ok=True)
                file_handler = logging.FileHandler(log_file, encoding="utf-8")
                file_handler.setLevel(level.value)
                file_handler.setFormatter(
                    logging.Formatter(
                        "%(asctime)s | %(levelname)-8s | %(message)s",
                        datefmt="%Y-%m-%d %H:%M:%S",
                    )
                )
                self._logger.addHandler(file_handler)
            except Exception:
                # File logging is best-effort; console still works.
                pass

    def set_execution_context(self, execution_id: str, parent_id: Optional[str] = None) -> None:
        """Set correlation identifiers for cross-component log linkage."""
        self._execution_id = execution_id
        self._parent_id = parent_id

    def add_context(self, key: str, value: Any) -> None:
        self._context[key] = value

    def remove_context(self, key: str) -> None:
        self._context.pop(key, None)

    def clear_context(self) -> None:
        self._context.clear()

    def _create_entry(self, level: LogLevel, category: LogCategory, message: str, **context: Any) -> LogEntry:
        merged = {**self._context, **context}
        return LogEntry(
            timestamp=datetime.utcnow(),
            level=level,
            category=category,
            message=message,
            context=merged,
            source=self.name,
            execution_id=self._execution_id,
            parent_id=self._parent_id,
        )

    def log(self, level: LogLevel, category: LogCategory, message: str, **context: Any) -> None:
        """Log a message at the specified level (no-op if below threshold)."""
        if level.value < self.level.value:
            return
        entry = self._create_entry(level, category, message, **context)
        log_method = {
            LogLevel.DEBUG: self._logger.debug,
            LogLevel.INFO: self._logger.info,
            LogLevel.WARNING: self._logger.warning,
            LogLevel.ERROR: self._logger.error,
            LogLevel.CRITICAL: self._logger.critical,
        }.get(level, self._logger.info)
        log_method(entry.to_log_line())
        try:
            from .hooks import HookEvent, get_hook_registry
            get_hook_registry().emit(
                HookEvent.SYSTEM_LOG_EMIT,
                log_entry=entry.to_dict(),
                logger_name=self.name,
            )
        except Exception:
            pass

    def debug(self, category: LogCategory, message: str, **context: Any) -> None:
        self.log(LogLevel.DEBUG, category, message, **context)

    def info(self, category: LogCategory, message: str, **context: Any) -> None:
        self.log(LogLevel.INFO, category, message, **context)

    def warning(self, category: LogCategory, message: str, **context: Any) -> None:
        self.log(LogLevel.WARNING, category, message, **context)

    def error(self, category: LogCategory, message: str, **context: Any) -> None:
        self.log(LogLevel.ERROR, category, message, **context)

    def critical(self, category: LogCategory, message: str, **context: Any) -> None:
        self.log(LogLevel.CRITICAL, category, message, **context)

    @contextmanager
    def performance_tracking(self, operation_name: str) -> Iterator[PerformanceMetrics]:
        """Context manager tracking the duration and success of an operation."""
        metrics = PerformanceMetrics(operation_name=operation_name, start_time=datetime.utcnow())
        self._performance_metrics.append(metrics)
        try:
            yield metrics
            metrics.complete(success=True)
        except Exception as exc:
            metrics.complete(success=False, error_message=str(exc))
            self.error(
                LogCategory.PERFORMANCE,
                f"Operation failed: {operation_name}",
                error=str(exc),
                duration_ms=metrics.duration_ms,
            )
            raise

    def get_performance_metrics(self, operation_name: Optional[str] = None) -> List[Dict[str, Any]]:
        metrics = self._performance_metrics
        if operation_name:
            metrics = [m for m in metrics if m.operation_name == operation_name]
        return [asdict(m) for m in metrics]

    def clear_performance_metrics(self) -> None:
        self._performance_metrics.clear()


class LoggerManager:
    """Manages multiple named loggers."""

    def __init__(self) -> None:
        self._loggers: Dict[str, StructuredLogger] = {}

    def get_logger(
        self,
        name: str,
        level: Optional[LogLevel] = None,
        log_file: Optional[Path] = None,
        enable_console: Optional[bool] = None,
    ) -> StructuredLogger:
        if name not in self._loggers:
            from . import get_config
            config = get_config()
            if level is None:
                level = config.log_level
            # Reconcile the str-based LogLevel from config/__init__.py with this
            # module's int-based LogLevel (which mirrors the standard logging module).
            if not isinstance(level, LogLevel) or not isinstance(level.value, int):
                try:
                    level = LogLevel[level.name]
                except Exception:
                    level = LogLevel.INFO
            if log_file is None:
                log_file = config.log_file
            if enable_console is None:
                enable_console = config.enable_console_logging
            self._loggers[name] = StructuredLogger(
                name=name, level=level, log_file=log_file, enable_console=enable_console
            )
        return self._loggers[name]

    def get_all_performance_metrics(self) -> Dict[str, List[Dict[str, Any]]]:
        return {name: logger.get_performance_metrics() for name, logger in self._loggers.items()}


_logger_manager: Optional[LoggerManager] = None


def get_logger_manager() -> LoggerManager:
    """Return the global logger manager (lazy singleton)."""
    global _logger_manager
    if _logger_manager is None:
        _logger_manager = LoggerManager()
    return _logger_manager


def get_logger(name: str = "default") -> StructuredLogger:
    """Return a named structured logger."""
    return get_logger_manager().get_logger(name)


def reset_logger_manager() -> None:
    """Reset the global logger manager (mainly for testing)."""
    global _logger_manager
    _logger_manager = None