# craft-village-heritage-tourism

**Craft Village Heritage Tourism Planning Advisor**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Status: Production Ready](https://img.shields.io/badge/status-production--ready-success.svg)](PROJECT-DEVELOPMENT-PHASE-TRACKING.md)

A professional-grade Claude Code harness for **Craft-Village Heritage Tourism & Living Culture** - gathers real-time
authoritative data, applies recognized domain methods, integrates academic
research, and delivers evidence-backed, risk-disclosed outputs.

<details>
<summary><b>Features (click to expand)</b></summary>

- Real-time data aggregation from authoritative Craft-Village Heritage Tourism & Living Culture sources.
- Systematic domain methods: authentic experience design, interpretation, community/IP, carrying capacity, sustainability.
- Academic research integration with an auto-updating knowledge base.
- Risk/limitation-disclosed outputs with scenario coverage.
- Self-improving knowledge pipeline (weekly crawl + idempotent seeding).
- Chain-of-thought router over 5 sub-skills with quality-gate enforcement.
- Modular, type-safe configuration with feature flags and env overrides.
- Reusable lifecycle hooks and a schema-validated tool registry with real computations.
- Structured logging with performance tracking.
- Graceful degradation across 5 levels with explicit limitation banners.

</details>

## Why This Skill

Craft-Village Heritage Tourism & Living Culture practitioners face fragmented data, inconsistent methodology, and tools
that do not self-improve. This skill unifies authoritative real-time data, recognized
domain methods, and a continuously-updated academic knowledge base into one
evidence-backed, risk-disclosed workflow.

## Installation

```bash
pip install -r requirements.txt
python scripts/setup.py
```

Install skill files to `~/.claude/skills/` or use via project CLAUDE.md.

## Quick Start

```bash
/craft-village-heritage-tourism [your query]
```

Example:
```
/craft-village-heritage-tourism Plan authentic Bat Trang ceramics village tourism: experiences, community benefit, carrying capacity, and sustainability.
```

## Usage

| Trigger | Skill Response |
|---------|----------------|
| "Analyze craft-village heritage tourism case X" | Full evidenced report |
| "What methods apply to Y?" | Method-grounded guidance with citations |
| "Assess risk/feasibility of Z" | Risk-disclosed assessment with scenarios |
| "Explain method M in this domain" | Educational framing with evidence |

## Architecture

Harness flow: requirements -> evidence -> core analysis -> knowledge -> synthesis -> quality gate.
The orchestrator acts as a chain-of-thought router, re-dispatching failing sub-skills (max 2 retries) before escalating to a degradation level.

### File Structure

```
294-craft-village-heritage-tourism/
+-- CLAUDE.md, PROJECT-detail.md, PROJECT-DEVELOPMENT-PHASE-TRACKING.md
+-- README.md, SECOND-KNOWLEDGE-BRAIN.md, DEVELOPMENT-TRACKING.md
+-- requirements.txt, .gitignore
+-- LICENSE, CHANGELOG.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md
+-- CONTRIBUTORS.md, DIVERSITY.md, SECURITY.md
+-- skills/      main.md + 5 sub-skills
+-- tools/       knowledge_updater.py, test_knowledge_updater.py, run_test_scenarios.py
+-- config/      __init__.py (SystemConfig), hooks.py, logging.py, tools.py, SKILL.md
+-- scripts/     setup.py, seed_knowledge_base.py
+-- references/  domain-methods.md, prompt-templates.md
+-- assets/      schemas.json, system-diagrams.md
+-- tests/       test-scenarios.md, TEST_RESULTS.md
+-- .github/     CODEOWNERS, pull_request_template.md, SECURITY.md, ISSUE_TEMPLATE/
```

## Quality Gates

Universal gates U1-U6 plus domain gates G1-G4 (defined in `skills/main.md`):

- U1 >=3 sources cited, >=1 academic/authoritative
- U2 disclosure before recommendation
- U3 evidence hierarchy per source (Tier 1-4)
- U4 language matches user preference
- U5 output uses declared template
- U6 every claim traceable or flagged
- G1 authentic experiences designed
- G2 community benefit and artisan IP
- G3 carrying capacity and infrastructure
- G4 sustainability and marketing

## Data Sources

- UNESCO ICH & creative tourism references
- UNWTO cultural tourism references
- ICOMOS craft heritage references
- WIPO GI and traditional knowledge references
- Craft-village case studies
- Community-based tourism references
- IP/artisan references

## Testing

```bash
python tools/test_knowledge_updater.py
python tools/run_test_scenarios.py
python scripts/seed_knowledge_base.py --verify
```

The validator (`tools/run_test_scenarios.py`) runs 140 checks covering the 8-File Contract, the modular architecture (config, scripts, references, assets), open-source docs, the knowledge base, quality gates, verdicts, and live execution of the built-in tools (carrying_capacity, community_benefit, experience_design, knowledge_query).

## Knowledge Base

`SECOND-KNOWLEDGE-BRAIN.md` is auto-updated weekly via `tools/knowledge_updater.py` and seeded with foundational references via `scripts/seed_knowledge_base.py` (idempotent).

## Configuration

Type-safe configuration lives in `config/__init__.py` (`SystemConfig`) with environment-variable overrides and feature flags. See `config/SKILL.md` for the full skill registry, input/output JSON schemas, and tool integration guide.

```bash
cp .env.example .env   # created by scripts/setup.py
```

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md) and [DEVELOPMENT-TRACKING.md](DEVELOPMENT-TRACKING.md).

## Roadmap

- [x] Phase 0: Architecture
- [x] Phase 1: Core sub-skills (5)
- [x] Phase 2: Main harness + gates + router
- [x] Phase 3: Knowledge pipeline + seeding
- [x] Phase 4: Testing & validation
- [x] Phase 5: Integration & polish
- [x] Phase 6: Architectural enhancements - PRODUCTION READY v1.0.0

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). All contributions are welcome; please follow the Code of Conduct.

## License

MIT - see [LICENSE](LICENSE).

## Acknowledgments

- UNESCO, UNWTO, ICOMOS, and WIPO for authoritative heritage, tourism, and IP frameworks.
- The heritage-tourism research community (see SECOND-KNOWLEDGE-BRAIN.md).

## Citation

```bibtex
@software{craft-village-heritage-tourism,
  title = {craft-village-heritage-tourism: Craft Village Heritage Tourism Planning Advisor},
  year = {2026},
  version = {1.0.0}
}
```