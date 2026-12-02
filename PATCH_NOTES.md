# Patch package notes

This ZIP contains replacement documentation files and one new validation script. It does not contain the complete 384-skill repository and does not modify `.opencode/opencode.json` or any individual skill prompt.

## Files to replace

- `README.md`
- `CHANGELOG.md`
- `NOTICE.md`
- `docs/GETTING_STARTED.md`
- `docs/COMMANDS_REFERENCE.md`
- `docs/SKILLS_REFERENCE.md`

## New files to add

- `docs/AUDIT_REPORT.md`
- `scripts/validate_catalog.py`
- `scripts/generate_catalog.py`

Copy the files into the matching paths in the root of your cloned repository, allowing the existing files to be replaced. Review the diff before committing. Then generate the live inventory and validate the structure:

```bash
python scripts/generate_catalog.py
python scripts/validate_catalog.py
```

The validator expects exactly 384 skill folders. If you intentionally add/remove skills, review the inventory and update `EXPECTED_COUNT` after the catalog and README have been updated.

This is a documentation and structural-validation patch, not a complete content-level security remediation. See `docs/AUDIT_REPORT.md` for the remaining work.
