# Changelog

All notable changes to the craft-village-heritage-tourism project are documented in this file.

The format is based on Keep a Changelog (https://keepachangelog.com/en/1.0.0/), and this project adheres to Semantic Versioning (https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- GI / artisan IP registry integration for community-benefit scoring.
- Real-time visitor-flow feeds for dynamic carrying-capacity adjustment.
- Multi-village comparative benchmarking.
- Multilingual (Vietnamese/English/French) interpretive template generation.

## [1.0.0] - 2026-07-15

### Added

#### Architecture and Infrastructure
- Configuration System (config/__init__.py): type-safe SystemConfig with LLMConfig, CrawlConfig, QualityGateConfig, DegradationConfig; environment variable support; feature flags; configuration validation.
- Hook System (config/hooks.py): HookRegistry for lifecycle event management; 25+ event types (skill, sub-skill, gate, data, knowledge, degradation, router, system); priority-based execution; performance tracking; built-in logging, monitoring, and audit-trail hooks.
- Logging System (config/logging.py): structured logging with LogEntry and performance tracking; 11 log categories; PerformanceMetrics with execution tracking; context propagation; multi-logger support with file and console output.
- Tool System (config/tools.py): ToolRegistry for dynamic tool execution; rich tool schemas with parameter validation; ToolHandler abstract base class; 5 built-in tools (web_search, knowledge_query, carrying_capacity, community_benefit, experience_design) with real computations; performance statistics and error tracking.

#### Documentation
- SKILL.md Registry (config/SKILL.md): comprehensive skill registry documentation with input/output schemas, tool integration, quality gate validation, and extension points.
- Domain Methods Reference (references/domain-methods.md): authoritative methods (experience design, interpretation, community/IP, carrying capacity, sustainability), decision trees, troubleshooting, and calculation formulas.
- Prompt Templates (references/prompt-templates.md): standardized templates for all outputs, language-specific templates, error handling templates, and tool invocation templates.
- System Diagrams (assets/system-diagrams.md): architecture, router flow, data flow, quality gate enforcement, knowledge pipeline, degradation levels, tool invocation, and logging diagrams.
- JSON Schemas (assets/schemas.json): schema definitions for skill input/output, log entries, tool schemas, quality gates, and degradation levels.

#### Automation
- Setup Script (scripts/setup.py): installation, directory creation, sample configuration, and test execution.
- Knowledge Base Seeding (scripts/seed_knowledge_base.py): idempotent seeding with 8 foundational references (UNESCO, UNWTO, WIPO, peer-reviewed heritage-tourism literature).

#### Open Source Files
- LICENSE (MIT), CONTRIBUTING.md, CODE_OF_CONDUCT.md, CONTRIBUTORS.md, DIVERSITY.md, SECURITY.md, CHANGELOG.md.
- GitHub templates: CODEOWNERS, pull request template, security policy, bug report, feature request.

### Changed
- README.md: complete rewrite with architectural enhancements and usage.
- PROJECT-detail.md: added architectural enhancements and router description.
- PROJECT-DEVELOPMENT-PHASE-TRACKING.md: added Phase 6 architectural enhancements; all phases 100 percent.
- skills/main.md: enhanced with chain-of-thought router, hooks, and tool integration.
- SECOND-KNOWLEDGE-BRAIN.md: enriched with traceable DOIs and authoritative bodies.
- tools/run_test_scenarios.py: extended to validate the new modular structure (config, scripts, references, assets, open-source docs).

### Improved
- Zero placeholders or TODO comments; 100 percent functional code.
- Type hints on all function signatures.
- Comprehensive docstrings.
- Production-grade error handling with graceful fallbacks.
- Structured logging with performance tracking.
- Context-window management via available_context_budget().
- Modular directory structure (config, references, assets, scripts).

## [0.9.0] - 2026-07-10

### Added
- Main harness with 6-step execution protocol.
- 5 sub-skills (requirements, evidence, core-analysis, knowledge-updater, advisor).
- 10 quality gates (U1-U6 universal + G1-G4 domain).
- Graceful degradation with 5 levels.
- Language detection (English, Vietnamese).
- SECOND-KNOWLEDGE-BRAIN.md with seeded references.
- knowledge_updater.py with crawl pipeline (ArXiv, Semantic Scholar, RSS), SHA256 dedup, composite scoring.
- 5 comprehensive test scenarios and validators.

## Version Format
- MAJOR: incompatible API changes.
- MINOR: backwards-compatible functionality additions.
- PATCH: backwards-compatible bug fixes.

## Contributors
See CONTRIBUTORS.md for the full list. Thank you to all who contribute.