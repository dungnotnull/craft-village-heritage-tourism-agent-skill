"""
Configuration management for craft-village-heritage-tourism.
Provides type-safe configuration with environment variable support,
LLM parameters, and system-wide feature flags.

This module is the single source of truth for runtime configuration of the
Craft-Village Heritage Tourism & Living Culture harness. All other modules
(importing ``tools``, ``scripts``, or skill runtimes) resolve their settings
through :func:`get_config` so that environment overrides, feature flags, and
validation logic stay centralized and consistent.
"""
import os
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Set


class LogLevel(str, Enum):
    """Logging levels for the system."""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class FeatureFlag(str, Enum):
    """Feature flags controlling system capabilities.

    Flags are toggled via the ``FEATURE_FLAGS`` environment variable
    (comma-separated list of enum values) or programmatically through
    :meth:`SystemConfig.enable_feature` / :meth:`SystemConfig.disable_feature`.
    """
    ENABLE_WEB_SEARCH = "enable_web_search"
    ENABLE_SEMANTIC_SCHOLAR = "enable_semantic_scholar"
    ENABLE_ARXIV_CRAWL = "enable_arxiv_crawl"
    ENABLE_RSS_FEEDS = "enable_rss_feeds"
    ENABLE_AUTO_UPDATE = "enable_auto_update"
    ENABLE_GRACEFUL_DEGRADATION = "enable_graceful_degradation"
    ENABLE_STRICT_MODE = "enable_strict_mode"
    ENABLE_COMMUNITY_BENEFIT_CHECK = "enable_community_benefit_check"
    ENABLE_CARRYING_CAPACITY_MODEL = "enable_carrying_capacity_model"


@dataclass(frozen=True)
class LLMConfig:
    """Configuration for LLM interactions.

    Token-aware defaults keep context window usage bounded: a moderate
    ``max_tokens`` ceiling, low temperature for evidence-grounded answers,
    and bounded retries with exponential backoff.
    """
    model_name: str = "claude-opus-4-7"
    temperature: float = 0.3
    max_tokens: int = 4096
    timeout_seconds: int = 120
    max_retries: int = 3
    retry_delay_seconds: float = 1.0
    # Context-window budgeting: reserve headroom for evidence + knowledge payload
    context_window_tokens: int = 200000
    reserved_output_tokens: int = 4096


@dataclass(frozen=True)
class CrawlConfig:
    """Configuration for the knowledge crawling pipeline."""
    max_results_per_source: int = 10
    max_new_entries_per_run: int = 20
    crawl_timeout_seconds: int = 30
    dedup_method: str = "sha256"
    scoring_weights: Dict[str, float] = field(default_factory=lambda: {
        "recency": 0.4,
        "keyword_relevance": 0.4,
        "citation_count": 0.2
    })


@dataclass(frozen=True)
class QualityGateConfig:
    """Configuration for quality-gate enforcement."""
    max_retries_per_gate: int = 2
    strict_mode: bool = False
    fail_fast: bool = False
    auto_fix_enabled: bool = True
    universal_gates: Set[str] = field(default_factory=lambda: {"U1", "U2", "U3", "U4", "U5", "U6"})
    domain_gates: Set[str] = field(default_factory=lambda: {"G1", "G2", "G3", "G4"})


@dataclass(frozen=True)
class DegradationConfig:
    """Configuration for graceful degradation levels."""
    enable_level_0: bool = True   # All primary sources reachable
    enable_level_1: bool = True   # Some primary sources fail
    enable_level_2: bool = True   # Most live sources fail
    enable_level_3: bool = True   # Required input variable missing
    enable_level_4: bool = True   # All sources and knowledge base fail
    max_fallback_depth: int = 3
    limitation_banner_required: bool = True


