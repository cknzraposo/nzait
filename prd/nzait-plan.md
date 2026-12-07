# `nzait` implementation plan

**Status:** Repository name and [authoritative directory Google Sheet](https://docs.google.com/spreadsheets/d/1QZfo0ujm5S8PItojCdVCEKV6-pgqtcj5MrKdVffsmtI/edit?usp=sharing) confirmed. The repository is hosted publicly at `cknzraposo/nzait`, with contributions accepted through reviewed pull requests. Project owners are the repository owner and Caelan. The Sheet tab/range, read-only automation access and publication rules still need confirmation.

**Supporting documents:** [Product requirements](./nzait-prd.md) and [source audit instructions](./nzait-prd-instructions.md).

## Goal and scope

Make `nzait` the version-controlled home for approved Markdown, structured directory data and the automation that generates them. Google Sheets remains the operational source for directory records, and Google Drive and Docs remain the authoring space for documents. Refresh is one-way: contributors edit Google sources, reviewers approve generated changes in GitHub, and the website can later consume the merged outputs. Do not mirror the working Drive, write back to Google, or publish directly from a refresh run.

## Delivery phases

| Phase | Work | Exit criteria |
|---|---|---|
| 1. Confirm sources and owners | Host the repository publicly at `cknzraposo/nzait` (done). Confirm the authoritative Sheet's tab/range, read-only automation access and intake Form. Audit the working Drive and Directory Launch spreadsheet for links, duplicate copies, and authority. Treat the Launch spreadsheet as a tracker unless the audit establishes otherwise. Confirm the listing model, stable upstream IDs, publication statuses, consent and allowed fields. | The directory source, scope, access, owners and field rules are documented. Unknown or unapproved sources stay disabled. |
| 2. Build the fixture-based foundation | `main` protection and `CODEOWNERS` are in place. A fixture-only dry run, example schemas and tests are available; add required checks once CI exists and extend the source registry after decisions are approved. This work can continue while source discovery is underway. | A fixture run produces and validates deterministic output without Google credentials. |
| 3. Pilot the Sheets refresh | Configure read-only access to the approved spreadsheet. Map eligible rows to canonical records using stable IDs; generate one Markdown file per listing, consolidated JSON and a provenance manifest. Add manual and source-specific dry runs and automated PRs. Enable daily refresh only after the pilot passes. | A changed approved field produces the expected Markdown and JSON diff in a reviewed PR. An unchanged run produces no diff, and a failed fetch leaves approved content untouched. |
| 4. Add Docs and Drive | Onboard one approved Doc by file ID. Convert its headings, lists, links and tables to Markdown; report unsupported elements. Keep mixed-folder discovery manual and separate from ingestion. Add more file types or assets only once their handling and publication rules are agreed. | The first Doc can be refreshed reproducibly with provenance; unregistered files and drafts stay out. |
| 5. Prepare website handoff | Agree the JSON and asset contract with the AI Forum website team, test it in staging, and document refresh, recovery and withdrawal procedures. | The website can consume merged, approved outputs without Google credentials. Public deployment remains a separate decision. |

## Refresh workflow and safeguards

1. A manual or scheduled GitHub Actions run reads only enabled sources in `config/sources.yml` and fetches their approved files or ranges. Prefer GitHub Actions OIDC with Google Workload Identity Federation and a dedicated read-only service account. If Workspace sharing rules prevent this, agree an approved credential fallback with rotation and revocation. A tab or range limits what the code requests, not what the identity can access; use a separate approved export spreadsheet when the operational workbook mixes public and private data.
2. Select publication-eligible records and allowlisted fields before rendering. Keep raw exports, private submissions, reviewer notes and unapproved contact information out of Git, logs and workflow artifacts. Build Markdown and JSON from the same canonical model, and keep private source identifiers out of public outputs.
3. Validate source access, headers, IDs, schemas, privacy and taxonomy where approved. Compare deterministic outputs with `main`, recording run timestamps in workflow reports rather than changing files on every run. Report results and last successful refresh without exposing private data.
4. Open or update one PR for the source scope only if validated outputs have changed. Verify bot-created PRs trigger required checks. Require human review before merge and never push refresh output directly to `main`.
5. On fetch failures, schema drift, duplicate IDs, privacy failures or suspicious mass removals, block the refresh and preserve the last approved content. A missing row or inaccessible file is not a withdrawal. Route explicit withdrawals through a reviewed removal and agree with content owners how to handle data already in Git history.

## Immediate actions

- **Project owners (repository owner and Caelan):** Confirm the operational split between technical and directory ownership, then confirm the authoritative Sheet's tab/range, read-only access, intake Form, listing model, stable IDs, public field allowlist, and who can approve publication and withdrawals.
- **Directory/content owner:** Explain how the Form and prototype use the Sheet, nominate one approved Doc for a later pilot, and confirm the authoritative taxonomy with its owner before enforcement.
- **Technical owner:** Continue the synthetic fixture foundation. Do not enable live sources until the project owners approve source access and publication rules.
- **First demonstration:** Run the fixture dry run, change one approved field in the pilot Sheet and inspect its generated PR, rerun unchanged, then simulate a source failure and confirm the last approved output remains intact.
