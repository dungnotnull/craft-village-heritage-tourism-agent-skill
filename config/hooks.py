"""
Lifecycle hooks for craft-village-heritage-tourism.

Provides event emission, state synchronization, and lifecycle management for
agent and skill execution. The hook system is intentionally generic and
reusable: skills, tools, gates, and the knowledge pipeline emit named events
through a single :class:`HookRegistry`, and any registered handler (logging,
performance monitoring, audit trail, state sync) reacts in priority order.

Design goals
------------
* Decouple cross-cutting concerns (logging, metrics, audit) from skill logic.
* Make execution observable without modifying skill files.
* Preserve shared state across a single harness run via ``HookContext.state``.
* Never let a hook failure break the core execution (errors are isolated).
"""
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional
import time


class HookEvent(str, Enum):
    """Events that can be hooked into the execution lifecycle."""
    # Skill lifecycle events
    SKILL_BEFORE_LOAD = "skill_before_load"
    SKILL_AFTER_LOAD = "skill_after_load"
    SKILL_BEFORE_EXECUTE = "skill_before_execute"
    SKILL_AFTER_EXECUTE = "skill_after_execute"
    SKILL_ON_ERROR = "skill_on_error"

    # Sub-skill events
    SUBSKILL_BEFORE_INVOKE = "subskill_before_invoke"
    SUBSKILL_AFTER_INVOKE = "subskill_after_invoke"
    SUBSKILL_ON_FAILURE = "subskill_on_failure"

    # Quality gate events
    GATE_BEFORE_CHECK = "gate_before_check"
    GATE_AFTER_CHECK = "gate_after_check"
    GATE_ON_FAILURE = "gate_on_failure"
    GATE_ON_RETRY = "gate_on_retry"

    # Data events
    DATA_BEFORE_FETCH = "data_before_fetch"
    DATA_AFTER_FETCH = "data_after_fetch"
    DATA_FETCH_ERROR = "data_fetch_error"
    DATA_BEFORE_PARSE = "data_before_parse"
    DATA_AFTER_PARSE = "data_after_parse"

    # Knowledge base events
    KNOWLEDGE_BEFORE_QUERY = "knowledge_before_query"
    KNOWLEDGE_AFTER_QUERY = "knowledge_after_query"
    KNOWLEDGE_BEFORE_UPDATE = "knowledge_before_update"
    KNOWLEDGE_AFTER_UPDATE = "knowledge_after_update"

    # Degradation events
    DEGRADATION_LEVEL_CHANGED = "degradation_level_changed"
    LIMITATION_BANNER_EMITTED = "limitation_banner_emitted"

    # Router events (chain-of-thought routing across sub-skills)
    ROUTER_BEFORE_DISPATCH = "router_before_dispatch"
    ROUTER_AFTER_DISPATCH = "router_after_dispatch"

    # System events
    SYSTEM_BEFORE_STARTUP = "system_before_startup"
    SYSTEM_AFTER_STARTUP = "system_after_startup"
    SYSTEM_BEFORE_SHUTDOWN = "system_before_shutdown"
    SYSTEM_LOG_EMIT = "system_log_emit"


class Priority(int, Enum):
    """Hook priority levels (higher = executed earlier)."""
    CRITICAL = 100
    HIGH = 75
    NORMAL = 50
    LOW = 25
    MONITOR = 0


@dataclass
class HookContext:
    """Context passed to every hook handler.

    ``metadata`` carries the event-specific payload (immutable per emission),
    while ``state`` is a shared dict that persists across handlers within one
    emit call and is merged back into the registry afterwards.
    """
    event: HookEvent
    timestamp: datetime = field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = field(default_factory=dict)
    state: Dict[str, Any] = field(default_factory=dict)

    def get(self, key: str, default: Any = None) -> Any:
        return self.metadata.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self.metadata[key] = value

    def get_state(self, key: str, default: Any = None) -> Any:
        return self.state.get(key, default)

    def set_state(self, key: str, value: Any) -> None:
        self.state[key] = value


@dataclass
class HookHandler:
    """A registered hook handler with execution statistics."""
    name: str
    event: HookEvent
    handler: Callable[[HookContext], None]
    priority: Priority = Priority.NORMAL
    enabled: bool = True
    execution_count: int = 0
    last_execution: Optional[datetime] = None
    execution_time_ms: List[float] = field(default_factory=list)

    def execute(self, context: HookContext) -> None:
        """Execute the handler, recording timing and isolating failures."""
        if not self.enabled:
            return
        start = time.perf_counter()
        try:
            self.handler(context)
            self.execution_count += 1
            self.last_execution = datetime.utcnow()
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000.0
            self.execution_time_ms.append(elapsed_ms)
            if len(self.execution_time_ms) > 100:
                self.execution_time_ms.pop(0)


