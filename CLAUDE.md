# CLAUDE.md - Skill 294: craft-village-heritage-tourism

## Skill Identity
- **Skill Name:** `craft-village-heritage-tourism`
- **Tagline:** Craft Village Heritage Tourism Planning Advisor - Craft-Village Heritage Tourism & Living Culture analysis and decision-support harness.
- **Current Phase:** Phase 6 - Architectural Enhancements (PRODUCTION READY v1.0.0)
- **Folder:** `D:\972026\294-craft-village-heritage-tourism\`

---

## Problem This Skill Solves

This skill provides a structured, evidence-backed analytical workflow for
**Craft-Village Heritage Tourism & Living Culture**. It gathers authoritative
real-time and reference data, applies recognized domain methods, cross-references
academic research, and delivers actionable outputs that are fully evidenced,
risk/limitation-disclosed, and traceable to authoritative sources - continuously
self-improving through an automated knowledge crawl pipeline.

---

## Harness Flow Summary

```
/craft-village-heritage-tourism invoked
|
+-- Pre-Flight: language + intent detection -> LANG
+-- Step 1: sub-gather-requirements   -> Clarify object, scope, timeframe, inputs, audience, language.
+-- Step 2: sub-evidence-collector     -> Fetch authoritative real-time and reference data.
+-- Step 3: sub-core-analysis         -> Plan experiences, community/IP, interpretation, carrying capacity, sustainability.
+-- Step 4: sub-knowledge-updater     -> Query knowledge base; surface citations with tiers; flag gaps.
+-- Step 5: sub-advisor                -> Synthesize a risk-disclosed conclusion with evidence chain.
+-- Step 6: main (quality gate + router) -> verify evidence hierarchy, disclosure, output polish
```

The orchestrator acts as a chain-of-thought router: it inspects each step
output and re-dispatches a failing sub-skill (max 2 retries) before escalating
to a degradation level. Sub-skills dynamically invoke registered tools
(`config/tools.py`) for carrying-capacity modeling, community-benefit scoring,
and authentic experience design.

---

## Sub-Skills

| `skills/sub-gather-requirements.md` | Clarify object, scope, timeframe, inputs, audience, language. |
| `skills/sub-evidence-collector.md` | Fetch authoritative real-time and reference data. |
| `skills/sub-core-analysis.md` | Plan experiences, community/IP, interpretation, carrying capacity, sustainability. |
| `skills/sub-knowledge-updater.md` | Query knowledge base; surface citations with tiers; flag gaps. |
| `skills/sub-advisor.md` | Synthesize a risk-disclosed conclusion with evidence chain. |

---

## Tools Required

- **WebSearch** - live domain news, reports, standards updates
- **WebFetch** - scrape Craft-Village Heritage Tourism & Living Culture authoritative sources
- **Read / Write** - read SECOND-KNOWLEDGE-BRAIN.md; append knowledge entries
- **Bash** - run `tools/knowledge_updater.py` for periodic crawl
- **Skill** - invoke sub-skills sequentially through the harness

### Registered Tools (config/tools.py)

| Tool | Category | Purpose |
|------|----------|---------|
| web_search | data_fetch | Search web for current craft-village / ICH / artisan evidence |
| knowledge_query | knowledge_query | In-process search over SECOND-KNOWLEDGE-BRAIN.md |
| carrying_capacity | analysis | Physical/Real/Ecological carrying-capacity model (gate G3) |
| community_benefit | analysis | Community benefit and artisan IP scoring 0-10 (gate G2) |
| experience_design | analysis | Authentic experience module plan + interpretation hooks (gate G1) |

---

## Knowledge Sources

### Domain Authoritative Sources
- UNESCO ICH & creative tourism references
- UNWTO cultural tourism references
- ICOMOS craft heritage references
- WIPO GI and traditional knowledge references
- Craft-village case studies
- Community-based tourism references
- IP/artisan references

### Academic & Research Sources
- Journal of Heritage Management (SAGE)
- Tourism Management (Elsevier)
- International Journal of Heritage Studies (Taylor & Francis)
- Journal of Sustainable Tourism (Taylor & Francis)
- Annals of Tourism Research (Elsevier)
- Sustainability (MDPI)

### Academic Crawl Targets
- Semantic Scholar / Google Scholar for "Craft-Village Heritage Tourism & Living Culture" keyword clusters
- Domain preprint servers where applicable
- Standards bodies and professional associations (see data sources)

---

## Supporting Python Tools

| File | Purpose |
|------|---------|
| `tools/knowledge_updater.py` | Crawl pipeline: fetches latest papers + news -> appends to SECOND-KNOWLEDGE-BRAIN.md |
| `tools/test_knowledge_updater.py` | Unit tests for the crawl pipeline (hash, score, format) |
| `tools/run_test_scenarios.py` | Production-grade structural & content validator (140 checks) |
| `scripts/setup.py` | Installation, dependency management, directory creation, sample config, test execution |
| `scripts/seed_knowledge_base.py` | Idempotent seeding of foundational references |

### Configuration Package (config/)

| File | Purpose |
|------|---------|
| `config/__init__.py` | Type-safe SystemConfig, LLMConfig, CrawlConfig, QualityGateConfig, DegradationConfig, FeatureFlag, env overrides, validation |
| `config/hooks.py` | HookRegistry for lifecycle event management (25+ events, priority, audit trail) |
| `config/logging.py` | StructuredLogger with LogEntry, PerformanceMetrics, 11 categories |
| `config/tools.py` | ToolRegistry with schema validation and execution handlers; 5 built-in tools |
| `config/SKILL.md` | Comprehensive skill registry documentation with input/output JSON schemas |

---

## Automated Knowledge Update Schedule

```cron
# Weekly academic update (Mondays 8:00 AM)
0 8 * * 1 python D:/972026/294-craft-village-heritage-tourism/tools/knowledge_updater.py >> logs/knowledge_update.log 2>&1

# Daily news update (Daily 7:00 AM)
0 7 * * * python D:/972026/294-craft-village-heritage-tourism/tools/knowledge_updater.py --news-only >> logs/knowledge_news.log 2>&1
```

Manual: `python tools/knowledge_updater.py --dry-run` | `--keywords "..."` | `--news-only`
Seed: `python scripts/seed_knowledge_base.py [--dry-run|--verify]`
Setup: `python scripts/setup.py`

---

## Active Development Tasks

- [x] Phase 0: Architecture & source map (this file, PROJECT-detail.md, PDPT.md)
- [x] Phase 1: Core sub-skills (production-grade)
- [x] Phase 2: Main harness + quality gates + degradation + router
- [x] Phase 3: Knowledge pipeline + tests + cron + seeding
- [x] Phase 4: Testing & validation (all validators pass)
- [x] Phase 5: Integration & polish (PRODUCTION READY v1.0.0)
- [x] Phase 6: Architectural enhancements (config, scripts, references, assets, open-source docs)

---

## References

- `PROJECT-detail.md` - full technical specification
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` - build roadmap (Phase 0-6)
- `DEVELOPMENT-TRACKING.md` - session tracking
- `SECOND-KNOWLEDGE-BRAIN.md` - self-improving knowledge base
- `config/SKILL.md` - skill registry documentation
- `D:\972026\SKILL-STANDARD.md` - library-wide standard
- Reference impl: `D:\vn-finance-analysis-hd-skill`