"""
run_test_scenarios.py - Skill 294: craft-village-heritage-tourism
Production-grade structural and content validator.

Verifies the 8-File Contract, sub-skill content, knowledge base, test
scenarios, quality-gate coverage, and the upgraded modular architecture
(config, scripts, references, assets, open-source docs). Also exercises the
config package (import, validation) and the built-in tools (registration and
real execution of carrying_capacity / community_benefit / experience_design /
knowledge_query).

Exit code 0 = all checks pass, non-zero = failures.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"

DOMAIN_GATES = [
    ("G1", "Authentic experiences designed", "Add experience modules"),
    ("G2", "Community benefit and artisan IP", "Add benefit/IP"),
    ("G3", "Carrying capacity and infrastructure", "Set capacity"),
    ("G4", "Sustainability and marketing", "Add sustainability"),
]
GATES = ["U1", "U2", "U3", "U4", "U5", "U6"] + [g[0] for g in DOMAIN_GATES]
VERDICTS = [
    "Sustainable Plan",
    "Conditional (capacity)",
    "Over-Commercialization Risk",
    "Inconclusive",
]

checks_passed = 0
checks_failed = 0
failures = []


def ok(label: str, detail: str = "") -> None:
    global checks_passed
    checks_passed += 1


def fail(label: str, detail: str = "") -> None:
    global checks_failed
    checks_failed += 1
    failures.append(f"{label}: {detail}")


def require(cond: bool, label: str, detail: str = "") -> None:
    (ok if cond else fail)(label, detail)


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


# ---- 1. Core file structure (8-File Contract + modular additions) ----
REQUIRED = [
    "CLAUDE.md", "PROJECT-detail.md", "PROJECT-DEVELOPMENT-PHASE-TRACKING.md",
    "README.md", "SECOND-KNOWLEDGE-BRAIN.md", "skills/main.md",
    "tools/knowledge_updater.py", "tools/test_knowledge_updater.py",
    "tools/run_test_scenarios.py", "tests/test-scenarios.md", "tests/TEST_RESULTS.md",
    "requirements.txt", ".gitignore",
]
for f in REQUIRED:
    require((ROOT / f).exists(), f"file present: {f}")

# Modular directories and their key files
MODULAR_FILES = [
    "config/__init__.py", "config/hooks.py", "config/logging.py",
    "config/tools.py", "config/SKILL.md",
    "scripts/__init__.py", "scripts/setup.py", "scripts/seed_knowledge_base.py",
    "references/domain-methods.md", "references/prompt-templates.md",
    "assets/schemas.json", "assets/system-diagrams.md",
]
for f in MODULAR_FILES:
    require((ROOT / f).exists(), f"modular file present: {f}")

# Open-source docs
OPENSOURCE_FILES = [
    "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "CONTRIBUTORS.md", "DIVERSITY.md", "SECURITY.md",
    ".github/CODEOWNERS", ".github/pull_request_template.md", ".github/SECURITY.md",
    ".github/ISSUE_TEMPLATE/bug_report.md", ".github/ISSUE_TEMPLATE/feature_request.md",
]
for f in OPENSOURCE_FILES:
    require((ROOT / f).exists(), f"open-source file present: {f}")

# ---- 2. Sub-skill set ----
subs = sorted(SKILLS.glob("sub-*.md"))
require(len(subs) >= 5, "at least 5 sub-skills", f"found {len(subs)}")
expected_subs = {
    "sub-gather-requirements", "sub-evidence-collector", "sub-core-analysis",
    "sub-knowledge-updater", "sub-advisor",
}
got_subs = {s.stem for s in subs}
require(got_subs == expected_subs, "sub-skill set", f"got {got_subs}")

# ---- 3. Frontmatter + sections ----
FM = re.compile(r"^---\s*\n(.*?\n)---", re.S)
for s in subs:
    txt = read(s)
    m = FM.search(txt)
    require(bool(m), f"{s.name}: frontmatter")
    if m:
        require("name:" in m.group(1) and "description:" in m.group(1), f"{s.name}: name+description")
    role_variants = ("Role & Persona", "Role and Persona")
    for sec in [role_variants, "Workflow", "Output Format", "Quality Gates"]:
        if isinstance(sec, tuple):
            require(any(v in txt for v in sec), f"{s.name}: section {sec[0]}")
        else:
            require(sec in txt, f"{s.name}: section {sec}")

main_txt = read(ROOT / "skills/main.md")
for sec in [("Role & Persona", "Role and Persona"), "Quality Gates", "Graceful Degradation"]:
    if isinstance(sec, tuple):
        require(any(v in main_txt for v in sec), f"main.md: section {sec[0]}")
    else:
        require(sec in main_txt, f"main.md: section {sec}")
require("Harness Execution Protocol" in main_txt or "Workflow" in main_txt, "main.md: harness workflow heading")
require("Pre-Flight" in main_txt, "main.md: pre-flight language detection")
require("limitation" in main_txt.lower(), "main.md: limitation banner")
require("router" in main_txt.lower(), "main.md: chain-of-thought router mention")

# ---- 4. Quality gate coverage ----
for g in GATES:
    require(g in main_txt, f"main.md: gate {g} present")
adv = read(ROOT / "skills/sub-advisor.md")
for v in VERDICTS:
    require(v in adv or v in main_txt, f"advisor/main verdict present: {v}")

# ---- 5. Knowledge base ----
brain = read(ROOT / "SECOND-KNOWLEDGE-BRAIN.md")
require("Tier 1" in brain and "Tier 4" in brain, "brain: evidence hierarchy tiers")
dois = re.findall(r"10\.\d{4,9}/[^\s|]+", brain)
require(len(dois) >= 2, "brain: >=2 DOI-cited references", f"found {len(dois)}")
rows = len(re.findall(r"\|\s*\d{4}\s*\|", brain))
require(rows >= 3, "brain: key-papers table present", f"found {rows} year rows")
require(("### 1.1" in brain) or ("Foundational" in brain) or ("## 1. Core" in brain), "brain: core methods present")
require("## 4. Authoritative Data Sources" in brain, "brain: data sources section")
require("## 6. Self-Update Protocol" in brain, "brain: self-update protocol")

# ---- 6. test-scenarios ----
sc = read(ROOT / "tests/test-scenarios.md")
require(sc.count("Scenario") >= 5, "scenarios: >=5", f"found {sc.count('Scenario')}")
require("degraded" in sc.lower() or "missing" in sc.lower(), "scenarios: degraded case")
require("conflict" in sc.lower() or "compare" in sc.lower() or "comparison" in sc.lower(), "scenarios: comparison/conflict case")
for g in ["G1", "G2", "G3"]:
    require(g in sc, f"scenarios: gate {g} referenced")

# ---- 7. knowledge_updater.py ----
ku = read(ROOT / "tools/knowledge_updater.py")
require("KNOWLEDGE_CONFIG" in ku, "knowledge_updater: KNOWLEDGE_CONFIG")
require("sha256" in ku, "knowledge_updater: SHA256 dedup")
require("score_entry" in ku, "knowledge_updater: scoring")
require("--dry-run" in ku, "knowledge_updater: dry-run flag")

# ---- 8. PDPT + README + PROJECT-detail ----
pdpt = read(ROOT / "PROJECT-DEVELOPMENT-PHASE-TRACKING.md")
require("100%" in pdpt, "PDPT: 100% markers")
require("Phase 5" in pdpt or "Phase 6" in pdpt, "PDPT: Phase 5/6")
readme = read(ROOT / "README.md")
require("Usage" in readme, "README: usage")
pd = read(ROOT / "PROJECT-detail.md")
require("Idea (Vietnamese)" in pd, "PROJECT-detail: Idea (Vietnamese)")
require("Harness Architecture" in pd, "PROJECT-detail: harness architecture")

# ---- 9. config package: import, validate, register tools, execute real tools ----
sys.path.insert(0, str(ROOT))
try:
    from config import get_config, validate_config  # type: ignore
    config = get_config()
    require(config.project_name == "craft-village-heritage-tourism", "config: project name")
    require(config.domain.startswith("Craft-Village"), "config: domain")
    errors = validate_config(config)
    require(not errors, "config: validation clean", str(errors))

    from config.tools import (  # type: ignore
        register_builtin_tools, get_tool_registry, reset_tool_registry,
    )
    reset_tool_registry()
    register_builtin_tools()
    registry = get_tool_registry()
    tool_names = {t.name for t in registry.list()}
    expected_tools = {"web_search", "knowledge_query", "carrying_capacity", "community_benefit", "experience_design"}
    require(expected_tools.issubset(tool_names), "config: built-in tools registered", str(tool_names))

    cc = registry.execute("carrying_capacity", usable_area_m2=2000, ecological_weight=0.6)
    require(cc.success and "recommended_daily_cap" in cc.data, "config: carrying_capacity executes", str(cc.error))
    require(cc.data["sustainability_verdict"] in VERDICTS, "config: carrying_capacity verdict valid")

    cb = registry.execute(
        "community_benefit",
        artisan_income_share=0.5, cooperative_governance=0.6, ip_protection=0.4,
        no_exploitative_middlemen=0.5, capacity_building=0.3,
    )
    require(cb.success and 0 <= cb.data["composite_score"] <= 10, "config: community_benefit executes", str(cb.error))

    ed = registry.execute("experience_design", village_name="Bat Trang", craft="ceramics")
    require(ed.success and "modules" in ed.data, "config: experience_design executes", str(ed.error))

    kq = registry.execute("knowledge_query", keywords=["craft", "heritage", "tourism"])
    require(kq.success, "config: knowledge_query executes", str(kq.error))

    from config.hooks import get_hook_registry, HookEvent, register_default_hooks  # type: ignore
    register_default_hooks()
    hreg = get_hook_registry()
    hreg.emit(HookEvent.SYSTEM_BEFORE_STARTUP, validator="run_test_scenarios")
    require(len(hreg.get_event_history()) >= 1, "config: hooks emit events")

    from config.logging import get_logger  # type: ignore
    logger = get_logger("validator")
    logger.info(__import__("config.logging", fromlist=["LogCategory"]).LogCategory.SYSTEM, "validator ran")
    require(True, "config: structured logger works")
except Exception as exc:
    fail("config: package import/execution", str(exc))

# ---- 10. assets/schemas.json is valid JSON with key definitions ----
try:
    schemas = json.loads(read(ROOT / "assets/schemas.json"))
    defs = schemas.get("definitions", {})
    for key in ["SkillInput", "SkillOutput", "AdvisoryConclusion", "ToolSchema", "QualityGate"]:
        require(key in defs, f"schemas.json: definition {key}")
    concl_enum = defs.get("AdvisoryConclusion", {}).get("properties", {}).get("conclusion", {}).get("enum", [])
    for v in VERDICTS:
        require(v in concl_enum, f"schemas.json: verdict enum {v}")
except Exception as exc:
    fail("schemas.json: parse", str(exc))

# ---- 11. references and assets content ----
dm = read(ROOT / "references/domain-methods.md")
require("Carrying Capacity" in dm, "references: carrying capacity method")
require("Community Benefit" in dm, "references: community benefit method")
pt = read(ROOT / "references/prompt-templates.md")
require("CONCLUSION" in pt or "Advisory" in pt, "references: advisory template")
diag = read(ROOT / "assets/system-diagrams.md")
require("Architecture" in diag, "assets: architecture diagram")
require("Degradation" in diag, "assets: degradation diagram")

# ---- 12. seed script and CHANGELOG ----
seed = read(ROOT / "scripts/seed_knowledge_base.py")
require("FOUNDATIONAL_REFERENCES" in seed, "scripts: seed references")
require("idempotent" in seed.lower() or "already contains" in seed.lower(), "scripts: seed idempotency")
ch = read(ROOT / "CHANGELOG.md")
require("1.0.0" in ch, "CHANGELOG: 1.0.0 release")
require("config" in ch.lower(), "CHANGELOG: config mention")

# ---- report ----
total = checks_passed + checks_failed
print(f"[run_test_scenarios] {checks_passed}/{total} checks passed")
if failures:
    for fmsg in failures:
        print("  - FAIL " + fmsg)
    sys.exit(1)
print("[OK] all checks passed")
sys.exit(0)