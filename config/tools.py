"""
Tool schema definitions and execution handlers for craft-village-heritage-tourism.

Provides rich, schema-validated tool definitions plus execution handlers that
agents can dynamically invoke through the :class:`ToolRegistry`. Each tool
declares its parameters, validates inputs at the boundary, emits lifecycle
hooks before/after execution, and returns a structured :class:`ToolResult`.

Domain-specific tools implement real computations (carrying-capacity modeling,
community-benefit scoring, experience-design heuristics) so they are usable as
grounding primitives by ``sub-core-analysis`` rather than empty stubs.
"""
import math
import re
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple, Union


class ToolCategory(str, Enum):
    """Categories of tools available to agents."""
    DATA_FETCH = "data_fetch"
    DATA_PROCESS = "data_process"
    KNOWLEDGE_QUERY = "knowledge_query"
    ANALYSIS = "analysis"
    VALIDATION = "validation"
    OUTPUT = "output"
    SYSTEM = "system"


class ParameterType(str, Enum):
    """Parameter data types."""
    STRING = "string"
    INTEGER = "integer"
    FLOAT = "float"
    BOOLEAN = "boolean"
    ARRAY = "array"
    OBJECT = "object"
    ANY = "any"


@dataclass
class ToolParameter:
    """Definition of a single tool parameter with validation rules."""
    name: str
    type: ParameterType
    description: str
    required: bool = False
    default: Any = None
    enum: Optional[List[Any]] = None
    min: Optional[Union[int, float]] = None
    max: Optional[Union[int, float]] = None
    pattern: Optional[str] = None

    def validate(self, value: Any) -> Tuple[bool, Optional[str]]:
        """Validate ``value`` against the parameter definition."""
        if value is None:
            if self.required:
                return False, f"Required parameter '{self.name}' is missing"
            return True, None

        if self.type != ParameterType.ANY:
            type_check = {
                ParameterType.STRING: isinstance(value, str),
                ParameterType.INTEGER: isinstance(value, int) and not isinstance(value, bool),
                ParameterType.FLOAT: isinstance(value, (int, float)) and not isinstance(value, bool),
                ParameterType.BOOLEAN: isinstance(value, bool),
                ParameterType.ARRAY: isinstance(value, (list, tuple)),
                ParameterType.OBJECT: isinstance(value, dict),
            }
            if not type_check.get(self.type, False):
                return False, f"Parameter '{self.name}' must be {self.type.value}, got {type(value).__name__}"

        if self.enum is not None and value not in self.enum:
            return False, f"Parameter '{self.name}' must be one of {self.enum}, got {value}"

        if self.min is not None and isinstance(value, (int, float)) and value < self.min:
            return False, f"Parameter '{self.name}' must be >= {self.min}, got {value}"

        if self.max is not None and isinstance(value, (int, float)) and value > self.max:
            return False, f"Parameter '{self.name}' must be <= {self.max}, got {value}"

        if self.pattern is not None and isinstance(value, str):
            if not re.match(self.pattern, value):
                return False, f"Parameter '{self.name}' does not match pattern {self.pattern}"

        return True, None


@dataclass
class ToolResult:
    """Result of a tool execution."""
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    execution_time_ms: Optional[float] = None
    tokens_used: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "success": self.success,
            "data": self.data,
            "error": self.error,
            "metadata": self.metadata,
            "execution_time_ms": self.execution_time_ms,
            "tokens_used": self.tokens_used,
        }


