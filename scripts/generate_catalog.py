#!/usr/bin/env python3
"""Generate a Markdown inventory from the installed skill directories.

Run from the repository root:
    python scripts/generate_catalog.py

Writes docs/SKILLS_INVENTORY.generated.md. The generated inventory is based
on local SKILL.md frontmatter and does not certify the content or license.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".opencode" / "skills"
OUTPUT = ROOT / "docs" / "SKILLS_INVENTORY.generated.md"


def metadata_from(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {}
    result: dict[str, str] = {}
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if match:
            key, value = match.groups()
            result[key] = value.strip().strip('"').strip("'")
    return result


def main() -> int:
    if not SKILLS_DIR.is_dir():
        raise SystemExit(f"Skills directory not found: {SKILLS_DIR}")

    rows: list[tuple[str, str, str]] = []
    for directory in sorted((p for p in SKILLS_DIR.iterdir() if p.is_dir()), key=lambda p: p.name.casefold()):
        path = directory / "SKILL.md"
        if not path.is_file():
            rows.append((directory.name, "", "MISSING SKILL.md"))
            continue
        try:
            metadata = metadata_from(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            rows.append((directory.name, "", f"READ ERROR: {exc}"))
            continue
        name = metadata.get("name", "") or directory.name
        description = metadata.get("description", "") or "(No description in frontmatter)"
        description = re.sub(r"\s+", " ", description).replace("|", "\\|")
        rows.append((name, directory.name, description))

    lines = [
        "# Generated Skills Inventory",
        "",
        f"Generated from `{len(rows)}` directories under `.opencode/skills/`.",
        "",
        "> Generated file. Re-run `python scripts/generate_catalog.py` after changing the skill collection.",
        "> This inventory reflects frontmatter only; it is not a security, quality, or license certification.",
        "",
        "| Skill name | Directory | Description |",
        "|---|---|---|",
    ]
    lines.extend(f"| `{name}` | `{folder}` | {description} |" for name, folder, description in rows)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} with {len(rows)} entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
