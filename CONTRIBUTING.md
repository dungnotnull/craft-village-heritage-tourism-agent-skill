# Contributing to Craft-Village Heritage Tourism

Thank you for your interest in contributing to the craft-village-heritage-tourism project. This document provides guidelines and instructions for contributors.

## Table of Contents
- Code of Conduct
- Getting Started
- Development Workflow
- Coding Standards
- Testing Guidelines
- Documentation Standards
- Pull Request Process
- Issue Reporting

## Code of Conduct
Please read and follow our Code of Conduct (CODE_OF_CONDUCT.md). We expect all contributors to adhere to these guidelines.

## Getting Started

### Prerequisites
- Python 3.11 or higher.
- Familiarity with Claude Code skills.
- Basic understanding of craft-village heritage tourism and living culture (helpful but not required).

### Setup Development Environment
1. Fork and clone the repository.
2. Create a virtual environment: python -m venv venv ; then activate it.
3. Install dependencies: pip install -r requirements.txt.
4. Run the setup script: python scripts/setup.py.
5. Run tests to verify setup: python tools/run_test_scenarios.py.

## Development Workflow

### 1. Create a Branch
Create a new branch for your contribution (feature/your-feature-name or fix/your-bug-fix).

### 2. Make Your Changes
- Follow the Coding Standards.
- Add tests for new functionality.
- Update documentation as needed.
- Ensure all tests pass.

### 3. Commit Your Changes
Use conventional commit prefixes:
- feat: new feature.
- fix: bug fix.
- docs: documentation changes.
- test: test additions or changes.
- refactor: code refactoring.
- style: code style changes.
- perf: performance improvements.
- chore: maintenance tasks.

### 4. Push and Create Pull Request
Push your branch and create a pull request on GitHub.

## Coding Standards

### Python Code
- Type Hints: use type hints for all function parameters and return values.
- Docstrings: include docstrings for all public functions and classes.
- PEP 8: follow PEP 8 style guidelines.
- Error Handling: always handle exceptions gracefully.
- Logging: use structured logging from config.logging.
- Configuration: access configuration via config.get_config().

### Example

    from typing import Optional, Dict, Any
    from config.logging import get_logger
    from config import get_config

    logger = get_logger(__name__)

    def analyze_village(village: str, craft: str) -> Dict[str, Any]:
        """Analyze a craft village and return a structured plan.

        Args:
            village: village name.
            craft: primary craft.

        Returns:
            Dictionary containing the analysis and plan.
        """
        config = get_config()
        logger.info("skill", "Starting analysis", village=village, craft=craft)
        return {"village": village, "craft": craft}

### Markdown Files (Skills)
- Frontmatter: all skill files must have YAML frontmatter.
- Sections: include all required sections (Role, Workflow, Tools, Output, Gates).
- Quality: production-grade content, no placeholders.
- Language: English with Vietnamese translations where applicable.

### Configuration Files
- Type Safety: use dataclasses for configuration.
- Validation: include validation logic.
- Documentation: document all configuration options.
- Defaults: provide sensible defaults.

## Testing Guidelines

### Test Coverage
- New Features: add test scenarios for all new functionality.
- Bug Fixes: add regression tests for bug fixes.

### Running Tests
    python tools/test_knowledge_updater.py
    python tools/run_test_scenarios.py

### Test Scenarios
Add new test scenarios to tests/test-scenarios.md following the existing format:
    ## Scenario N: Descriptive Name
    - Input: input description
    - Expected: expected behavior
    - Gates: relevant gates
    - Verdict target: expected verdict

## Documentation Standards

### Code Documentation
- Docstrings for all public functions and classes.
- Comments explain why, not what.
- Type hints for all function signatures.
- Usage examples for complex functions.

### Skill Documentation
- Update config/SKILL.md when adding or modifying skills.
- Document input/output schemas.
- Include usage examples.

### User Documentation
- Update README.md for user-facing changes.
- Add entries to CHANGELOG.md for all changes.

## Pull Request Process

### Before Submitting
1. Ensure all tests pass.
2. Update relevant documentation.
3. Add an entry to CHANGELOG.md.
4. Clean commit history with proper messages.

### PR Description
Include a summary, type of change, testing performed, documentation updates, and a checklist confirming code follows project standards, tests pass, and the changelog is updated.

### Review Process
1. Automated checks run tests and validation.
2. At least one maintainer review is required.
3. Address review feedback.
4. Approval from maintainers is required before merge.

## Issue Reporting

### Bug Reports
Include a description, steps to reproduce, expected and actual behavior, environment details, and relevant logs.

### Feature Requests
Include a description, use case, proposed solution, alternatives considered, and impact.

For questions and discussions, use GitHub Discussions and search existing issues first.

## Recognition
Contributors are recognized in CONTRIBUTORS.md and release notes for significant contributions.

## License
By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing to craft-village-heritage-tourism.