# OpenCode Skills — Ultimate Agent Skill Collection

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![OpenCode](https://img.shields.io/badge/OpenCode-Ready-6C47FF)](https://opencode.ai)
[![Skills](https://img.shields.io/badge/Skills-384-success)](https://github.com/Adhamxon/opencode-ultimate-skills)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/Adhamxon/opencode-ultimate-skills/pulls)

A collection of **384 skills**, **9 specialized agents**, and **17 custom commands** for [OpenCode](https://opencode.ai). The collection covers software engineering, product work, design, cloud platforms, testing, and security workflows.

> **Catalog note:** Counts in this README are based on the repository's `main` tree at the time of this audit. Run `python scripts/validate_catalog.py` after changing the skills directory to check the count and metadata consistency. A skill's presence does not imply that its instructions have been independently security-certified.

## Contents

- [Features](#features)
- [Installation](#installation)
- [Agents](#agents)
- [Commands](#commands)
- [Skills catalog](#skills-catalog)
- [Configuration and security](#configuration-and-security)
- [Validation](#validation)
- [Documentation](#documentation)
- [License and attribution](#license-and-attribution)

## Features

- **384 skill directories**, each containing a `SKILL.md`.
- **9 agents**: fullstack developer, code reviewer, DevOps engineer, TDD developer, architect, security auditor, QA engineer, bug hunter, and designer.
- **17 custom commands** for build, test, review, debugging, deployment, security, documentation, and related workflows.
- Broad coverage across application engineering, UI/UX, cloud infrastructure, AI/ML, product management, and security testing.

## Installation

The repository contains the OpenCode configuration under its `.opencode/` subdirectory. Clone the repository to a temporary folder, then copy that subdirectory into the root of your project:

```bash
git clone https://github.com/Adhamxon/opencode-ultimate-skills.git
cp -R opencode-ultimate-skills/.opencode ./
```

If your project already has an `.opencode/` directory, merge the `skills/`, `agents/`, and `commands/` directories and review `opencode.json` manually. Do not blindly overwrite your existing configuration or permissions.

Restart OpenCode and use `/help` to inspect the commands it has loaded. See [Getting Started](docs/GETTING_STARTED.md) for detailed steps.

## Agents

| Agent | Responsibility | Default permission posture |
|---|---|---|
| `fullstack-dev` | Frontend, backend, database, and API implementation | Can edit; shell commands mostly ask |
| `code-reviewer` | Code quality, security, and performance review | Read-only; limited Git inspection |
| `devops-engineer` | CI/CD, containers, cloud infrastructure | Can edit; selected commands allowed |
| `tdd-developer` | Test-first development and refactoring | Can edit; shell commands mostly ask |
| `architect` | Architecture and domain modeling | Read-only; shell asks |
| `security-auditor` | Security review and threat analysis | Read-only; shell asks |
| `qa-engineer` | Test planning and quality assurance | Edit denied; shell asks |
| `bug-hunter` | Reproduction, diagnosis, and bug fixing | Can edit; shell asks |
| `designer` | UI/UX and frontend design | Can edit; shell asks |

Agent permissions are defined in `.opencode/opencode.json` and should be reviewed before use in a sensitive or production repository.

## Commands

| Command | Agent | Purpose |
|---|---|---|
| `/analyze` | `architect` | Deep codebase analysis |
| `/arch` | `architect` | Architecture advice |
| `/audit` | `security-auditor` | Full security audit |
| `/build` | Default | Build the project |
| `/debug` | `bug-hunter` | Diagnose and fix bugs |
| `/deploy` | `devops-engineer` | Build and deploy workflow |
| `/design` | `designer` | UI/UX design workflow |
| `/docs` | Default | Create or update documentation |
| `/fix` | `bug-hunter` | Fix a reported issue |
| `/generate` | `fullstack-dev` | Generate code or scaffolding |
| `/learn` | `architect` | Learn and map the codebase |
| `/optimize` | Default | Performance optimization |
| `/refactor` | `architect` | Refactor and simplify code |
| `/review` | `code-reviewer` | Review code changes |
| `/security` | `security-auditor` | Security audit workflow |
| `/tdd` | `tdd-developer` | Test-driven development cycle |
| `/test` | `qa-engineer` | Run and analyze tests |

Full command guidance: [Commands Reference](docs/COMMANDS_REFERENCE.md).

## Skills catalog

The repository contains 384 skill folders. The source tree currently groups them into these catalog sections:

| Catalog section | Listed skills |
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
| **Total unique skill folders** | **384** |

The additional skills not previously shown in the README catalog are `dummy-dataset`, `teach`, `terraform-skill`, and `test-automator`. The duplicate `system-design` entry has been removed from the Custom Enhanced section; it remains listed under Wondelai Book Skills. The section totals above describe the published catalog grouping, not independently verified upstream provenance for every file.

For the full, current list of skill names and descriptions, run `python scripts/generate_catalog.py`; this creates `docs/SKILLS_INVENTORY.generated.md` directly from the local `SKILL.md` frontmatter. See [Skills Reference](docs/SKILLS_REFERENCE.md) for catalog notes. Use the validator to compare the catalog to the actual directory tree.

## Configuration and security

The main configuration is `.opencode/opencode.json`. Before using it:

1. Confirm the configured model IDs are available through your OpenCode provider setup.
2. Review global and per-agent permissions, especially `edit: allow` and shell command allowlists.
3. Treat deployment commands as potentially destructive. Inspect the target environment and require an explicit human approval step before production changes.
4. Keep API keys and credentials out of this repository. Use the provider's supported secret-management mechanism.
5. Keep optional MCP servers disabled until their endpoint, trust boundary, and required permissions have been verified.
6. Treat third-party skill instructions as untrusted input. Review their source, license, shell/tool instructions, and prompt-injection exposure before enabling them in a sensitive workspace.

The included configuration is a starting point, not a security guarantee. See [Audit Report](docs/AUDIT_REPORT.md).

## Validation

Run from the repository root with Python 3.9 or newer:

```bash
python scripts/validate_catalog.py
```

The script checks skill folder count, `SKILL.md` presence, YAML-style frontmatter fields, folder/name consistency, and duplicate skill names. It does not execute skills, validate every YAML feature, scan dependencies, or prove that instructions are safe.

## Documentation

- [Getting Started](docs/GETTING_STARTED.md)
- [Skills Reference](docs/SKILLS_REFERENCE.md)
- [Agents Reference](docs/AGENTS_REFERENCE.md)
- [Commands Reference](docs/COMMANDS_REFERENCE.md)
- [Audit Report](docs/AUDIT_REPORT.md)
- [Changelog](CHANGELOG.md)
- [Attribution Notice](NOTICE.md)

## License and attribution

The repository's top-level license is MIT; see [LICENSE](LICENSE). The collection includes third-party materials that may carry separate license terms. Review each source's current license and any notices shipped with the corresponding skill before redistributing it. See [NOTICE.md](NOTICE.md).

Copyright (c) 2026 Adkhamkhon.