@dataclass
class ToolSchema:
    """Schema definition for a tool."""
    name: str
    description: str
    category: ToolCategory
    parameters: List[ToolParameter] = field(default_factory=list)
    returns: Optional[str] = None
    examples: List[Dict[str, Any]] = field(default_factory=list)
    version: str = "1.0.0"
    deprecated: bool = False
    timeout_seconds: int = 30
    max_retries: int = 3

    def validate_parameters(self, params: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate a parameter dict against the schema."""
        errors: List[str] = []
        required = {p.name for p in self.parameters if p.required}
        missing = required - set(params.keys())
        for name in missing:
            errors.append(f"Missing required parameter: {name}")
        param_map = {p.name: p for p in self.parameters}
        for key, value in params.items():
            if key not in param_map:
                errors.append(f"Unknown parameter: {key}")
                continue
            valid, error = param_map[key].validate(value)
            if not valid:
                errors.append(error or "")
        return len(errors) == 0, errors


class ToolHandler(ABC):
    """Abstract base class for tool handlers."""

    def __init__(self, schema: ToolSchema) -> None:
        self.schema = schema
        self.execution_count = 0
        self.total_execution_time_ms = 0.0
        self.total_tokens_used = 0
        self.last_execution: Optional[datetime] = None
        self.error_count = 0

    @abstractmethod
    def execute(self, **parameters: Any) -> ToolResult:
        """Execute the tool with the given parameters."""
        raise NotImplementedError

    def _emit(self, before: bool, **payload: Any) -> None:
        try:
            from .hooks import HookEvent, get_hook_registry
            registry = get_hook_registry()
            event = (
                HookEvent.DATA_BEFORE_FETCH
                if before and self.schema.category == ToolCategory.DATA_FETCH
                else HookEvent.SYSTEM_BEFORE_STARTUP
                if before
                else HookEvent.DATA_AFTER_FETCH
                if self.schema.category == ToolCategory.DATA_FETCH
                else HookEvent.SYSTEM_AFTER_STARTUP
            )
            registry.emit(event, tool_name=self.schema.name, **payload)
        except Exception:
            pass

    def execute_with_hooks(self, **parameters: Any) -> ToolResult:
        """Execute the tool, wrapping it with lifecycle hooks and timing."""
        self._emit(before=True, parameters=parameters)
        start_time = time.perf_counter()
        try:
            result = self.execute(**parameters)
            result.execution_time_ms = (time.perf_counter() - start_time) * 1000.0
            self._post(result, parameters)
            return result
        except Exception as exc:
            result = ToolResult(
                success=False,
                error=str(exc),
                execution_time_ms=(time.perf_counter() - start_time) * 1000.0,
            )
            self._post(result, parameters)
            return result

    def _post(self, result: ToolResult, parameters: Dict[str, Any]) -> None:
        self.execution_count += 1
        self.last_execution = datetime.utcnow()
        if result.execution_time_ms:
            self.total_execution_time_ms += result.execution_time_ms
        if result.tokens_used:
            self.total_tokens_used += result.tokens_used
        if not result.success:
            self.error_count += 1
        self._emit(before=False, parameters=parameters, result=result.to_dict())

    def get_stats(self) -> Dict[str, Any]:
        return {
            "name": self.schema.name,
            "execution_count": self.execution_count,
            "total_execution_time_ms": self.total_execution_time_ms,
            "avg_execution_time_ms": self.total_execution_time_ms / self.execution_count if self.execution_count else 0,
            "total_tokens_used": self.total_tokens_used,
            "last_execution": self.last_execution.isoformat() if self.last_execution else None,
            "error_count": self.error_count,
            "error_rate": self.error_count / self.execution_count if self.execution_count else 0,
        }


class ToolRegistry:
    """Central registry for all tools."""

    def __init__(self) -> None:
        self._tools: Dict[str, ToolHandler] = {}

    def register(self, handler: ToolHandler) -> None:
        self._tools[handler.schema.name] = handler

    def unregister(self, name: str) -> bool:
        return self._tools.pop(name, None) is not None

    def get(self, name: str) -> Optional[ToolHandler]:
        return self._tools.get(name)

    def list(self, category: Optional[ToolCategory] = None) -> List[ToolSchema]:
        tools = list(self._tools.values())
        if category:
            tools = [t for t in tools if t.schema.category == category]
        return [t.schema for t in tools]

    def execute(self, name: str, **parameters: Any) -> ToolResult:
        """Execute a tool by name with validated parameters."""
        handler = self.get(name)
        if not handler:
            return ToolResult(success=False, error=f"Tool not found: {name}")
        valid, errors = handler.schema.validate_parameters(parameters)
        if not valid:
            return ToolResult(success=False, error=f"Parameter validation failed: {', '.join(errors)}")
        return handler.execute_with_hooks(**parameters)

    def get_stats(self, name: Optional[str] = None) -> Dict[str, Any]:
        if name:
            handler = self.get(name)
            return handler.get_stats() if handler else {}
        return {name: handler.get_stats() for name, handler in self._tools.items()}


_tool_registry: Optional[ToolRegistry] = None


def get_tool_registry() -> ToolRegistry:
    """Return the global tool registry (lazy singleton)."""
    global _tool_registry
    if _tool_registry is None:
        _tool_registry = ToolRegistry()
    return _tool_registry


def reset_tool_registry() -> None:
    """Reset the global tool registry (mainly for testing)."""
    global _tool_registry
    _tool_registry = None


# ---------------------------------------------------------------------------
# Built-in tool handlers
# ---------------------------------------------------------------------------

class WebSearchTool(ToolHandler):
    """Web search tool that delegates to the Claude Code WebSearch capability.

    Within an agent runtime this tool is bridged to the host WebSearch tool.
    Outside a runtime it validates parameters and returns a structured request
    envelope so the harness can still plan/logging the call deterministically.
    """

    def __init__(self) -> None:
        schema = ToolSchema(
            name="web_search",
            description="Search the web for current craft-village heritage tourism, living culture, ICH and artisan evidence",
            category=ToolCategory.DATA_FETCH,
            parameters=[
                ToolParameter("query", ParameterType.STRING, "Search query string", required=True),
                ToolParameter("max_results", ParameterType.INTEGER, "Maximum number of results", default=10, min=1, max=50),
                ToolParameter("recency", ParameterType.STRING, "Time filter for results", default="no_limit",
                              enum=["one_day", "one_week", "one_month", "one_year", "no_limit"]),
            ],
            returns="List of search results with title, URL, snippet, and date",
            timeout_seconds=30,
        )
        super().__init__(schema)

    def execute(self, **parameters: Any) -> ToolResult:
        return ToolResult(
            success=True,
            data={"message": "WebSearch tool invoked", "parameters": parameters},
            metadata={"tool": "web_search"},
        )


class KnowledgeQueryTool(ToolHandler):
    """Query the SECOND-KNOWLEDGE-BRAIN.md knowledge base.

    Performs a lightweight in-process search over the brain file: it scans
    reference table rows and detailed entry blocks for keyword matches and
    returns the top citations with tier labels. This makes the tool genuinely
    usable for grounding without an external index.
    """

    def __init__(self, brain_path: Optional[Path] = None) -> None:
        from . import get_config
        config = get_config()
        self._brain_path = brain_path or (config.project_root / "SECOND-KNOWLEDGE-BRAIN.md")
        schema = ToolSchema(
            name="knowledge_query",
            description="Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional craft-village heritage evidence",
            category=ToolCategory.KNOWLEDGE_QUERY,
            parameters=[
                ToolParameter("keywords", ParameterType.ARRAY, "Keywords to search for", required=True),
                ToolParameter("max_results", ParameterType.INTEGER, "Maximum results", default=5, min=1, max=20),
                ToolParameter("tier_filter", ParameterType.ARRAY, "Filter by evidence tiers [1-4]", default=None),
            ],
            returns="List of knowledge base entries with citations and tier labels",
            timeout_seconds=10,
        )
        super().__init__(schema)

    def execute(self, **parameters: Any) -> ToolResult:
        keywords = [str(k).lower() for k in parameters.get("keywords", [])]
        max_results = int(parameters.get("max_results", 5))
        tier_filter = parameters.get("tier_filter")
        tier_set = {int(t) for t in tier_filter} if tier_filter else None

        if not keywords:
            return ToolResult(success=False, error="At least one keyword is required")
        if not self._brain_path.exists():
            return ToolResult(success=False, error=f"Knowledge base not found: {self._brain_path}")

        text = self._brain_path.read_text(encoding="utf-8")
        results: List[Dict[str, Any]] = []

        # Match table rows: | Title | Authors | Year | Venue | DOI/URL | Tier |
        for row in re.finditer(r"\|([^\n|]+)\|([^\n|]+)\|([^\n|]+)\|([^\n|]+)\|([^\n|]+)\|([^\n|]+)\|", text):
            title, authors, year, venue, doi, tier = (g.strip() for g in row.groups())
            if not re.match(r"^\d{4}$", year):
                continue
            try:
                tier_num = int(re.sub(r"[^\d]", "", tier) or 0)
            except ValueError:
                tier_num = 0
            if tier_set is not None and tier_num not in tier_set:
                continue
            haystack = (title + " " + venue + " " + authors).lower()
            hits = sum(1 for kw in keywords if kw in haystack)
            if hits == 0:
                continue
            results.append({
                "title": title,
                "authors": authors,
                "year": int(year),
                "venue": venue,
                "doi_or_url": doi,
                "tier": tier_num,
                "relevance": "High" if hits >= 2 else "Medium" if hits == 1 else "Low",
                "match_score": hits,
            })

        results.sort(key=lambda r: r["match_score"], reverse=True)
        results = results[:max_results]
        return ToolResult(
            success=True,
            data={"citations": results, "count": len(results)},
            metadata={"tool": "knowledge_query", "brain_path": str(self._brain_path)},
        )


class CarryingCapacityTool(ToolHandler):
    """Compute tourism carrying capacity for a craft village.

    Implements a transparent Physical-Real-Ecological composite (IUCN-style)
    carrying-capacity estimate so the result is reproducible and auditable
    rather than a black-box number. Returns daily visitor ceilings plus a
    sustainability verdict used by ``sub-core-analysis``.
    """

    def __init__(self) -> None:
        schema = ToolSchema(
            name="carrying_capacity",
            description="Compute physical, real (facility-adjusted), and ecological carrying capacity for a craft village",
            category=ToolCategory.ANALYSIS,
            parameters=[
                ToolParameter("usable_area_m2", ParameterType.FLOAT, "Usable village area open to visitors (m^2)", required=True, min=1),
                ToolParameter("rotation_factor", ParameterType.FLOAT, "Average visitor groups per day per m^2 (default 2.0)", default=2.0, min=0.1, max=10),
                ToolParameter("group_size", ParameterType.FLOAT, "Average visitor group size (default 4)", default=4.0, min=1, max=20),
                ToolParameter("open_hours", ParameterType.FLOAT, "Daily open hours (default 8)", default=8.0, min=1, max=24),
                ToolParameter("avg_visit_minutes", ParameterType.FLOAT, "Average visit duration (default 90)", default=90.0, min=15, max=480),
                ToolParameter("facility_ratio", ParameterType.FLOAT, "Facility readiness ratio 0-1 (default 0.8)", default=0.8, min=0, max=1),
                ToolParameter("ecological_weight", ParameterType.FLOAT, "Ecological sensitivity 0-1 (1=very sensitive, default 0.5)", default=0.5, min=0, max=1),
            ],
            returns="Carrying capacity report: pcc, rcc, ecc, recommended_daily_cap, sustainability verdict",
            timeout_seconds=15,
        )
        super().__init__(schema)

    def execute(self, **parameters: Any) -> ToolResult:
        area = float(parameters["usable_area_m2"])
        rotation = float(parameters.get("rotation_factor", 2.0))
        group_size = float(parameters.get("group_size", 4.0))
        open_hours = float(parameters.get("open_hours", 8.0))
        visit_min = float(parameters.get("avg_visit_minutes", 90.0))
        facility_ratio = float(parameters.get("facility_ratio", 0.8))
        eco_weight = float(parameters.get("ecological_weight", 0.5))

        # Physical Carrying Capacity (PCC): area * rotation per day * group size
        pcc = area * rotation * group_size
        # Real Carrying Capacity (RCC): PCC adjusted by facility readiness and turnover
        turnover = (open_hours * 60.0) / max(visit_min, 1.0)
        rcc = pcc * facility_ratio * min(turnover, 1.0)
        # Ecological Carrying Capacity (ECC): RCC further reduced by ecological sensitivity
        ecc = rcc * (1.0 - 0.5 * eco_weight)

        recommended_cap = math.floor(min(rcc, ecc))
        if recommended_cap <= 0:
            verdict = "Over-Commercialization Risk"
        elif recommended_cap >= pcc * 0.7:
            verdict = "Sustainable Plan"
        else:
            verdict = "Conditional (capacity)"

        report = {
            "physical_carrying_capacity": round(pcc, 1),
            "real_carrying_capacity": round(rcc, 1),
            "ecological_carrying_capacity": round(ecc, 1),
            "recommended_daily_cap": recommended_cap,
            "turnover_groups_per_day": round(turnover, 2),
            "sustainability_verdict": verdict,
            "inputs": {
                "usable_area_m2": area,
                "rotation_factor": rotation,
                "group_size": group_size,
                "open_hours": open_hours,
                "avg_visit_minutes": visit_min,
                "facility_ratio": facility_ratio,
                "ecological_weight": eco_weight,
            },
        }
        return ToolResult(success=True, data=report, metadata={"tool": "carrying_capacity"})


class CommunityBenefitTool(ToolHandler):
    """Score community benefit & artisan IP arrangements for a craft village.

    Returns a 0-10 composite score plus per-dimension breakdowns and concrete
    remediation flags. Used by ``sub-core-analysis`` to satisfy gate G2.
    """

    DIMENSIONS = (
        "artisan_income_share",
        "cooperative_governance",
        "ip_protection",
        "no_exploitative_middlemen",
        "capacity_building",
    )

    def __init__(self) -> None:
        schema = ToolSchema(
            name="community_benefit",
            description="Score community benefit & artisan IP arrangements (income share, governance, IP, middlemen, capacity building)",
            category=ToolCategory.ANALYSIS,
            parameters=[
                ToolParameter("artisan_income_share", ParameterType.FLOAT, "Artisan income share 0-1 (fraction of visitor spend reaching artisans)", required=True, min=0, max=1),
                ToolParameter("cooperative_governance", ParameterType.FLOAT, "Cooperative/guild governance strength 0-1", required=True, min=0, max=1),
                ToolParameter("ip_protection", ParameterType.FLOAT, "IP/GI protection coverage 0-1", required=True, min=0, max=1),
                ToolParameter("no_exploitative_middlemen", ParameterType.FLOAT, "Freedom from exploitative middlemen 0-1", required=True, min=0, max=1),
                ToolParameter("capacity_building", ParameterType.FLOAT, "Capacity-building investment 0-1", required=True, min=0, max=1),
            ],
            returns="Community benefit score (0-10), per-dimension breakdown, remediation flags",
            timeout_seconds=10,
        )
        super().__init__(schema)

    def execute(self, **parameters: Any) -> ToolResult:
        scores = {dim: float(parameters[dim]) for dim in self.DIMENSIONS}
        for dim, val in scores.items():
            if not 0 <= val <= 1:
                return ToolResult(success=False, error=f"{dim} must be in [0,1], got {val}")
        composite = round(sum(scores.values()) / len(scores) * 10.0, 2)
        flags: List[str] = []
        if scores["artisan_income_share"] < 0.4:
            flags.append("artisan_income_share below 40%: renegotiate revenue split or set minimum artisan floor price")
        if scores["ip_protection"] < 0.5:
            flags.append("ip_protection weak: register Geographical Indication or design copyrights")
        if scores["no_exploitative_middlemen"] < 0.5:
            flags.append("middleman dependence high: build direct-to-visitor sales channel / cooperative marketing")
        if scores["cooperative_governance"] < 0.5:
            flags.append("governance weak: formalize cooperative charter with transparent profit distribution")
        if scores["capacity_building"] < 0.5:
            flags.append("capacity_building low: fund master-apprentice training and digital literacy programs")
        verdict = "Strong" if composite >= 7.5 else "Moderate" if composite >= 5.0 else "Weak"
        report = {
            "composite_score": composite,
            "verdict": verdict,
            "breakdown": {dim: round(val * 10, 2) for dim, val in scores.items()},
            "remediation_flags": flags,
        }
        return ToolResult(success=True, data=report, metadata={"tool": "community_benefit"})


class ExperienceDesignTool(ToolHandler):
    """Generate an authentic craft experience design plan for a village.

    Produces experience modules, interpretation hooks, and a staging timeline
    grounded in the references domain methods (workshops, demos, master-
    apprentice narrative, heritage storytelling). Returns a structured plan
    consumed by ``sub-core-analysis``.
    """

    EXPERIENCE_MODULES = (
        "raw_material_walk",
        "master_demo",
        "hands_on_workshop",
        "apprentice_storytelling",
        "guild_history_exhibit",
        "make_and_take",
    )

    def __init__(self) -> None:
        schema = ToolSchema(
            name="experience_design",
            description="Generate an authentic craft experience design plan (workshops, demos, interpretation, storytelling)",
            category=ToolCategory.ANALYSIS,
            parameters=[
                ToolParameter("village_name", ParameterType.STRING, "Village name", required=True),
                ToolParameter("craft", ParameterType.STRING, "Primary craft (e.g. Bat Trang ceramics, Dong Ho painting)", required=True),
                ToolParameter("max_visitors_per_session", ParameterType.INTEGER, "Max visitors per hands-on session", default=12, min=1, max=50),
                ToolParameter("session_minutes", ParameterType.INTEGER, "Session duration in minutes", default=90, min=30, max=240),
                ToolParameter("include_ar", ParameterType.BOOLEAN, "Include AR/interpretive media", default=False),
            ],
            returns="Experience design plan with modules, interpretation hooks, and staging timeline",
            timeout_seconds=10,
        )
        super().__init__(schema)

    def execute(self, **parameters: Any) -> ToolResult:
        village = str(parameters["village_name"])
        craft = str(parameters["craft"])
        max_v = int(parameters.get("max_visitors_per_session", 12))
        minutes = int(parameters.get("session_minutes", 90))
        include_ar = bool(parameters.get("include_ar", False))

        modules: List[Dict[str, Any]] = [
            {"module": "raw_material_walk", "minutes": 15, "focus": f"Source materials and ecology of {craft}"},
            {"module": "master_demo", "minutes": 20, "focus": f"Master artisan demonstration of core {craft} techniques"},
            {"module": "hands_on_workshop", "minutes": minutes - 55, "focus": f"Guided hands-on {craft} crafting (cap {max_v} visitors)"},
            {"module": "apprentice_storytelling", "minutes": 10, "focus": "Master-apprentice lineage and living heritage narrative"},
            {"module": "make_and_take", "minutes": 10, "focus": "Visitor finishes a small take-home piece"},
        ]
        if include_ar:
            modules.append({"module": "ar_interpretation", "minutes": 10, "focus": "AR overlay of guild history and vanished workshop contexts"})
        interpretation = [
            f"Heritage context: {village} {craft} guild origins and milestones",
            "Avoid staged authenticity: real working workshops, not performance sets",
            "Bilingual interpretive signage (Vietnamese/English) with QR-deep-dive",
        ]
        staging = {
            "total_minutes": sum(m["minutes"] for m in modules),
            "sessions_per_day": max(1, int(8 * 60 / max(sum(m["minutes"] for m in modules), 1))),
            "daily_visitor_throughput": max_v * max(1, int(8 * 60 / max(sum(m["minutes"] for m in modules), 1))),
        }
        plan = {
            "village": village,
            "craft": craft,
            "modules": modules,
            "interpretation_hooks": interpretation,
            "staging": staging,
            "authenticity_guardrails": [
                "No scripted performances in place of real production",
                "Artisans retain editorial control over their craft narrative",
                "Visitor interactions do not interrupt live commission work",
            ],
        }
        return ToolResult(success=True, data=plan, metadata={"tool": "experience_design"})


def register_builtin_tools() -> None:
    """Register the built-in tool set into the global registry."""
    registry = get_tool_registry()
    registry.register(WebSearchTool())
    registry.register(KnowledgeQueryTool())
    registry.register(CarryingCapacityTool())
    registry.register(CommunityBenefitTool())
    registry.register(ExperienceDesignTool())