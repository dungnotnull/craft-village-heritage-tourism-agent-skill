# PROJECT-detail.md - Skill 294: craft-village-heritage-tourism

## Executive Summary

`craft-village-heritage-tourism` is a professional-grade harness for Claude Code targeting the
**Craft-Village Heritage Tourism & Living Culture** domain. It transforms Claude into a domain-expert that delivers
structured, evidence-backed outputs by combining real-time data aggregation,
recognized domain methods, and academic research into a single orchestrated
workflow ending in a risk/limitation-disclosed recommendation. The harness is
implemented as a chain-of-thought router over 5 specialized sub-skills, backed
by a reusable hooks system, a schema-validated tool registry with real
computations (carrying capacity, community benefit, experience design), and a
self-improving knowledge pipeline.

---

## Problem Statement

Practitioners in this domain face three structural gaps:
1. **Data fragmentation**: authoritative data scattered across sources.
2. **Methodology gaps**: most advice lacks systematic, evidence-graded methods.
3. **No self-improvement**: static tools do not learn from new research.

This skill addresses all three via real-time aggregation, professional
frameworks, and a continuously-updated knowledge crawl pipeline.

---

## Target Users & Use Cases

| User | Trigger Example | Skill Response |
|------|----------------|----------------|
| Practitioner | "Analyze Craft-Village Heritage Tourism & Living Culture case X" | Full evidenced report |
| Researcher | "What methods apply to Y?" | Method-grounded guidance with citations |
| Decision-maker | "Assess risk/feasibility of Z" | Risk-disclosed assessment with scenarios |
| Learner | "Explain method M in this domain" | Educational framing with evidence |

---

## Harness Architecture

```
USER INPUT
    |
    v
[main.md - craft-village-heritage-tourism]  (chain-of-thought router)
    |
    +-> sub-gather-requirements.md  -> Clarify object, scope, timeframe, inputs, audience, language.
    +-> sub-evidence-collector.md    -> Fetch authoritative real-time and reference data.
    +-> sub-core-analysis.md         -> Design authentic experiences, community benefit & artisan IP, interpretation, carrying capacity, sustainability.
    +-> sub-knowledge-updater.md     -> Query SECOND-KNOWLEDGE-BRAIN.md; surface citations with tier labels; flag gaps.
    +-> sub-advisor.md               -> Synthesize a risk-disclosed conclusion with evidence chain and actions.
    |
    +-> [QUALITY GATE - main.md]  (router re-dispatches on gate failure, max 2 retries)
            - Claims cited to sources
            - Disclosure included
            - Evidence hierarchy respected
            - Output formatted per template
```

The orchestrator is a chain-of-thought router: it inspects each step output and
re-dispatches a failing sub-skill (max 2 retries) before escalating to a
degradation level. Sub-skills dynamically invoke registered tools
(`config/tools.py`) rather than producing numbers by hand.

---

## Full Sub-Skill Catalog

### 1. `sub-gather-requirements.md`
- **Purpose:** Clarify the object of analysis, constraints, timeframe, available inputs, target audience, and language before any data fetching.
- **Role:** intake specialist for a Craft-Village Heritage Tourism & Living Culture engagement.
- **Inputs:** Raw user message + any provided materials/inputs.
- **Outputs:** Structured requirements: {object, scope, timeframe, available_inputs, target_audience, language, analysis_type}.
- **Tools:** Conversation only (no external tools).
- **Quality Gate:** At least one object of analysis confirmed before proceeding.

### 2. `sub-evidence-collector.md`
- **Purpose:** Fetch authoritative real-time and reference data for the object: current status/parameters, authoritative documents/standards, and recent developments from domain and academic sources.
- **Role:** Craft-Village Heritage Tourism & Living Culture data librarian.
- **Inputs:** Requirements object from Step 1.
- **Outputs:** Evidence bundle: {current_data, authoritative_docs, recent_news, reference_benchmarks} with source + date + tier per item.
- **Tools:** web_search, knowledge_query, WebFetch (domain + academic sources), Read (SECOND-KNOWLEDGE-BRAIN.md, references/domain-methods.md).
- **Quality Gate:** At least current data + 1 authoritative document retrieved, or a limitation flag if unavailable.

### 3. `sub-core-analysis.md`
- **Purpose:** Plan craft-village heritage tourism: design authentic hands-on experiences, community benefit & artisan IP, interpretation, and sustainable carrying capacity.
- **Role:** craft-village heritage-tourism planner.
- **Inputs:** Village, craft, capacity inputs, community inputs, language.
- **Outputs:** Experiences + interpretation + community + capacity + sustainability + scenarios.
- **Tools:** experience_design (G1), community_benefit (G2), carrying_capacity (G3), Read (SECOND-KNOWLEDGE-BRAIN.md), WebFetch (UNESCO ICH, UNWTO, ICOMOS, WIPO), reasoning/planning (G4).
- **Quality Gate:** Authentic experiences; community benefit/artisan IP; carrying capacity; sustainability.

### 4. `sub-knowledge-updater.md`
- **Purpose:** Query SECOND-KNOWLEDGE-BRAIN.md for authoritative academic and professional evidence; surface citations with tier labels and flag gaps for the crawl pipeline.
- **Role:** research librarian for Craft-Village Heritage Tourism & Living Culture.
- **Inputs:** Topic keywords from the current analysis.
- **Outputs:** 3-5 knowledge-base citations with Tier labels + flagged gaps.
- **Tools:** knowledge_query, Read (SECOND-KNOWLEDGE-BRAIN.md), web_search (gap-fill, max 2 queries).
- **Quality Gate:** At least 1 academic/authoritative source surfaced; coverage rating provided.

