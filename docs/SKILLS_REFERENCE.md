# Skills Reference

The repository's `main` branch contained **384 skill directories**, each with a `SKILL.md`, at the time of this audit. The directory tree is the source of truth for the installed count; README catalog sections are descriptive groupings and must be kept synchronized with it.

## Catalog sections

| Section | Unique skills listed |
|---|---:|
| Anthropic | 16 |
| Matt Pocock engineering | 22 |
| Addy Osmani agent skills | 22 |
| Curated | 25 |
| Animation | 8 |
| Google Cloud | 17 |
| Hugging Face ML/AI | 3 |
| Awesome LLM agent skills | 5 |
| Karpathy guidelines | 1 |
| Wondelai book skills | 62 |
| Project management | 67 |
| iOS & Swift | 16 |
| Obsidian | 5 |
| Web & framework | 35 |
| Security testing | 42 |
| Custom enhanced | 10 |
| Copilot community | 24 |
| Additional / not yet grouped | 4 |
| **Total** | **384** |

## Skills omitted from the previous README catalog

These four directories existed in the repository tree but were absent from the previous README catalog:

- `dummy-dataset` — generate realistic sample datasets for development and testing.
- `teach` — structured teaching workflow for learning a skill or concept.
- `terraform-skill` — Terraform/OpenTofu infrastructure-as-code guidance.
- `test-automator` — test automation and quality-engineering guidance.

They are kept in an explicit additional group until their upstream collection/category metadata is verified. Do not infer provenance from the skill name alone.

## Duplicate catalog entry corrected

`system-design` appeared twice in the previous README list: once under Wondelai Book Skills and once under Custom Enhanced Skills. There is one skill directory with that name. This reference counts it once, under Wondelai Book Skills.

## Source and license verification

A catalog entry is not proof that the skill's upstream source, author, or license is correct. For redistribution, inspect the frontmatter and source repository for each skill, preserve applicable notices, and check the current license terms. The root MIT license does not override third-party license conditions.

## Generate the authoritative inventory

Generate the full name/description inventory from the actual skill files:

```bash
python scripts/generate_catalog.py
```

This writes `docs/SKILLS_INVENTORY.generated.md`. Run the structural validator separately:

```bash
python scripts/validate_catalog.py
```

It reports the actual directory count, missing `SKILL.md` files, missing required frontmatter fields, directory/name mismatches, and duplicate skill names. It intentionally does not execute skill instructions or claim that they are safe.
