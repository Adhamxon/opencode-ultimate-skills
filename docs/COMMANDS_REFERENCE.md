# Commands Reference

This document lists the **17 commands** registered in `.opencode/opencode.json` and represented by files in `.opencode/commands/`.

## Command overview

| Command | Agent | Description |
|---|---|---|
| `/analyze` | `architect` | Deep codebase analysis |
| `/arch` | `architect` | Architecture advice and design options |
| `/audit` | `security-auditor` | Full security audit |
| `/build` | Default | Build the project |
| `/debug` | `bug-hunter` | Diagnose and fix bugs |
| `/deploy` | `devops-engineer` | Build and deploy workflow |
| `/design` | `designer` | UI/UX design workflow |
| `/docs` | Default | Create or update documentation |
| `/fix` | `bug-hunter` | Fix a reported issue |
| `/generate` | `fullstack-dev` | Generate code and scaffolding |
| `/learn` | `architect` | Understand and map the codebase |
| `/optimize` | Default | Optimize performance |
| `/refactor` | `architect` | Refactor and simplify code |
| `/review` | `code-reviewer` | Review code changes |
| `/security` | `security-auditor` | Security audit workflow |
| `/tdd` | `tdd-developer` | Test-driven development cycle |
| `/test` | `qa-engineer` | Run tests and analyze results |

## Usage examples

```text
/analyze authentication flow
/arch database schema for an inventory system
/audit
/build
/debug login fails after session timeout
/deploy to staging
/design responsive dashboard
/docs update API documentation
/fix issue #42
/generate CRUD endpoints for products
/learn map the current application architecture
/optimize slow product search query
/refactor duplicated validation logic
/review src/
/security review authentication and authorization
/tdd calculate invoice totals
/test --coverage
```

## Operational cautions

- `/deploy` can affect live infrastructure. Review the generated plan, target, credentials, and rollback path; require explicit human approval before production deployment.
- `/security` and `/audit` are prompts for analysis, not substitutes for dedicated scanners, penetration tests, or independent review.
- Commands without an explicit agent use the configured default agent and its permissions.
- `$ARGUMENTS` is passed as task context. Do not place secrets or access tokens in command arguments.

## Adding a command

Create `.opencode/commands/<command-name>.md` with a frontmatter description and a prompt body. If the command should use a specific agent, set the `agent` field to an agent that is registered in the OpenCode configuration. Then update this reference and run the repository's catalog/configuration checks.