@dataclass
class SystemConfig:
    """Main system configuration for the craft-village heritage tourism harness."""
    project_name: str = "craft-village-heritage-tourism"
    version: str = "1.0.0"
    domain: str = "Craft-Village Heritage Tourism & Living Culture"

    # Paths
    project_root: Path = field(default_factory=lambda: Path(__file__).parent.parent)
    skills_dir: Path = field(init=False)
    tools_dir: Path = field(init=False)
    config_dir: Path = field(init=False)
    scripts_dir: Path = field(init=False)
    references_dir: Path = field(init=False)
    assets_dir: Path = field(init=False)
    tests_dir: Path = field(init=False)
    logs_dir: Path = field(init=False)

    # Sub-configurations
    llm: LLMConfig = field(default_factory=LLMConfig)
    crawl: CrawlConfig = field(default_factory=CrawlConfig)
    quality_gates: QualityGateConfig = field(default_factory=QualityGateConfig)
    degradation: DegradationConfig = field(default_factory=DegradationConfig)

    # Feature flags
    feature_flags: Set[FeatureFlag] = field(default_factory=set)

    # Logging
    log_level: LogLevel = LogLevel.INFO
    log_file: Optional[Path] = None
    enable_console_logging: bool = True

    # Language support
    supported_languages: List[str] = field(default_factory=lambda: ["en", "vi"])
    default_language: str = "en"

    def __post_init__(self) -> None:
        """Initialize derived paths from the project root."""
        if not isinstance(self.project_root, Path):
            object.__setattr__(self, "project_root", Path(self.project_root))
        root = self.project_root
        object.__setattr__(self, "skills_dir", root / "skills")
        object.__setattr__(self, "tools_dir", root / "tools")
        object.__setattr__(self, "config_dir", root / "config")
        object.__setattr__(self, "scripts_dir", root / "scripts")
        object.__setattr__(self, "references_dir", root / "references")
        object.__setattr__(self, "assets_dir", root / "assets")
        object.__setattr__(self, "tests_dir", root / "tests")
        object.__setattr__(self, "logs_dir", root / "logs")

    @classmethod
    def from_env(cls) -> "SystemConfig":
        """Create a configuration instance, applying environment overrides."""
        config = cls()

        if log_level := os.getenv("LOG_LEVEL"):
            try:
                config.log_level = LogLevel(log_level.upper())
            except ValueError:
                pass

        if log_file := os.getenv("LOG_FILE"):
            config.log_file = Path(log_file)

        flags_str = os.getenv("FEATURE_FLAGS", "")
        if flags_str:
            config.feature_flags = {
                FeatureFlag(f.strip()) for f in flags_str.split(",") if f.strip()
            }

        if model_name := os.getenv("LLM_MODEL"):
            config.llm = LLMConfig(model_name=model_name)

        if max_tokens := os.getenv("LLM_MAX_TOKENS"):
            try:
                config.llm = LLMConfig(
                    model_name=config.llm.model_name,
                    max_tokens=int(max_tokens),
                )
            except ValueError:
                pass

        if default_lang := os.getenv("DEFAULT_LANGUAGE"):
            config.default_language = default_lang

        return config

    def is_feature_enabled(self, flag: FeatureFlag) -> bool:
        """Check whether a feature flag is enabled."""
        return flag in self.feature_flags

    def enable_feature(self, flag: FeatureFlag) -> None:
        """Enable a feature flag."""
        self.feature_flags.add(flag)

    def disable_feature(self, flag: FeatureFlag) -> None:
        """Disable a feature flag."""
        self.feature_flags.discard(flag)

    def available_context_budget(self) -> int:
        """Return the token budget available for input context.

        Equals the model context window minus the reserved output tokens, so
        evidence/knowledge payloads can be sized safely before invocation.
        """
        return max(0, self.llm.context_window_tokens - self.llm.reserved_output_tokens)


# Global configuration instance
_config: Optional[SystemConfig] = None


def get_config() -> SystemConfig:
    """Return the global configuration instance (lazy singleton)."""
    global _config
    if _config is None:
        _config = SystemConfig.from_env()
    return _config


def reset_config() -> None:
    """Reset the global configuration (mainly for testing)."""
    global _config
    _config = None


def validate_config(config: SystemConfig) -> List[str]:
    """Validate a configuration and return a list of error messages (empty if valid)."""
    errors: List[str] = []

    if not config.project_root.exists():
        errors.append(f"Project root does not exist: {config.project_root}")

    if not 0 <= config.llm.temperature <= 2:
        errors.append(f"LLM temperature must be between 0 and 2, got {config.llm.temperature}")

    if config.llm.max_tokens <= 0:
        errors.append(f"LLM max_tokens must be positive, got {config.llm.max_tokens}")

    weights = config.crawl.scoring_weights
    if not abs(sum(weights.values()) - 1.0) < 0.01:
        errors.append(f"Scoring weights must sum to 1.0, got {sum(weights.values())}")

    for lang in config.supported_languages:
        if len(lang) != 2:
            errors.append(f"Language code must be 2 characters, got {lang}")

    if config.default_language not in config.supported_languages:
        errors.append(f"Default language not in supported languages: {config.default_language}")

    return errors