# TEST_RESULTS.md - Skill 294: craft-village-heritage-tourism

## Validation Summary

| Suite | Checks | Passed | Result |
|-------|--------|--------|--------|
| Knowledge updater unit tests (`tools/test_knowledge_updater.py`) | hash, score, format | 3/3 | PASS |
| Structural & content validator (`tools/run_test_scenarios.py`) | full suite | 140/140 | PASS |
| Knowledge base seeding (`scripts/seed_knowledge_base.py --verify`) | seeding integrity | 5/5 | PASS |
| Config package (import + validate + tool execution) | live execution | embedded in validator | PASS |

**Overall: PRODUCTION READY v1.0.0 - all validators pass.**

## Validator Coverage (tools/run_test_scenarios.py, 140 checks)

The validator covers:

1. **Core file structure (8-File Contract)** - CLAUDE.md, PROJECT-detail.md, PROJECT-DEVELOPMENT-PHASE-TRACKING.md, README.md, SECOND-KNOWLEDGE-BRAIN.md, skills/main.md, tools, tests, requirements.txt, .gitignore.
2. **Modular files** - config/ (5 files), scripts/ (3 files), references/ (2 files), assets/ (2 files).
3. **Open-source docs** - LICENSE, CHANGELOG.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, CONTRIBUTORS.md, DIVERSITY.md, SECURITY.md, .github templates (5 files).
4. **Sub-skill set** - exactly the 5 expected sub-skills.
5. **Frontmatter and sections** - each sub-skill and main.md has name+description and required sections (Role, Workflow, Output Format, Quality Gates).
6. **Quality gate coverage** - U1-U6 and G1-G4 present; all 4 verdicts present.
7. **Knowledge base** - evidence hierarchy tiers, >=2 DOI-cited references (10 present), key-papers table, core methods, data sources, self-update protocol.
8. **Test scenarios** - >=5 scenarios, degraded case, comparison/conflict case, G1/G2/G3 referenced.
9. **knowledge_updater.py** - KNOWLEDGE_CONFIG, SHA256 dedup, scoring, dry-run flag.
10. **PDPT/README/PROJECT-detail** - 100% markers, Phase 5/6, usage, Idea (Vietnamese), harness architecture.
11. **Config package (live)** - SystemConfig project name/domain, clean validation, all 5 tools registered, and real execution of carrying_capacity (verdict valid), community_benefit (0-10 score), experience_design (modules), knowledge_query; hook emission; structured logger.
12. **assets/schemas.json** - valid JSON with key definitions and the verdict enum.
13. **references and assets content** - carrying capacity and community benefit methods, advisory template, architecture and degradation diagrams.
14. **seed script and CHANGELOG** - foundational references, idempotency, 1.0.0 release.

## Test scenario coverage

`tests/test-scenarios.md` defines 5+ end-to-end scenarios covering:
- a standard/object analysis case,
- a minimal-input / default case,
- a comparison case,
- a risk/feasibility or conflict case,
- a degraded-mode case (missing input / unreachable sources) with a LIMITATION notice.

All universal gates U1-U6 and all domain gates (G1, G2, G3, G4) are exercised across the scenarios. All verdict categories (Sustainable Plan, Conditional (capacity), Over-Commercialization Risk, Inconclusive) are covered.

## How to reproduce

```bash
python tools/test_knowledge_updater.py
python tools/run_test_scenarios.py
python scripts/seed_knowledge_base.py --verify
```