### 5. `sub-advisor.md`
- **Purpose:** Synthesize all prior analysis into a risk-disclosed conclusion with a full evidence chain and recommended actions.
- **Role:** senior Craft-Village Heritage Tourism & Living Culture advisor.
- **Inputs:** Core analysis scorecard + evidence bundle + knowledge-base evidence.
- **Outputs:** Conclusion (one of 4 declared categories) + scenarios + key risks + evidence chain + remediation + mandatory disclosure.
- **Tools:** Reasoning/synthesis, Skill('sub-knowledge-updater') optional, Read (references/domain-methods.md).
- **Quality Gate:** Conclusion is exactly one of: Sustainable Plan / Conditional (capacity) / Over-Commercialization Risk / Inconclusive; disclosure appears before the conclusion.

---

## Skill File Format Specification

```markdown
---
name: {skill-name}
description: {one-line summary}
---
## Role & Persona
## Workflow (Harness Flow)
## Sub-skills Available   (main.md only)
## Tools
## Output Format
## Quality Gates
```

---

## E2E Execution Flow

```
1. User invokes /craft-village-heritage-tourism [query]
2. main.md -> Pre-Flight language/intent detection
3. sub-gather-requirements -> structured requirements
4. sub-evidence-collector -> data bundle
5. sub-core-analysis -> experiences/IP/capacity/sustainability scorecard (via tools)
6. sub-knowledge-updater -> academic evidence entries
7. sub-advisor -> final draft (disclosure before conclusion)
8. main.md Quality Gate -> verify, auto-fix, deliver (router re-dispatches on failure)
```

**Error handling:** primary sources fail -> fallback chain -> knowledge base ->
explicit limitation flag; never silently proceed with stale data.

---

## SECOND-KNOWLEDGE-BRAIN Integration

- **Sources crawled:** academic databases + domain RSS + standards docs
- **Crawl config:** `KNOWLEDGE_CONFIG` in `tools/knowledge_updater.py`
- **Seed pipeline:** `scripts/seed_knowledge_base.py` (idempotent, 8 foundational references)
- **Dedup:** SHA256 of DOI/URL (case/whitespace-insensitive)
- **Scoring:** recency + keyword relevance + citation count

---

## Quality Gates Definition

Universal gates U1-U6 (see library SKILL-STANDARD.md) plus the domain gates
defined in `skills/main.md`: G1, G2, G3, G4.

---

## Architectural Enhancements (Production-Grade, Open-Source)

- **Flexible agent and skill architecture:** chain-of-thought router over the 5 sub-skills with a modular skill-registry pattern (`config/SKILL.md`).
- **Hooks:** `config/hooks.py` provides a `HookRegistry` with 25+ lifecycle events, priority execution, an audit trail, and performance monitoring.
- **Tools:** `config/tools.py` provides a `ToolRegistry` with schema validation and execution handlers; 5 built-in tools with real computations (carrying_capacity, community_benefit, experience_design, knowledge_query, web_search).
- **SKILL.md:** `config/SKILL.md` documents how skills are registered, resolved, executed, and validated, including input/output JSON schemas.
- **Modular directories:**
  - `/scripts`: automation, database seeding (`seed_knowledge_base.py`), local setup (`setup.py`).
  - `/references`: domain methods (`domain-methods.md`) and prompt base-templates (`prompt-templates.md`) used for RAG/agent grounding.
  - `/assets`: static resources, system diagrams (`system-diagrams.md`), and JSON schemas (`schemas.json`).
  - `/config`: type-safe configuration (`SystemConfig`, env variables, LLM parameters, feature flags), hooks, logging, and tools.
- **Execution and quality standards:** context-window management (`available_context_budget()`), token consumption control, production-grade error handling with graceful fallbacks, and structured logging.

---

## Test Scenarios

See `tests/test-scenarios.md` for 5+ concrete scenario tests. The validator
`tools/run_test_scenarios.py` runs 140 checks covering the 8-File Contract, the
modular architecture, open-source docs, the knowledge base, quality gates,
verdicts, and live execution of the built-in tools.

---

## Key Design Decisions

1. Domain sub-skills kept separate (distinct methods/data).
2. Authoritative domain sources as primary; global fallback secondary.
3. Disclosure enforced at the quality-gate level, not optional.
4. SECOND-KNOWLEDGE-BRAIN as living memory updated by crawl pipeline and seeded idempotently.
5. Graceful degradation to knowledge base with explicit limitation flags.
6. Chain-of-thought router re-dispatches failing sub-skills before escalating degradation.
7. Registered tools produce reproducible numbers instead of hand-waved estimates.

---

## Idea (Vietnamese)

> Tạo Agent "Cố vấn Quy hoạch và Phát triển Làng nghề Thủ công Mỹ nghệ gắn với Du lịch Di sản", tự động thiết kế không gian trưng bày và trải nghiệm cho du khách, đưa ra các đề xuất bảo tồn dựa trên các phương pháp đánh giá uy tín trên thế giới và đưa ra các đề xuất, giải pháp cải tiến, không ngừng đi crawl data từ các tài liệu bảo tồn văn hóa của các tổ chức quốc tế hoặc document uy tín liên quan để cập nhật kiến thức cho Agent ngày càng tốt hơn, xu hướng hơn.