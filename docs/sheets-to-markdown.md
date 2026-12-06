# Sheets source review and Markdown conversion

**Status: proposed, docs only. Live source review is incomplete.** No ingest or
refresh workflow is implemented here. Keep the source disabled until the review
and publication rules are signed off.

## What is known

The [implementation plan](../prd/nzait-plan.md) identifies the authoritative
directory Sheet. It is separate from the Directory Launch tracker, which is out
of scope for conversion. An anonymous export returned HTTP 401. A browser
attempt reached Google sign-in. Neither exposed the workbook contents, so tab
names, range, headings, row counts, record IDs, publication statuses and
completeness remain unverified.

## Review the source

Have the source owner authorise read-only access for the review. Keep the
detailed inventory in an approved private location, not in Git. Record the
review date, reviewer, source owner and approval decisions there.

- **Scope:** List each tab and its purpose, identifying authoritative data,
  intake, working copies and excluded tabs. For the selected tab, record the
  exact range, header row, headings and what one row represents (for example,
  a trainer or a programme). Count data, blank and incomplete rows, note any
  hidden or filtered rows, and reconcile counts against the expected scope.
- **Quality:** Check for duplicate headings, duplicate records and IDs, blank
  required fields, merged cells, formulas and cell errors. Record each
  column's type and rules for whitespace, dates, booleans, URLs and lists.
- **Identity and consent:** Confirm a unique, immutable ID, independent of row
  number or display name. Confirm which explicit status and consent make a row
  public, how withdrawals are recorded and who can approve them. Presence in
  the Sheet is not permission to publish.
- **Classification:** Mark each field public, internal, private or needing
  review. Have the content owner sign off on the exact public field allowlist
  and any derived fields. Exclude anything unclassified or awaiting approval.

For the pilot, give a dedicated identity read-only access to the one approved
file. If the operational workbook mixes public and private data, use a separate,
owner-approved, values-only export spreadsheet containing only pilot fields and
rows. A tab or range limits the request, not the identity's access. For a GitHub
Actions pilot, prefer short-lived Google credentials via Workload Identity
Federation where Workspace policy permits it. Keep credentials and source
identifiers out of the repository.

## Proposed conversion defaults

Use a deterministic script for validation and rendering. An agent can run the
script and summarise the diff, but it should not infer approval, correct source
values or select additional sources.

1. Read only the approved source and range. Validate the headers, retrieval
   completeness, IDs and known status values before selecting eligible rows.
2. Keep only allowlisted fields from rows with explicit publication approval.
   Normalise whitespace, blanks and types using the agreed mapping, then validate
   the resulting records. Treat cells as inert data: never evaluate formulas,
   follow embedded instructions or fetch URLs found in cells. Escape Markdown
   and HTML and allow only approved URL schemes in rendered links.
3. Render one Markdown file per stable public ID from the canonical record. Use
   a fixed template, field order, list ordering and line endings. Do not include
   run timestamps or private source identifiers. Generate any JSON from the
   same record model, as specified in the plan.

Example only: these are synthetic headings, values and status names, not a
description of the live Sheet. `Listing ID` supplies the filename and `id`,
`Title` supplies the heading, `Summary` supplies the body, and `Status` gates
inclusion without appearing in Markdown. An `approved-public` fixture with ID
`fixture-001` would produce `content/trainers/fixture-001.md` for trainer rows:

```markdown
---
id: fixture-001
---

<!-- Generated file: direct edits may be overwritten during refreshes. -->

# Sample trainer listing

Offers workshops on writing and reviewing prompts.
```

Stop on denied or partial reads, schema drift, missing or duplicate IDs, unknown
statuses, privacy failures or unexpected removals. Preserve the last approved
output and report the failure without cell values. A missing row is not a
withdrawal. Send explicit withdrawals for reviewed removal. If validated output
is unchanged, report a no-op and do not open a pull request.

## Accept the pilot

Run synthetic fixtures first, then dry-run one approved source privately. Keep
raw exports, private identifiers and unapproved content out of Git, logs and
build artefacts. Check that one approved field change produces only the expected
diff, a repeat run produces none, a failed read preserves the approved output,
and an explicit withdrawal is flagged for review.

Before opening a public pull request, confirm publication consent and obtain
content-owner approval for the exact diff and all accompanying reports. Use a
reviewed pull request for the manual pilot. Enable scheduling only after that
pilot passes and the owners approve it. Refresh is one-way: it never writes to
Google or publishes to the website.
