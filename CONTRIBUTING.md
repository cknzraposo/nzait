# Contributing

Read the [implementation plan](prd/nzait-plan.md) and
[product requirements](prd/nzait-prd.md) before proposing changes.

## Ways to contribute

Documentation corrections, source-governance proposals, synthetic test fixtures,
and implementation work aligned with the plan are welcome. For substantial
changes, open an issue first with the problem, proposed scope, and verification
approach. Do not include private source material in issues or pull requests.

This repository is private. Ask a maintainer for access; do not make a public
copy to work around access restrictions. Contributors without write access can
use a private fork only where repository policy permits it.

## Workflow

1. Create a branch from the latest `main`.
2. Make a focused change and update directly related documentation. Edit
   authoritative Google sources for directory-content corrections rather than
   hand-editing generated outputs.
3. Run relevant checks and record the commands and results. For documentation,
   check relative links, consistency with the requirements and plan, and
   `git diff --check`.
4. Open a pull request against `main` using the supplied template. Describe the
   change, verification, and any decisions or follow-up work needed.
5. Request human review from the appropriate project owners, plus an agent
   review where available. Address findings and request another review after
   material changes. A maintainer makes the final merge decision.

There is currently no application, package manifest, test runner, automated
check, or refresh pipeline. Do not claim build or test results that cannot be
run. Add or document relevant checks as the implementation develops.

## Contributing with coding agents

[AGENTS.md](AGENTS.md) is the shared contribution and PR-review contract for
agentic harnesses that support it, including Codex. Copilot also receives
[repository instructions](.github/copilot-instructions.md), and Claude Code
loads [CLAUDE.md](CLAUDE.md). For any other harness, explicitly load
`AGENTS.md` and this guide before starting; do not assume automatic discovery.

Use only tools and model providers approved for this private repository. Do not
send private code, directory data, or credentials to an unapproved service.
Review agent-generated changes yourself and disclose the harness used, what it
changed, and which checks actually ran in the PR. Agents must not approve or
merge their own work or grant publication consent.

## Pull request review

### GitHub Copilot

On the PR, select **Copilot** from the **Reviewers** menu when available.
Copilot review availability depends on your GitHub plan and organisation
policies. Repository instructions guide a review; they do not request one.
After substantive updates, explicitly re-request review unless automatic
review of new pushes is enabled.

### Other agentic harnesses

Run an approved harness in a local checkout with the PR branch checked out and
an up-to-date base ref. Use this prompt, substituting the actual base ref:

> Read AGENTS.md and CONTRIBUTING.md. Review the current PR against
> origin/main using the merge-base diff, including relevant surrounding context.
> Do not edit files, approve, merge, or run untrusted PR code. Report actionable
> regressions with severity, file and line, impact, and evidence. Separate
> confirmed findings from questions, list verification performed and limitations,
> and say explicitly if no actionable findings were found.

A maintainer can attach the resulting review to the PR, identifying the harness
and reviewed commit SHA. Recheck findings against the current head before acting
on them. Agent feedback is advisory, not a substitute for human approval.

### Maintainer setup on GitHub

- Keep [CODEOWNERS](.github/CODEOWNERS) aligned with confirmed maintainers.
  Listing an owner does not grant access or enforce review.
- When the repository plan supports rulesets, protect `main` with PR-only
  changes, at least one human approval, required code-owner review, and dismissal
  of stale approvals. Add required checks only after real checks exist.
- To enable automatic Copilot reviews, follow GitHub's
  [configuration guide](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review).
  Configure reviews for PRs targeting `main` and review of new pushes as
  appropriate. Ensure repository custom instructions are enabled for reviews.
- GitHub currently reports that rulesets for this private repository require
  a plan upgrade. Until that is available, follow the human-review process
  manually. Do not change visibility to bypass the restriction.
- Other hosted review agents require separate maintainer approval, installation,
  and least-privilege access. Never expose secrets to untrusted PR code or use
  a privileged workflow to execute it.

These files do not enable GitHub settings, install review apps, or enforce
branch protection. Verify any later setup with a test PR: confirm an owner is
requested, the intended agent posts a review, and protection blocks an
unapproved merge where supported.

## Content and privacy

Google sources remain the authoritative source for directory content unless
the project explicitly decides otherwise. Do not commit credentials, raw
private submissions, reviewer notes, or unapproved personal information.
Confirm source access, publication consent, approved fields, and owners before
ingesting or publishing content. Changes to generated content should be
reviewed rather than pushed directly to `main`.
