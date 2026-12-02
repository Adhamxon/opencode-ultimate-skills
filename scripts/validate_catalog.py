#!/usr/bin/env python3
"""Validate the structure and minimal frontmatter of .opencode/skills.

Run from the repository root: python scripts/validate_catalog.py
No third-party packages are required. This is a structural check, not a
security review and not a complete YAML parser.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".opencode" / "skills"
EXPECTED_COUNT = 384
REQUIRED_FIELDS = ("name", "description")


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}

    values: dict[str, str] = {}
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if match:
            key, value = match.groups()
            values[key] = value.strip().strip('"').strip("'")
    return values


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found: {SKILLS_DIR}")
        return 2

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    errors: list[str] = []
    seen_names: dict[str, Path] = {}

    if len(skill_dirs) != EXPECTED_COUNT:
        errors.append(
            f"Expected {EXPECTED_COUNT} skill directories, found {len(skill_dirs)}. "
            "Update EXPECTED_COUNT only after reviewing the catalog change."
        )

    for directory in skill_dirs:
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{directory.relative_to(ROOT)}: missing SKILL.md")
            continue

        try:
            content = skill_file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{skill_file.relative_to(ROOT)}: cannot read UTF-8 file: {exc}")
            continue

        metadata = parse_frontmatter(content)
        if not metadata:
            errors.append(f"{skill_file.relative_to(ROOT)}: missing or malformed frontmatter")
            continue

        for field in REQUIRED_FIELDS:
            if not metadata.get(field):
                errors.append(f"{skill_file.relative_to(ROOT)}: missing frontmatter field '{field}'")

        name = metadata.get("name", "")
        if name and name != directory.name:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: frontmatter name '{name}' "
                f"does not match directory '{directory.name}'"
            )
        if name:
            if name in seen_names:
                errors.append(
                    f"duplicate skill name '{name}': {seen_names[name].relative_to(ROOT)} "
                    f"and {skill_file.relative_to(ROOT)}"
                )
            else:
                seen_names[name] = skill_file

    print(f"Skill directories: {len(skill_dirs)}")
    print(f"Unique frontmatter names: {len(seen_names)}")
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for item in errors:
            print(f" - {item}")
        return 1

    print("PASS: skill directory structure and required frontmatter checks passed.")
    print("NOTE: this does not execute or security-audit skill instructions.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
