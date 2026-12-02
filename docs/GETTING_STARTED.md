# Getting Started with OpenCode Skills

## Prerequisites

- OpenCode installed and working.
- A model provider configured in OpenCode.
- Git (recommended) or a way to copy the repository files.

## Installation

### Recommended: copy the bundled `.opencode` directory

Run these commands from the root of the project where you want to use the skills:

```bash
git clone https://github.com/Adhamxon/opencode-ultimate-skills.git
cp -R opencode-ultimate-skills/.opencode ./
```

This repository stores its OpenCode configuration inside its own `.opencode/` directory. Cloning the repository itself directly into `./.opencode` would create an unwanted nested path (`./.opencode/.opencode/`), so use the copy method above.

### If the project already has `.opencode/`

Do not overwrite the existing configuration blindly. Merge the following directories:

1. `.opencode/skills/`
2. `.opencode/agents/`
3. `.opencode/commands/`

Review `.opencode/opencode.json` and merge only the settings you intend to use. Preserve project-specific model, provider, permission, and MCP settings.

## Verify the installation

1. Open a terminal at the project root.
2. Start OpenCode with `opencode`.
3. Use `/help` to inspect commands recognized by your installed OpenCode version.
4. Ask OpenCode to use a specific agent, for example: `Use the code-reviewer agent to review the current changes.`
5. Give a small, non-destructive task to verify skill discovery before using the collection on production code.

## Agents

The repository includes nine agents: `fullstack-dev`, `code-reviewer`, `devops-engineer`, `tdd-developer`, `architect`, `security-auditor`, `qa-engineer`, `bug-hunter`, and `designer`. See [Agents Reference](AGENTS_REFERENCE.md).

## Commands

The configuration registers 17 commands: `/analyze`, `/arch`, `/audit`, `/build`, `/debug`, `/deploy`, `/design`, `/docs`, `/fix`, `/generate`, `/learn`, `/optimize`, `/refactor`, `/review`, `/security`, `/tdd`, and `/test`. See [Commands Reference](COMMANDS_REFERENCE.md).

## Customization

### Modify an agent

Edit the corresponding file in `.opencode/agents/`. If the same agent is also configured inline in `.opencode/opencode.json`, keep both definitions consistent and verify the configuration against the OpenCode version you use.

### Add a skill

Create `.opencode/skills/<skill-name>/SKILL.md` with a unique directory/name pair and frontmatter containing at least `name` and `description`:

```markdown
---
name: my-skill
description: Describe what the skill does and when it should be used.
---

# My Skill

Instructions for the agent.
```

Run `python scripts/validate_catalog.py` from the repository root after adding or changing skills.

### Enable an MCP server

MCP servers are disabled in the supplied configuration. Before enabling one, verify the server's official endpoint, publisher, authentication requirements, tool permissions, and data-sharing behavior. Enable only the server you need.

## Security checklist before use

- Review global and agent-level permissions. The default configuration allows editing for some agents.
- Do not run deployment workflows against production without inspecting the plan and receiving explicit approval.
- Do not store credentials in skill files, command arguments, or committed configuration.
- Review third-party skill instructions for unexpected shell commands, network access, secret collection, or instructions that attempt to override the user's intent.
- Test new skills in a disposable project before using them in a sensitive codebase.

## Troubleshooting

### Skills are not discovered

- Confirm that `.opencode/skills/<skill-name>/SKILL.md` exists relative to the project root.
- Confirm the `skills.paths` setting in `.opencode/opencode.json` points to `.opencode/skills`.
- Check frontmatter syntax and ensure each skill has a unique `name`.
- Restart OpenCode and inspect its diagnostics/logs for configuration errors.

### Commands or agents are missing

- Confirm the corresponding Markdown files exist in `.opencode/commands/` or `.opencode/agents/`.
- Confirm inline registrations and file-based definitions do not conflict.
- Check `/help` and the documentation for the OpenCode version actually installed.

### Configuration validation errors

Back up the current config before changing it. Consult the official OpenCode configuration documentation for the exact schema supported by your installed version; do not use environment-variable workarounds unless they are documented for that version.