class HookRegistry:
    """Central registry for all lifecycle hooks."""

    def __init__(self) -> None:
        self._handlers: Dict[HookEvent, List[HookHandler]] = {}
        self._state: Dict[str, Any] = {}
        self._event_history: List[Dict[str, Any]] = []
        self._max_history = 1000

    def register(
        self,
        name: str,
        event: HookEvent,
        handler: Callable[[HookContext], None],
        priority: Priority = Priority.NORMAL,
        enabled: bool = True,
    ) -> HookHandler:
        """Register a new hook handler for ``event``."""
        if event not in self._handlers:
            self._handlers[event] = []
        hook_handler = HookHandler(
            name=name, event=event, handler=handler, priority=priority, enabled=enabled
        )
        self._handlers[event].append(hook_handler)
        self._handlers[event].sort(key=lambda h: h.priority, reverse=True)
        return hook_handler

    def unregister(self, name: str, event: Optional[HookEvent] = None) -> bool:
        """Unregister a hook handler by name."""
        target_events = [event] if event else list(self._handlers.keys())
        for evt in target_events:
            handlers = self._handlers.get(evt, [])
            for i, handler in enumerate(handlers):
                if handler.name == name:
                    handlers.pop(i)
                    return True
        return False

    def emit(self, event: HookEvent, **metadata: Any) -> None:
        """Emit an event to all registered handlers in priority order."""
        context = HookContext(event=event, metadata=metadata)
        context.state.update(self._state)

        self._event_history.append(
            {
                "event": event.value,
                "timestamp": context.timestamp.isoformat(),
                "metadata": metadata.copy(),
            }
        )
        if len(self._event_history) > self._max_history:
            self._event_history.pop(0)

        for handler in self._handlers.get(event, []):
            try:
                handler.execute(context)
            except Exception as exc:  # isolate handler failures
                print(f"[HOOK_ERROR] {handler.name} on {event.value}: {exc}")

        # Merge shared state back into the registry
        self._state.update(context.state)

    def get_handlers(self, event: HookEvent) -> List[HookHandler]:
        """Return all handlers for a specific event (copy)."""
        return list(self._handlers.get(event, []))

    def enable_handler(self, name: str, enabled: bool = True) -> bool:
        """Enable or disable a handler by name."""
        for handlers in self._handlers.values():
            for handler in handlers:
                if handler.name == name:
                    handler.enabled = enabled
                    return True
        return False

    def get_handler_stats(self, name: str) -> Optional[Dict[str, Any]]:
        """Return statistics for a specific handler."""
        for handlers in self._handlers.values():
            for handler in handlers:
                if handler.name == name:
                    times = handler.execution_time_ms
                    return {
                        "name": handler.name,
                        "event": handler.event.value,
                        "priority": handler.priority.value,
                        "enabled": handler.enabled,
                        "execution_count": handler.execution_count,
                        "last_execution": handler.last_execution.isoformat() if handler.last_execution else None,
                        "avg_execution_time_ms": sum(times) / len(times) if times else 0,
                        "min_execution_time_ms": min(times) if times else 0,
                        "max_execution_time_ms": max(times) if times else 0,
                    }
        return None

    def get_event_history(self, event: Optional[HookEvent] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Return event history, optionally filtered by event type."""
        if event:
            history = [e for e in self._event_history if e["event"] == event.value]
        else:
            history = list(self._event_history)
        return history[-limit:]


# Global hook registry
_hook_registry: Optional[HookRegistry] = None


def get_hook_registry() -> HookRegistry:
    """Return the global hook registry (lazy singleton)."""
    global _hook_registry
    if _hook_registry is None:
        _hook_registry = HookRegistry()
    return _hook_registry


def reset_hook_registry() -> None:
    """Reset the global hook registry (mainly for testing)."""
    global _hook_registry
    _hook_registry = None


# Built-in hook handlers --------------------------------------------------

def _logging_hook(context: HookContext) -> None:
    """Default logging hook for diagnostic events."""
    from . import get_config
    config = get_config()
    if config.log_level.value in ("DEBUG", "INFO"):
        print(f"[HOOK] {context.event.value}: {context.metadata}")


def _performance_monitoring_hook(context: HookContext) -> None:
    """Record performance markers for skill execution events."""
    context.set_state(f"_start_{context.event.value}", context.timestamp)


def _audit_trail_hook(context: HookContext) -> None:
    """Persist critical event metadata to an audit trail on disk.

    Failures here are non-fatal; the audit trail is best-effort so it never
    blocks harness execution.
    """
    if context.event not in (
        HookEvent.GATE_ON_FAILURE,
        HookEvent.SUBSKILL_ON_FAILURE,
        HookEvent.DATA_FETCH_ERROR,
        HookEvent.DEGRADATION_LEVEL_CHANGED,
        HookEvent.LIMITATION_BANNER_EMITTED,
    ):
        return
    try:
        from . import get_config
        config = get_config()
        logs_dir = config.logs_dir
        logs_dir.mkdir(parents=True, exist_ok=True)
        audit_path: Path = logs_dir / "audit_trail.log"
        line = f"{context.timestamp.isoformat()} | {context.event.value} | {context.metadata}\n"
        with audit_path.open("a", encoding="utf-8") as fh:
            fh.write(line)
    except Exception:
        # Audit trail must never break execution.
        pass


def register_default_hooks() -> None:
    """Register built-in hooks for monitoring, logging, and audit."""
    registry = get_hook_registry()

    critical_events = [
        HookEvent.SKILL_ON_ERROR,
        HookEvent.SUBSKILL_ON_FAILURE,
        HookEvent.GATE_ON_FAILURE,
        HookEvent.DATA_FETCH_ERROR,
        HookEvent.DEGRADATION_LEVEL_CHANGED,
        HookEvent.LIMITATION_BANNER_EMITTED,
    ]
    for event in critical_events:
        registry.register("default_logging", event, _logging_hook, priority=Priority.LOW)
        registry.register("audit_trail", event, _audit_trail_hook, priority=Priority.HIGH)

    perf_events = [
        HookEvent.SKILL_BEFORE_EXECUTE,
        HookEvent.SKILL_AFTER_EXECUTE,
        HookEvent.SUBSKILL_BEFORE_INVOKE,
        HookEvent.SUBSKILL_AFTER_INVOKE,
        HookEvent.ROUTER_BEFORE_DISPATCH,
        HookEvent.ROUTER_AFTER_DISPATCH,
    ]
    for event in perf_events:
        registry.register("performance_monitor", event, _performance_monitoring_hook, priority=Priority.MONITOR)