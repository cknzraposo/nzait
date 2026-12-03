# NZ AI Trainers Directory

This repository holds the requirements and implementation plan for a
version-controlled content pipeline for the NZ AI Trainers Directory.

The intended workflow is one-way: approved Google sources are transformed
into Markdown and structured data, reviewed in pull requests, and then made
available for downstream publication. Google sources remain authoritative.
The pipeline and publishing integration are planned, not yet implemented.

## Project documents

- [Product requirements](prd/nzait-prd.md)
- [Implementation plan](prd/nzait-plan.md)
- [Source audit instructions](prd/nzait-instructions.md)
- [Contributing](CONTRIBUTING.md)
- [MIT license](LICENSE)

## Contributing and agent review

Human and AI-assisted contributions follow the [contributor guide](CONTRIBUTING.md).
[AGENTS.md](AGENTS.md) provides shared instructions for coding agents and PR
reviews, with entry points for [Copilot](.github/copilot-instructions.md) and
[Claude Code](CLAUDE.md). Pull requests use a
[review template](.github/pull_request_template.md) and require human review.
See the guide for requesting Copilot or other agent reviews and for GitHub-side
setup; instruction files alone do not enable automatic review or branch protection.

The repository is intended to start private. Do not add credentials, raw
private submissions, or unapproved personal information to Git.
