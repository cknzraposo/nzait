# Contributing

Read the [implementation plan](prd/nzait-plan.md) and
[product requirements](prd/nzait-prd.md) before proposing changes.

## Ways to contribute

Documentation corrections, source-governance proposals, synthetic test fixtures,
and implementation work aligned with the plan are welcome. For substantial
changes, open an issue first with the problem, proposed scope, and verification
approach. Do not include private source material in issues or pull requests.

This repository is public. Anyone can propose changes. Contributors without
write access should fork the repository and open a pull request from the fork.
Every change to `main` goes through a reviewed pull request. Anything you add
to a PR, issue, or commit is public and remains in history.

## Workflow

1. Create a branch, or a fork if you lack write access, from the latest `main`.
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

Do not give agents access to private source data, credentials, or unapproved
personal information, and do not send such material to any external service.
Review agent-generated changes yourself and disclose the harness used, what it
changed, and which checks actually ran in the PR. Agents must not approve or
merge their own work or grant publication consent.

## Pull request review

### GitHub Copilot

A ruleset on `main` requests Copilot review automatically, including on new
pushes, when the PR author has access to Copilot code review. Automatic review
depends on the author's Copilot plan and AI credits. If it does not run, select
**Copilot** from the PR's **Reviewers** menu or ask a maintainer to request it.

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

The following settings are configured on GitHub:

- **`Protect main` ruleset:** blocks deletion and force-pushes, and requires a
  PR with one approving code-owner review, dismissal of stale approvals, and
  resolved review threads. It also requests Copilot review automatically,
  including on new pushes but not on draft PRs.
- **Admin bypass (PR only):** repository admins can bypass the ruleset only when
  merging a PR, never by pushing directly. This exists because GitHub does not
  let authors approve their own PRs, and the sole code owner must still be able
  to merge. Use it only after reviewing the change and any agent findings.
- **Secret scanning and push protection** are enabled.
- **Workflows from fork PRs** require maintainer approval for all external
  contributors. Never expose secrets to untrusted PR code or use a privileged
  workflow to execute it.

Ongoing maintenance:

- Keep [CODEOWNERS](.github/CODEOWNERS) aligned with confirmed maintainers.
  When there is more than one maintainer, remove the admin bypass so that
  another person approves each change.
- Add required status checks to the ruleset only after real checks exist.
- Keep Copilot approvals from counting towards merge requirements. See
  GitHub's [Copilot code review configuration guide](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review).
- Other hosted review agents require separate maintainer approval, installation,
  and least-privilege access.

## Content and privacy

Google sources remain the authoritative source for directory content unless
the project explicitly decides otherwise. Do not commit credentials, raw
private submissions, reviewer notes, or unapproved personal information.
Because the repository is public, only approved public fields may enter it, and
anything merged stays visible in Git history even after removal.
Confirm source access, publication consent, approved fields, and owners before
ingesting or publishing content. Changes to generated content should be
reviewed rather than pushed directly to `main`.
