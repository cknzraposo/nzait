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
[review template](.github/pull_request_template.md). `main` is protected: all
changes need a pull request with code-owner approval, and Copilot reviews PRs
automatically where the author has access to it.

The repository is public. Do not add credentials, raw private submissions, or
unapproved personal information to Git; anything merged remains in history.
