# Changelog

This changelog records only releases and repository changes supported by the available repository history/documentation. The earlier `1.0.0` entry is retained as published; intermediate release details have not been reconstructed because the available source did not provide verifiable release records for them.

## [Unreleased] — 2026-12-02

### Fixed
- Corrected the documented inventory from 9 to 17 custom commands.
- Corrected the README and skills reference catalog to represent 384 unique skill directories.
- Added the four skill folders previously omitted from the README catalog: `dummy-dataset`, `teach`, `terraform-skill`, and `test-automator`.
- Removed the duplicate `system-design` catalog entry.
- Corrected the installation instructions to copy the repository's nested `.opencode/` directory rather than cloning the repository into `.opencode/` and creating a nested configuration path.
- Updated command, skills, and getting-started documentation.
- Clarified third-party attribution and license-verification requirements.
- Added a catalog validation script and an audit report.

### Security and documentation notes
- Added explicit warnings about production deployment, permission review, secrets, MCP trust boundaries, and third-party skill instructions.
- No skill prompt or runtime permission configuration was changed in this documentation patch. The full 384-skill content has not been individually security-certified.

## [1.0.0] — 2026-07-30

### Added
- Initial release with 112 curated skills from 7 collections.
- 9 specialized agents (Full Stack, Code Review, DevOps, TDD, Architect, Security, QA, Bug Hunter, Designer).
- 9 custom commands (deploy, test, review, build, fix, arch, design, security, tdd).
- Multi-language code review skill with 30+ reference guides.
- Google Cloud skills covering 17 GCP products.
- Community Copilot skills for MCP server generation, database optimization, and more.
- Figma design workflow skills (7 skills).
- Animation design skills (8 skills).
- Comprehensive documentation and setup scripts.
