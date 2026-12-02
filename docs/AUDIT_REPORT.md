# Repository Audit Report

**Repository:** `Adhamxon/opencode-ultimate-skills`  
**Branch inspected:** `main`  
**Tree revision inspected:** `63b45ff4e85650f083993fc8c4d11d835d49695f`  
**Audit date:** 2026-12-02

## Scope

This report distinguishes checks performed against the GitHub tree and selected documentation/configuration files from checks that still require a full content/security review.

### Structural checks performed

- Recursive Git tree contained 1,765 entries and was not marked truncated by the GitHub API.
- 384 directories existed directly under `.opencode/skills/`.
- All 384 skill directories had a corresponding `SKILL.md` file.
- 9 agent Markdown files existed under `.opencode/agents/`.
- 17 command Markdown files existed under `.opencode/commands/`.
- `.opencode/opencode.json` contained 9 agent registrations and 17 command registrations when inspected.

### Documentation inconsistencies found

1. README described 9 custom commands, while 17 command files and registrations existed.
2. `docs/COMMANDS_REFERENCE.md` documented only 9 commands.
3. README omitted `dummy-dataset`, `teach`, `terraform-skill`, and `test-automator` from its skill catalog.
4. README listed `system-design` twice, although the tree contained one folder with that name.
5. README category totals did not reconcile with the unique directory count.
6. `docs/GETTING_STARTED.md` used a placeholder repository URL and described a clone path that did not match this repository's nested `.opencode/` layout.
7. `CHANGELOG.md` only contained the initial release entry, while current README content described a much larger collection. Unrecorded intermediate release history was not invented.
8. `NOTICE.md` presented a mandatory per-file comment as though it were a universal license requirement and gave third-party license labels without per-file verification. The revised notice separates project convention from actual license obligations.

## Changes included in this patch

- Rewrote `README.md` with reconciled counts, the complete 17-command table, corrected installation steps, and security caveats.
- Rewrote `docs/COMMANDS_REFERENCE.md` to cover all 17 registered commands.
- Rewrote `docs/GETTING_STARTED.md` to use the real repository URL and correct copy/merge procedure.
- Updated `docs/SKILLS_REFERENCE.md` with corrected unique counts, four previously omitted skill names, and the duplicate-entry correction.
- Added an `Unreleased` changelog entry without fabricating intermediate release history.
- Rewrote `NOTICE.md` to clarify mixed-source license obligations and unverified upstream license labels.
- Added `scripts/validate_catalog.py` to check the skill inventory and frontmatter consistency.
- Added `scripts/generate_catalog.py` to generate the full skill name/description inventory from local frontmatter.

## Findings requiring follow-up

### High priority: permissions and deployment

The inspected configuration gives some agents `edit: allow`, and the DevOps agent allows selected infrastructure commands such as Docker/Kubernetes commands. The global permission policy also allows edits. This is not automatically a vulnerability, but it increases the impact of prompt injection or mistaken instructions. Review permissions for each project and require human confirmation before production deployment or destructive infrastructure operations.

### High priority: third-party skill content

The structural audit did not read and evaluate every instruction in all 384 `SKILL.md` files and their references/scripts. Skills can contain unsafe shell commands, network access, data exfiltration, prompt-injection instructions, or stale advice. A complete security review must inspect each skill and every executable script/reference it invokes. The patch does not label the skills as safe.

### Medium priority: provider and MCP configuration

The model IDs and MCP endpoint in `.opencode/opencode.json` were inspected as text but not tested against a live OpenCode installation. Confirm that the model IDs are available to your configured provider and verify the official MCP endpoint before enabling any MCP server. MCP servers are disabled in the inspected configuration.

### License verification

The root MIT license is present. This patch did not independently verify the current upstream license for every third-party skill. Before redistributing the full collection, map each skill to its upstream repository and preserve the applicable license/copyright notices. See `NOTICE.md`.

## Validation status

The included validator is designed to run from the repository root after extracting this patch into the repository. It checks structural metadata only; it is not a code execution sandbox, vulnerability scanner, license scanner, or prompt-injection detector.
