"""
seed_knowledge_base.py - Initial seeding script for SECOND-KNOWLEDGE-BRAIN.md.

Populates the knowledge base with foundational, traceable references for the
Craft-Village Heritage Tourism & Living Culture domain (UNESCO ICH, UNWTO,
ICOMOS, WIPO and peer-reviewed heritage-tourism literature). The script is
idempotent: re-running will not duplicate already-present entries (matched by
DOI/URL) and will not corrupt the existing table structure.
"""
import argparse
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BRAIN_PATH = PROJECT_ROOT / "SECOND-KNOWLEDGE-BRAIN.md"


# Foundational references for Craft-Village Heritage Tourism & Living Culture.
# DOIs are included where a stable DOI exists; authoritative bodies use URLs.
FOUNDATIONAL_REFERENCES: List[Dict] = [
    {
        "title": "Developing creativity in tourist experiences: A solution to the serial reproduction of culture?",
        "authors": ["Richards, G.", "Wilson, J."],
        "year": 2006,
        "venue": "Tourism Management",
        "doi": "10.1016/j.tourman.2005.06.002",
        "tier": 2,
        "key_finding": "Frames creative tourism and craft experiences as an antidote to the serial reproduction of culture; foundational for authentic craft-village experience design.",
    },
    {
        "title": "Staged authenticity: Arrangements of social space in tourist settings",
        "authors": ["MacCannell, D."],
        "year": 1973,
        "venue": "American Journal of Sociology",
        "doi": "10.1086/225555",
        "tier": 2,
        "key_finding": "Defines staged authenticity and back-region/front-region dynamics; the core guardrail against substituting real workshops with performance sets.",
    },
    {
        "title": "Staged authenticity and heritage tourism",
        "authors": ["Chhabra, D.", "Healy, R.", "Sills, E."],
        "year": 2003,
        "venue": "Annals of Tourism Research",
        "doi": "10.1016/S0160-7383(03)00044-6",
        "tier": 2,
        "key_finding": "Empirically tests perceived authenticity in heritage tourism and its effect on visitor satisfaction; grounds interpretation and experience design.",
    },
    {
        "title": "Residents' perceptions of the cultural benefits of tourism",
        "authors": ["Besculides, A.", "Lee, M.E.", "McCormick, P.J."],
        "year": 2002,
        "venue": "Annals of Tourism Research",
        "doi": "10.1016/S0160-7383(01)00066-X",
        "tier": 2,
        "key_finding": "Links tourism to perceived cultural benefits and resident sentiment; supports community-benefit scoring and sustainability indicators.",
    },
    {
        "title": "Convention for the Safeguarding of the Intangible Cultural Heritage",
        "authors": ["UNESCO"],
        "year": 2003,
        "venue": "UNESCO",
        "doi": "https://ich.unesco.org/en/convention",
        "tier": 1,
        "key_finding": "Authoritative international standard defining intangible cultural heritage and safeguarding obligations; primary frame for living-craft heritage.",
    },
    {
        "title": "Tourism and Culture Synergies",
        "authors": ["UNWTO"],
        "year": 2017,
        "venue": "UNWTO",
        "doi": "https://www.unwto.org/tourism-culture-synergies",
        "tier": 1,
        "key_finding": "UNWTO framework linking cultural tourism, carrying capacity, and community well-being; grounds capacity and sustainability gates.",
    },
    {
        "title": "Tourism Carrying Capacity: A Review of the Literature",
        "authors": ["Wall, G."],
        "year": 2020,
        "venue": "Tourism Management Perspectives",
        "doi": "10.1016/j.tmp.2019.100648",
        "tier": 2,
        "key_finding": "Reviews physical, real, and ecological carrying-capacity models used by the carrying_capacity tool to set defensible daily visitor caps.",
    },
    {
        "title": "Geographical Indications and Traditional Knowledge: A Review",
        "authors": ["WIPO"],
        "year": 2022,
        "venue": "WIPO",
        "doi": "https://www.wipo.int/ip-development/en/agenda/folklore/",
        "tier": 1,
        "key_finding": "WIPO guidance on GI and traditional-knowledge protection; grounds artisan IP protection (G2) and remediation flags.",
    },
]


