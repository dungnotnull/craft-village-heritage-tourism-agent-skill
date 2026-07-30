"""
setup.py - Installation and configuration script for craft-village-heritage-tourism.

Automates project setup: dependency installation, directory creation, sample
configuration generation, and test execution. Designed to be idempotent and
safe to re-run.
"""
import argparse
import subprocess
import sys
from pathlib import Path
from typing import List


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def run_command(cmd: List[str], description: str) -> bool:
    """Run a command and report success or failure."""
    print(f"\n[SETUP] {description}...")
    print(f"[SETUP] Running: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("[SETUP] Success")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as exc:
        print("[SETUP] Failed")
        print(f"[SETUP] Error: {exc.stderr}")
        return False


def install_dependencies(upgrade: bool = False) -> bool:
    """Install Python dependencies from requirements.txt."""
    requirements_file = PROJECT_ROOT / "requirements.txt"
    if not requirements_file.exists():
        print(f"[SETUP] Requirements file not found: {requirements_file}")
        return False
    cmd = [sys.executable, "-m", "pip", "install", "-r", str(requirements_file)]
    if upgrade:
        cmd.append("--upgrade")
    return run_command(cmd, "Installing dependencies")


def verify_installation() -> bool:
    """Verify that required packages and the config package import cleanly."""
    required_packages = ["feedparser", "dateutil", "requests"]
    print("\n[SETUP] Verifying installation...")
    all_installed = True
    for package in required_packages:
        module = package.replace("-", "_")
        try:
            __import__(module)
            print(f"[SETUP] OK  {package}")
        except ImportError:
            print(f"[SETUP] MISSING {package}")
            all_installed = False

    # Verify the config package (no third-party deps) loads and validates.
    try:
        sys.path.insert(0, str(PROJECT_ROOT))
        from config import get_config, validate_config  # type: ignore
        config = get_config()
        errors = validate_config(config)
        if errors:
            print(f"[SETUP] config validation errors: {errors}")
            all_installed = False
        else:
            print("[SETUP] OK  config package (SystemConfig valid)")
    except Exception as exc:
        print(f"[SETUP] config package import failed: {exc}")
        all_installed = False

    return all_installed


def create_directory_structure() -> bool:
    """Create required directory structure."""
    directories = [
        PROJECT_ROOT / "logs",
        PROJECT_ROOT / "config",
        PROJECT_ROOT / "scripts",
        PROJECT_ROOT / "references",
        PROJECT_ROOT / "assets",
        PROJECT_ROOT / "tests",
        PROJECT_ROOT / "skills",
        PROJECT_ROOT / "tools",
    ]
    print("\n[SETUP] Creating directory structure...")
    all_created = True
    for directory in directories:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"[SETUP] OK  {directory.relative_to(PROJECT_ROOT)}")
        except Exception as exc:
            print(f"[SETUP] FAILED {directory}: {exc}")
            all_created = False
    return all_created


def create_sample_config() -> bool:
    """Create a sample .env.example configuration file."""
    config_file = PROJECT_ROOT / ".env.example"
    sample_config = """# Craft-Village Heritage Tourism - Configuration

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/system.log

# LLM Configuration
LLM_MODEL=claude-opus-4-7
LLM_MAX_TOKENS=4096

# Feature Flags (comma-separated)
FEATURE_FLAGS=enable_web_search,enable_semantic_scholar,enable_graceful_degradation,enable_carrying_capacity_model,enable_community_benefit_check

# Language
DEFAULT_LANGUAGE=en

# Knowledge Update Schedule
ENABLE_AUTO_UPDATE=true
"""
    try:
        config_file.write_text(sample_config.strip(), encoding="utf-8")
        print(f"\n[SETUP] Created sample configuration: {config_file}")
        print("[SETUP] Copy to .env and customize as needed")
        return True
    except Exception as exc:
        print(f"\n[SETUP] Failed to create sample config: {exc}")
        return False


def run_tests() -> bool:
    """Run project tests to verify setup."""
    print("\n[SETUP] Running tests...")
    test_script = PROJECT_ROOT / "tools" / "test_knowledge_updater.py"
    if test_script.exists():
        if not run_command([sys.executable, str(test_script)], "Testing knowledge updater"):
            return False
    scenarios_script = PROJECT_ROOT / "tools" / "run_test_scenarios.py"
    if scenarios_script.exists():
        if not run_command([sys.executable, str(scenarios_script)], "Running test scenarios"):
            return False
    return True


def print_summary(success: bool) -> None:
    """Print setup summary."""
    print("\n" + "=" * 60)
    if success:
        print("[SETUP] Setup completed successfully!")
        print("\nNext steps:")
        print("1. Copy .env.example to .env and customize")
        print("2. Review CLAUDE.md for usage instructions")
        print("3. Invoke the skill: /craft-village-heritage-tourism [your query]")
    else:
        print("[SETUP] Setup completed with errors!")
        print("\nPlease resolve the errors above and run setup again.")
    print("=" * 60)


def main() -> None:
    """Main setup routine."""
    parser = argparse.ArgumentParser(
        description="Setup craft-village-heritage-tourism project"
    )
    parser.add_argument("--upgrade", action="store_true", help="Upgrade dependencies to latest versions")
    parser.add_argument("--skip-tests", action="store_true", help="Skip running tests after setup")
    parser.add_argument("--verify-only", action="store_true", help="Only verify existing installation")
    args = parser.parse_args()

    print("[SETUP] Craft-Village Heritage Tourism - Setup")
    print(f"[SETUP] Python version: {sys.version}")
    print(f"[SETUP] Project root: {PROJECT_ROOT}")

    if args.verify_only:
        success = verify_installation()
        print_summary(success)
        sys.exit(0 if success else 1)

    success = True
    if not create_directory_structure():
        success = False
    if not install_dependencies(upgrade=args.upgrade):
        success = False
    if not verify_installation():
        success = False
    if not create_sample_config():
        success = False
    if not args.skip_tests and success:
        if not run_tests():
            success = False

    print_summary(success)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()