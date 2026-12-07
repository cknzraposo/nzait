# NZ AI Trainers Directory

This repository holds the requirements and implementation plan for a
version-controlled content pipeline for the NZ AI Trainers Directory.

The intended workflow is one-way: approved Google sources are transformed
into Markdown and structured data, reviewed in pull requests, and then made
available for downstream publication. Google sources remain authoritative.
Live-source refresh and publishing integration are planned, not yet implemented.
A local fixture-only dry run is available.

## Project documents

- [Product requirements](prd/nzait-prd.md)
- [Implementation plan](prd/nzait-plan.md)
- [Source audit instructions](prd/nzait-prd-instructions.md)
- [Contributing](CONTRIBUTING.md)
- [MIT license](LICENSE)

## Contributing and agent review

Human and AI-assisted contributions follow the [contributor guide](CONTRIBUTING.md).
[AGENTS.md](AGENTS.md) provides shared instructions for coding agents and PR
reviews, with entry points for [Copilot](.github/copilot-instructions.md) and
[Claude Code](CLAUDE.md). Additional guidance in
[nzait-instructions.md](.github/nzait-instructions.md) is a reference, not an
automatically loaded instruction file. Pull requests use a
[review template](.github/pull_request_template.md). `main` requires a pull
request and code-owner approval, subject to the documented PR-only admin bypass.
Copilot reviews PRs automatically where the author has access to it.

The repository is public. Do not add credentials, raw private submissions, or
unapproved personal information to Git; anything merged remains in history.

## Fixture-only dry run

With Python 3.10 or later, activate a virtual environment, then run:

```text
python -m pip install -r requirements.txt
python -m scripts.fixture_dry_run
python -m unittest discover -s tests
```

The dry run reads only bundled synthetic fixtures and prints proposed Markdown,
JSON and a manifest as a JSON report. It does not write output files, read
Google sources, create pull requests or publish content. Its schema and status
values are examples, not approved rules for real listings.