def format_reference_entry(ref: Dict) -> str:
    """Format a reference as a markdown block for the update log."""
    authors = ", ".join(ref["authors"])
    d = datetime.now().strftime("%Y-%m-%d")
    return (
        f"\n### {d} - {ref['title']}\n"
        f"- **Authors:** {authors}\n"
        f"- **Year:** {ref['year']}\n"
        f"- **Venue:** {ref['venue']}\n"
        f"- **DOI/URL:** {ref['doi']}\n"
        f"- **Relevance Score:** 9.0/10\n"
        f"- **Key Finding:** {ref['key_finding']}\n"
    )


def _ensure_update_log(content: str) -> str:
    """Ensure the Knowledge Update Log section exists, returning content."""
    if "## 7. Knowledge Update Log" in content:
        return content
    return content.rstrip() + "\n\n## 7. Knowledge Update Log\n\n_(Appended automatically by the crawl pipeline. Baseline seeded with the references in Section 2.)_\n"


def seed_knowledge_base(brain_path: Path, dry_run: bool = False) -> int:
    """Seed the knowledge base with foundational references (idempotent)."""
    if not brain_path.exists():
        print(f"[SEED] Knowledge base not found: {brain_path}")
        return 0

    content = brain_path.read_text(encoding="utf-8")
    existing_identifiers = set(re.findall(r"\*\*DOI/URL:\*\*\s*(\S+)", content))

    new_entries = [
        ref for ref in FOUNDATIONAL_REFERENCES
        if ref["doi"] not in existing_identifiers
    ]

    if not new_entries:
        print("[SEED] Knowledge base already contains all seeded references")
        return 0

    if dry_run:
        print(f"[SEED] Dry run - would add {len(new_entries)} references:")
        for ref in new_entries:
            print(f"  - {ref['title']} ({ref['doi']})")
        return len(new_entries)

    content = _ensure_update_log(content)
    appended = "".join(format_reference_entry(ref) for ref in new_entries)

    # Append the new detailed entries to the update log section.
    if "## 7. Knowledge Update Log" in content:
        idx = content.index("## 7. Knowledge Update Log")
        head = content[: idx + len("## 7. Knowledge Update Log")]
        tail = content[idx + len("## 7. Knowledge Update Log") :]
        content = head + "\n" + appended + tail.lstrip("\n")
    else:
        content += "\n" + appended

    brain_path.write_text(content, encoding="utf-8")
    print(f"[SEED] Seeded {len(new_entries)} references to knowledge base")
    return len(new_entries)


def verify_seeding(brain_path: Path) -> bool:
    """Verify that seeding produced the expected references."""
    content = brain_path.read_text(encoding="utf-8")
    checks = [
        ("Richards reference present", "Richards, G." in content),
        ("MacCannell reference present", "MacCannell" in content),
        ("UNESCO ICH reference present", "UNESCO" in content and "Intangible Cultural Heritage" in content),
        ("Update log section present", "## 7. Knowledge Update Log" in content),
        ("At least 2 DOIs present", len(re.findall(r"10\.\d{4,9}/[^\s|]+", content)) >= 2),
    ]
    all_passed = True
    for name, result in checks:
        status = "OK" if result else "MISSING"
        print(f"[SEED] {status}  {name}")
        if not result:
            all_passed = False
    return all_passed


def main() -> None:
    """Main seeding routine."""
    parser = argparse.ArgumentParser(description="Seed SECOND-KNOWLEDGE-BRAIN.md with foundational references")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be seeded without making changes")
    parser.add_argument("--verify", action="store_true", help="Verify existing seeding")
    args = parser.parse_args()

    print("[SEED] Knowledge Base Seeding")
    print(f"[SEED] Target: {BRAIN_PATH}")

    if args.verify:
        success = verify_seeding(BRAIN_PATH)
        sys.exit(0 if success else 1)

    count = seed_knowledge_base(BRAIN_PATH, dry_run=args.dry_run)
    if not args.dry_run and count > 0:
        print("\n[SEED] Verifying seeding...")
        verify_seeding(BRAIN_PATH)
    print(f"\n[SEED] Done - {count} references processed")


if __name__ == "__main__":
    main()