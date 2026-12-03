# Product Requirements Document: NZ AI Trainers Content Repository and Automation

**Repository name:** `nzait`  
**Document status:** Draft for implementation  
**Primary purpose:** Create a durable, version-controlled content repository and automated ingestion pipeline for the NZ AI Trainers Directory  
**Primary upstream sources:** Google Drive, Google Docs and Google Sheets  
**Primary repository output:** Canonical Markdown and structured data suitable for review, publishing and reuse

---

## 1. Executive summary

The NZ AI Trainers Directory currently uses source content held across Google Drive, Google Docs and Google Sheets. A working directory prototype reads directory information from a Google Sheet and refreshes periodically.

The project requires a GitHub repository and an automated process that can:

1. Connect to approved Google Drive, Google Docs and Google Sheets sources.
2. Retrieve or refresh source content on demand and on a schedule.
3. Convert supported source content into consistent, canonical Markdown.
4. Convert structured directory records into Markdown and machine-readable data.
5. Store generated outputs in GitHub with full version history.
6. Validate content, structure, privacy rules and required metadata.
7. Detect additions, changes and removals.
8. present proposed changes through a pull request before they affect approved repository content.
9. Support downstream publication to the AI Forum website or another presentation layer.
10. Avoid creating competing editable sources of truth.

The intended model is one-way by default:

`Google source -> retrieve -> normalise -> validate -> generate -> pull request -> review -> merge -> publish`

Google sources remain the upstream authoring or operational sources unless a specific content class is explicitly designated as GitHub-native.

---

## 2. Product vision

Create a maintainable content supply chain for the NZ AI Trainers Directory in which approved upstream information can be reliably transformed into versioned Markdown and structured data, reviewed through GitHub, and consumed by a public website or other authorised channels.

The solution must make it clear:

- where each item originates;
- which source is authoritative;
- when it was last retrieved;
- how it was transformed;
- whether it passed validation;
- what changed since the previous refresh;
- who approved the resulting repository change;
- which repository artefacts are source-authored and which are generated.

---

## 3. Problem statement

Directory-related material is distributed across collaborative Google sources and a prototype presentation layer. This creates several risks:

- unclear source ownership;
- inconsistent versions;
- manual copying between systems;
- content drift;
- limited change history outside individual Google artefacts;
- difficulty reusing content for other publication channels;
- accidental publication of drafts or personal information;
- uncertainty about which artefacts should be stored in GitHub;
- no standard transformation from source material to Markdown;
- no controlled refresh and approval process.

A GitHub repository alone does not solve these problems. The repository must be paired with a source registry, repeatable transformations, validation rules, provenance metadata and a controlled pull request workflow.

---

## 4. Goals

### 4.1 Primary goals

- Establish `nzait` as the durable, version-controlled content integration and publishing repository.
- Pull approved content from Google Drive, Google Docs and Google Sheets.
- Convert source content into canonical Markdown and structured data.
- Refresh generated content without manually recreating files.
- preserve traceability from every generated artefact to its upstream source.
- use pull requests to expose changes before merge.
- support human approval for editorial, quality, privacy and publication decisions.
- make generated outputs suitable for downstream website publishing.
- provide clear operational documentation for maintainers.

### 4.2 Secondary goals

- validate taxonomy and required directory fields;
- identify duplicate or incomplete directory records;
- detect source deletions and changed permissions;
- support link checking;
- create summary reports for each refresh;
- enable future integration with WordPress or another AI Forum publishing platform;
- support future migration between content sources without redesigning the full repository.

---

## 5. Non-goals

The initial implementation will not:

- replace Google Drive as the collaborative working environment;
- replace Google Sheets as the operational directory store unless separately approved;
- provide unrestricted two-way synchronisation between GitHub and Google sources;
- automatically approve a trainer, provider or programme;
- make quality or eligibility decisions without human accountability;
- automatically publish every upstream change to a public website;
- expose private source files, credentials or non-public personal information;
- treat the current prototype as the authoritative content source;
- build a full content management system;
- redesign the public directory user experience unless separately scoped;
- migrate all historical working files into GitHub.

---

## 6. Users and stakeholders

### 6.1 Primary users

| User | Need |
|---|---|
| Repository maintainer | Configure sources, run refreshes, resolve failures and maintain workflows |
| Content owner | Update authoritative Google content and understand how it reaches GitHub |
| Directory editor | Review generated changes for correctness, completeness and publication readiness |
| Quality reviewer | Review eligibility, evidence, taxonomy and quality information |
| Website publisher | Consume approved repository outputs without manually reconstructing content |
| Contributor | Understand where to propose source changes and where not to edit generated files |

### 6.2 Working ownership context

Initial working responsibilities are expected to include:

| Area | Working owner |
|---|---|
| Directory entries and spreadsheet | Directory owner |
| Tags and taxonomy | Taxonomy and QA owner |
| GitHub hosting and automation | Technical owner |
| Quality assurance and testing | Taxonomy and QA owner |
| Pilot user review | Pilot user reviewer |
| Website access and WordPress page | Website owner |
| AI Forum main-site coordination and embed | AI Forum main-site coordinator |

These assignments must be confirmed during implementation and represented through repository ownership rules where appropriate.

---

## 7. Known source systems

### 7.1 Working Google Drive folder

[AI Trainers Directory working Google Drive folder](https://drive.google.com/drive/folders/1Q6GcEtQrpt2vz-M_Rxn2c5rs4fcGZnM0?usp=drive_link)

Expected purpose:

- working documents;
- research;
- draft content;
- taxonomy or filter artefacts;
- quality rubric material;
- project assets;
- source links;
- other directory-related documents.

The implementation must not assume every accessible file is approved for ingestion.

### 7.2 Directory Launch spreadsheet

[Directory Launch spreadsheet](https://docs.google.com/spreadsheets/d/1C0DWdC7pzlNCWhfVXTDgpUSed3QvDEFRLtJbQmtz8KQ/edit?gid=0#gid=0)

Expected purpose:

- launch coordination;
- source and asset links;
- actions;
- milestones;
- dependencies;
- prototype reference;
- possible pointers to authoritative sources.

The implementation must determine whether this is only a tracker or whether any tabs contain authoritative content.

### 7.3 Directory prototype

NZ AI Trainers prototype site, including its `#directory` section, hosted by the directory owner. Request the current URL from the directory owner; it is not recorded here.

Expected purpose:

- current presentation-layer prototype;
- reference for displayed fields, filtering, taxonomy and user experience;
- evidence of the current Sheet-to-directory process.

The prototype is not automatically an authoritative source.

### 7.4 Authoritative directory spreadsheet

[Authoritative directory Google Sheet](https://docs.google.com/spreadsheets/d/1QZfo0ujm5S8PItojCdVCEKV6-pgqtcj5MrKdVffsmtI/edit?usp=sharing)

This is the operational source for directory records, separate from the Directory Launch tracker. The exact tab/range, schema, approved publication fields and read-only automation access still need confirmation.

### 7.5 Sources still to be discovered or confirmed

The following must be added to the source registry before production use:

- associated Google Form;
- quality rubric source;
- taxonomy source;
- prototype source code, if available;
- approved website copy source;
- asset/image source;
- publication endpoint or integration specification.

Missing URLs must be recorded as `MISSING SOURCE - OWNER INPUT REQUIRED`. They must not be inferred or fabricated.

---

## 8. Product principles

1. **One authoritative upstream source per content class.** Generated Markdown must not become a competing manually edited copy.
2. **Generated files are reproducible.** Given the same source revision and transformation version, the pipeline should produce materially equivalent output.
3. **Pull requests provide control.** Scheduled refreshes should propose changes rather than write directly to the protected default branch.
4. **Provenance is mandatory.** Every generated item must retain its upstream source identifier and retrieval metadata.
5. **Privacy precedes convenience.** Personal or private data must not enter a public repository merely because it is present in a Sheet or Drive file.
6. **Human accountability remains.** Automation can validate and recommend, but cannot independently approve quality, eligibility or publication.
7. **Failures are visible.** Partial retrievals, permission failures, validation errors and deletions must be reported clearly.
8. **Configuration over hard-coding.** Source registrations, mappings, output locations and refresh policies should be declarative.
9. **Idempotent refreshes.** Running a refresh with no source changes should not create content changes or unnecessary pull requests.
10. **Portability.** Transformations and canonical outputs should not be inseparably tied to one website implementation.

---

## 9. Desired end-to-end workflow

### 9.1 Standard refresh flow

1. A scheduled workflow, authorised user or repository dispatch starts a refresh.
2. The workflow loads the approved source registry.
3. The workflow authenticates to Google APIs using repository secrets or an approved workload identity pattern.
4. The workflow retrieves only configured sources.
5. Source files are copied to a temporary working location, not committed as raw private data by default.
6. Each source is assigned a checksum, source revision and retrieval timestamp.
7. Source-specific adapters extract text, tabular data, document structure and metadata.
8. Transformation rules convert content to canonical models.
9. Validation checks run against schemas, taxonomy, privacy rules and required metadata.
10. Canonical Markdown and structured data are generated deterministically.
11. The workflow compares generated output with the current repository state.
12. If there are no changes, the workflow records a successful no-change result and exits.
13. If valid changes exist, the workflow creates or updates a refresh branch.
14. The workflow generates a pull request containing the changed files and a refresh report.
15. Required owners review the pull request.
16. Approved changes are merged into the protected default branch.
17. A downstream build or publication process consumes merged content.
18. Logs and reports retain sufficient information to reproduce and diagnose the run.

### 9.2 Manual/on-demand refresh

Authorised maintainers must be able to run:

- all configured sources;
- a single source;
- a source group;
- one directory record where supported;
- a dry run that produces reports without creating a pull request.

### 9.3 Failure flow

If a source cannot be fetched or transformed:

- do not silently reuse stale data as though it were current;
- do not delete previously generated content automatically;
- record the source as failed;
- include the last successful refresh time;
- preserve current approved repository content;
- create a visible workflow failure or issue according to severity;
- avoid creating a misleading partial refresh pull request unless partial mode is explicitly enabled.

---

## 10. Functional requirements

### FR-01: Source registry

The repository must contain a machine-readable registry of approved upstream sources.

Recommended location:

`config/sources.yml`

Each source definition must support:

- unique source ID;
- human-readable name;
- source type;
- exact URL or Google resource ID;
- access classification;
- authoritative content class;
- enabled/disabled state;
- retrieval method;
- transformation profile;
- output target;
- refresh mode;
- expected owner;
- approval owner/team;
- deletion policy;
- privacy classification;
- optional tab, range or folder filters.

Example:

```yaml
version: 1

sources:
  - id: working-drive
    name: AI Trainers working Drive
    type: google_drive_folder
    url: https://drive.google.com/drive/folders/1Q6GcEtQrpt2vz-M_Rxn2c5rs4fcGZnM0?usp=drive_link
    authority: mixed
    enabled: true
    ingestion_mode: allowlist
    transformation: google-docs-to-markdown
    output: content/source-docs
    refresh: manual
    privacy: review-required
    owner: working-group

  - id: launch-tracker
    name: Directory Launch spreadsheet
    type: google_sheet
    url: https://docs.google.com/spreadsheets/d/1C0DWdC7pzlNCWhfVXTDgpUSed3QvDEFRLtJbQmtz8KQ/edit?gid=0#gid=0
    authority: coordination
    enabled: true
    transformation: launch-tracker-report
    output: reports/launch
    refresh: scheduled
    schedule: "0 18 * * *"
    privacy: internal
    owner: working-group

  - id: directory-records
    name: Authoritative trainer directory records
    type: google_sheet
    url: https://docs.google.com/spreadsheets/d/1QZfo0ujm5S8PItojCdVCEKV6-pgqtcj5MrKdVffsmtI/edit?usp=sharing
    authority: directory-records
    # Keep disabled until the tab/range, field mapping and read-only access are verified.
    enabled: false
    transformation: trainers-sheet-v1
    output: content/trainers
    structured_output: data/trainers.json
    refresh: scheduled
    privacy: field-filtered
    owner: directory-owner
```

### FR-02: Google Drive retrieval

The system must be able to:

- connect to configured Google Drive folders;
- list authorised files recursively where configured;
- filter files by allowlist, file ID, path, MIME type or pattern;
- retrieve Google Docs via Google APIs/export;
- retrieve supported uploaded formats where approved;
- preserve source file ID, URL, name, owner if available and modified timestamp;
- detect new, changed, moved and removed source files;
- avoid ingesting unregistered files from mixed-sensitivity locations by default.

The initial security posture must use an allowlist rather than ingesting an entire Drive folder indiscriminately.

### FR-03: Google Sheets retrieval

The system must be able to:

- retrieve configured spreadsheets;
- address specific tabs and ranges;
- read header rows and data rows;
- preserve spreadsheet ID, tab name and row identifiers where possible;
- normalise empty values, dates, booleans, URLs and multi-value fields;
- detect schema changes;
- reject or flag duplicate identifiers;
- support stable record identifiers independent of row number;
- distinguish published fields from operational/private fields.

### FR-04: Google Docs to Markdown transformation

The system must convert approved Google Docs into Markdown while preserving, where practical:

- headings;
- paragraphs;
- ordered and unordered lists;
- hyperlinks;
- tables;
- emphasis;
- block quotations;
- horizontal separators;
- image references or asset placeholders;
- document title and metadata.

The transformer must:

- remove unsupported inline styling;
- avoid embedding access tokens or private URLs;
- produce predictable file names;
- produce stable formatting to minimise noisy diffs;
- add provenance front matter;
- identify unsupported elements in the refresh report.

### FR-05: Google Sheets to canonical records

The system must map Sheet rows into a canonical directory record model.

Each record should support a stable ID and fields such as:

- name;
- organisation;
- programme or offering;
- summary;
- detailed description;
- delivery mode;
- duration;
- location or coverage;
- audience;
- capability level;
- sector;
- categories;
- tags;
- external URL;
- approved public contact details;
- evidence or testimonial references;
- eligibility status;
- editorial status;
- publication status;
- last source update;
- source record identifier.

The actual schema must be confirmed through the source audit and versioned under `schemas/`.

### FR-06: Canonical Markdown generation

The system must generate one Markdown file per approved trainer, programme or other agreed directory entity.

Recommended naming:

`content/trainers/{stable-id}.md`

Example front matter:

```yaml
---
id: trainer-example-001
title: Example Trainer
organisation: Example Organisation
record_type: trainer
status: draft
publication_status: unpublished
categories:
  - foundational-ai
locations:
  - nationwide
source:
  type: google_sheet
  source_id: directory-records
  document_id: "example-sheet-id"
  tab: Trainers
  record_id: "TR-001"
  source_modified_at: "2026-11-19T02:00:00Z"
generated:
  pipeline_version: "1.0.0"
  generated_at: "2026-11-19T03:00:00Z"
---
```

Generated Markdown files must clearly state through front matter or generated-file comments that direct edits may be overwritten.

### FR-07: Structured output

The system must generate machine-readable outputs for downstream use.

Initial outputs:

- `data/trainers.json`;
- `data/programmes.json`, if programmes are separate entities;
- `data/taxonomy.json`;
- `data/content-manifest.json`.

The structured output must be generated from the same canonical model as Markdown so the two representations cannot drift independently.

### FR-08: Provenance and manifests

The system must produce a manifest containing:

- generated file path;
- canonical record ID;
- upstream source ID;
- upstream document or spreadsheet ID;
- tab/range/record ID where applicable;
- source modification time;
- source checksum or revision;
- transformation version;
- generated checksum;
- generated timestamp;
- validation status.

Recommended location:

`data/content-manifest.json`

### FR-09: Validation

Validation must run before a pull request is marked ready for review.

Validation classes:

1. **Schema validation** - required fields, types and formats.
2. **Taxonomy validation** - values match approved taxonomy.
3. **Identifier validation** - IDs are stable and unique.
4. **URL validation** - format and optional reachability checks.
5. **Privacy validation** - excluded/private fields do not appear in public outputs.
6. **Content validation** - blank titles, malformed Markdown and incomplete records.
7. **Referential validation** - taxonomy or related entity references resolve.
8. **Source validation** - registered source exists and is accessible.
9. **Diff validation** - unexpected mass deletion or field loss is blocked.
10. **Generated-file validation** - generated outputs match canonical models.

### FR-10: Privacy field controls

For structured sources, the source registry or mapping configuration must classify fields as:

- public;
- internal;
- private;
- ignored;
- derived;
- requires-review.

Only public or explicitly approved derived fields may enter public repository outputs.

Private fields must not be written to build logs, pull request descriptions or generated artefacts.

### FR-11: Change detection

The system must identify:

- added source items;
- changed source items;
- removed source items;
- renamed or moved files;
- changed schema/header definitions;
- changed taxonomy values;
- records newly marked for publication;
- records withdrawn from publication.

Change reports must distinguish source deletion from publication withdrawal.

### FR-12: Pull request automation

When valid output differs from the default branch, the system must create or update a pull request.

The pull request must include:

- refresh time;
- trigger type;
- source scope;
- sources successfully refreshed;
- failed or skipped sources;
- added, changed and removed items;
- validation summary;
- privacy warnings;
- taxonomy changes;
- links to workflow logs;
- reviewer guidance;
- whether downstream publication will be affected.

Recommended branch convention:

`automation/source-refresh/YYYY-MM-DD-HHMM`

Recommended pull request title:

`Content refresh: YYYY-MM-DD`

### FR-13: Review and approval

The default branch must be protected.

At minimum:

- direct pushes should be restricted;
- pull requests should be required;
- validation checks should be required;
- code owners should review configuration and workflow changes;
- content owners should review source-derived content changes;
- privacy-sensitive changes should require explicit review;
- taxonomy changes should require taxonomy owner review.

### FR-14: Deletion protection

The pipeline must not automatically delete generated content merely because an upstream item is temporarily inaccessible.

Deletion requires one of:

- explicit upstream publication status indicating withdrawal;
- confirmed source deletion plus configured deletion policy;
- human approval in a pull request.

A configurable mass-deletion threshold must block suspicious runs.

### FR-15: Scheduling

The system must support:

- scheduled refresh;
- manual workflow dispatch;
- source-specific refresh;
- dry run;
- validation-only run.

Initial recommendation:

- directory Google Sheet: daily;
- approved Google Docs: daily or on demand;
- mixed working Drive folder: manual until an allowlist is established;
- link checks: weekly;
- full integrity validation: weekly.

### FR-16: Audit reports

Every run must create a machine-readable and human-readable report.

Recommended outputs:

- `reports/refresh/latest.md`;
- workflow artefact containing detailed logs;
- optional dated reports retained according to repository policy.

The report must include:

- run identifier;
- start and completion times;
- source status;
- item counts;
- changes;
- validation failures;
- warnings;
- unresolved mappings;
- last successful source refresh;
- recommended owner actions.

### FR-17: Observability and notifications

The solution must expose:

- workflow success/failure;
- source access failures;
- transformation errors;
- validation failures;
- stale-source warnings;
- pending pull requests;
- last successful refresh per source.

Initial notifications may use GitHub issues and workflow summaries. External notification channels can be added later.

### FR-18: Local developer execution

Maintainers must be able to run the ingestion process locally using documented commands and non-production credentials.

Local execution must support:

- source selection;
- dry run;
- output to a temporary directory;
- validation;
- fixture-based tests without Google access.

### FR-19: Tests

The repository must include:

- unit tests for source parsing and transformations;
- schema validation tests;
- Markdown snapshot or golden-file tests;
- fixture data with no real private information;
- integration tests using mocked Google API responses;
- idempotency tests;
- deletion-protection tests;
- privacy field-leakage tests;
- workflow configuration validation.

### FR-20: Documentation

The repository must include:

- `README.md` - purpose, architecture and quick start;
- `AGENTS.md` - instructions for coding agents and repository automation;
- `docs/architecture.md`;
- `docs/source-onboarding.md`;
- `docs/content-model.md`;
- `docs/operations.md`;
- `docs/privacy-and-publication.md`;
- `docs/troubleshooting.md`;
- `CONTRIBUTING.md`;
- source registry documentation;
- credential setup instructions that do not expose secrets.

---

## 11. Non-functional requirements

### NFR-01: Security

- Secrets must be held in GitHub Actions secrets, environments or an approved external secret store.
- No Google credentials may be committed to the repository.
- The integration must use least-privilege access.
- The initial implementation should prefer read-only Google permissions.
- Production workflows must not expose tokens in logs.
- Fork-based workflows must not receive production secrets.
- Dependency versions and GitHub Actions should be pinned appropriately.

### NFR-02: Privacy

- The solution must support explicit field-level publication rules.
- Private information must be excluded before repository write operations.
- Logs must be sanitised.
- Public-repository suitability must be confirmed before enabling ingestion.
- If privacy cannot be confidently enforced, the repository must remain private until reviewed.

### NFR-03: Reliability

- A failed refresh must preserve the last approved content.
- Runs must be safe to retry.
- No-change runs must be idempotent.
- The pipeline must handle rate limits and transient API failures using bounded retries.
- Partial failures must be clearly visible.

### NFR-04: Maintainability

- Source adapters and transformers must be modular.
- Mapping rules should be configuration-led where practical.
- Canonical models must be versioned.
- Transformation changes must be testable using fixtures.
- Generated files must not require routine manual repair.

### NFR-05: Performance

For the expected initial directory size:

- a normal incremental refresh should complete within 10 minutes;
- a full refresh should complete within 20 minutes;
- unchanged sources should avoid unnecessary transformation where feasible.

These targets may be revised after the audit establishes source volume.

### NFR-06: Accessibility and content quality

Generated Markdown must:

- use logical heading hierarchy;
- use descriptive links;
- preserve meaningful alternative text where supplied;
- avoid content encoded only through visual formatting;
- remain readable outside the eventual website.

### NFR-07: Portability

- Canonical content must be usable independently of WordPress.
- The pipeline should run in GitHub Actions and locally.
- Website-specific transformation should be a downstream stage.

---

## 12. Proposed repository structure

```text
nzait/
├── README.md
├── AGENTS.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml                  # or package.json, based on implementation choice
├── .env.example
│
├── config/
│   ├── sources.yml
│   ├── field-mappings/
│   │   ├── trainers.yml
│   │   ├── programmes.yml
│   │   └── launch-tracker.yml
│   ├── publication.yml
│   └── validation.yml
│
├── content/
│   ├── trainers/
│   ├── programmes/
│   ├── taxonomy/
│   ├── quality/
│   └── site/
│
├── data/
│   ├── trainers.json
│   ├── programmes.json
│   ├── taxonomy.json
│   └── content-manifest.json
│
├── schemas/
│   ├── trainer.schema.json
│   ├── programme.schema.json
│   ├── taxonomy.schema.json
│   └── source-registry.schema.json
│
├── src/
│   ├── cli/
│   ├── sources/
│   │   ├── google_drive.py
│   │   ├── google_docs.py
│   │   └── google_sheets.py
│   ├── transforms/
│   │   ├── docs_to_markdown.py
│   │   ├── sheets_to_records.py
│   │   └── records_to_markdown.py
│   ├── models/
│   ├── validation/
│   ├── reporting/
│   └── publishing/
│
├── tests/
│   ├── fixtures/
│   ├── unit/
│   ├── integration/
│   └── snapshots/
│
├── reports/
│   └── refresh/
│
├── docs/
│   ├── architecture.md
│   ├── source-onboarding.md
│   ├── content-model.md
│   ├── operations.md
│   ├── privacy-and-publication.md
│   └── troubleshooting.md
│
└── .github/
    ├── CODEOWNERS
    ├── pull_request_template.md
    ├── ISSUE_TEMPLATE/
    └── workflows/
        ├── refresh-content.yml
        ├── validate-content.yml
        ├── link-check.yml
        └── test.yml
```

The implementation language may be selected during technical design. Python is a reasonable default due to its support for Google APIs, document processing, data transformation, JSON Schema and command-line tooling.

---

## 13. Canonical content model

### 13.1 Core entity options

The audit must determine whether the public directory is primarily organised around:

- trainers;
- providers;
- programmes;
- learning experiences;
- a combination of related entities.

The implementation should avoid collapsing distinct concepts into one record if they require different ownership, fields or publication lifecycles.

### 13.2 Stable identifiers

Every entity must have a stable ID that does not depend on:

- Sheet row number;
- display name alone;
- current file name;
- array position.

Preferred ID source order:

1. approved upstream immutable ID;
2. explicitly assigned directory ID;
3. generated UUID stored back in the authoritative operational source, if approved;
4. deterministic fallback only during migration, accompanied by a warning.

### 13.3 Publication lifecycle

Recommended statuses:

- `submitted`;
- `under-review`;
- `changes-required`;
- `approved`;
- `published`;
- `withdrawn`;
- `archived`.

The pipeline must not equate presence in the source Sheet with approval for publication.

---

## 14. Source-to-output mapping

| Source class | Expected authority | Retrieval | Canonical transformation | Repository output | Initial refresh |
|---|---|---|---|---|---|
| Directory Google Sheet | Operational directory records | Google Sheets API | Rows to validated entities | Markdown and JSON | Daily |
| Google Form | Submission intake, not direct publication | Indirect through response Sheet or Forms API | Submission to review record | Report or review data | As required |
| Approved Google Docs | Narrative/source content | Google Drive/Docs API | Document structure to Markdown | Markdown | Daily or on demand |
| Mixed working Drive folder | Mixed drafts and sources | Google Drive API | Allowlisted files only | Markdown/assets/reports | Manual initially |
| Taxonomy source | Controlled vocabulary | API based on actual source | Values to canonical taxonomy | YAML/JSON/Markdown | On change |
| Quality rubric source | Eligibility and review model | API based on actual source | Criteria to canonical rubric | Markdown/JSON | On change |
| Launch tracker | Project coordination | Google Sheets API | Tracker snapshot/report | Internal report | Daily |
| Prototype directory | Presentation reference | HTTP/manual review only | No default ingestion | Audit evidence only | Manual |

---

## 15. GitHub Actions requirements

### 15.1 `refresh-content.yml`

Must support:

- scheduled execution;
- `workflow_dispatch`;
- source selection input;
- dry-run input;
- full/incremental mode;
- environment-based secrets;
- dependency caching;
- retrieval;
- transformation;
- validation;
- diff generation;
- branch creation;
- pull request creation or update;
- workflow summary.

### 15.2 `validate-content.yml`

Must run on pull requests affecting:

- content;
- data;
- schemas;
- source configuration;
- transformation code;
- workflows.

Checks must include:

- tests;
- schema validation;
- Markdown linting;
- link format validation;
- taxonomy validation;
- generated-content consistency;
- privacy leakage tests;
- source registry validation.

### 15.3 `link-check.yml`

Must:

- run weekly and on relevant pull requests;
- check public external links;
- avoid requesting private Google URLs without credentials;
- report redirects and failures;
- avoid modifying content automatically.

### 15.4 Pull request behaviour

The automation must update an existing open refresh pull request where practical rather than create multiple overlapping pull requests for the same source scope.

---

## 16. Authentication and Google integration

### 16.1 Preferred approach

Use a dedicated Google Cloud project and workload identity federation from GitHub Actions where organisational support permits it.

If workload identity federation is not practical for the initial implementation, use a dedicated service account with:

- read-only access;
- explicit sharing to approved files/folders;
- credentials stored only in GitHub secrets or an approved secret store;
- documented rotation and revocation procedures.

### 16.2 Required API access

Likely APIs:

- Google Drive API;
- Google Sheets API;
- Google Docs API where needed;
- Google Forms API only if direct Form metadata is required.

The implementation must confirm the minimum APIs and permissions during technical design.

### 16.3 Access model

Do not grant the service identity access to an entire personal or organisational Drive unless required and approved.

Prefer:

- sharing specific files;
- sharing a dedicated project folder;
- file allowlisting in `sources.yml`;
- read-only access.

---

## 17. Privacy and governance requirements

Before enabling automated ingestion, the implementation must establish:

- whether the repository is public or private;
- which contact information is approved for public use;
- whether submissions include consent for directory publication;
- whether quality evidence can be published;
- whether reviewer notes must remain private;
- whether automated scores can be stored publicly;
- who can approve publication and withdrawal;
- how correction and removal requests are handled;
- retention expectations for withdrawn records.

Until these decisions are confirmed (the repository is public):

- keep real directory records and generated outputs out of the repository;
- ingest only approved non-sensitive test data;
- avoid copying raw source files into GitHub;
- treat all non-explicitly-public fields as non-public.

---

## 18. Audit requirements before implementation

The initial audit must produce:

1. Complete source inventory.
2. Exact source URLs or Google resource IDs.
3. Access and permission status.
4. Data and content inventory.
5. Source-of-truth matrix.
6. Field-level directory schema.
7. Privacy classification for each field.
8. Taxonomy inventory and version decision.
9. Quality rubric inventory and version decision.
10. Current automation and prototype dependency map.
11. GitHub suitability classification.
12. Proposed ingestion contract for every approved source.
13. Missing-source and missing-owner list.
14. Implementation sequencing recommendation.

No production ingestion should begin until the authoritative directory Sheet and field publication rules are confirmed.

---

## 19. Acceptance criteria

### AC-01: Repository foundation

- [ ] Repository structure is created.
- [ ] Default branch protection is enabled.
- [ ] `CODEOWNERS` is configured.
- [ ] Source registry schema exists.
- [ ] Contributor and operations documentation exists.

### AC-02: Source onboarding

- [ ] Known source URLs are registered.
- [ ] Missing sources are explicitly marked and disabled.
- [ ] Each enabled source has an owner and authority classification.
- [ ] Source access follows least privilege.

### AC-03: Google Docs ingestion

- [ ] At least one approved Google Doc can be retrieved.
- [ ] The document is converted into stable Markdown.
- [ ] Provenance metadata is included.
- [ ] Re-running without a source change produces no diff.
- [ ] Unsupported content is reported.

### AC-04: Google Sheets ingestion

- [ ] The authoritative directory Sheet can be retrieved.
- [ ] Configured tabs and ranges can be selected.
- [ ] Rows map to stable canonical entities.
- [ ] Public and private fields are separated.
- [ ] Markdown and JSON are generated from the same canonical model.
- [ ] Duplicate or missing IDs fail validation.

### AC-05: Validation

- [ ] JSON Schema validation is implemented.
- [ ] Taxonomy validation is implemented.
- [ ] Privacy field-leakage tests are implemented.
- [ ] Suspicious mass deletion is blocked.
- [ ] Validation failures prevent merge.

### AC-06: Pull request workflow

- [ ] A source change can trigger a refresh.
- [ ] The workflow creates or updates a branch.
- [ ] A pull request summarises source and content changes.
- [ ] Required checks run on the pull request.
- [ ] Review is required before merge.
- [ ] No-change runs do not create empty pull requests.

### AC-07: Failure handling

- [ ] A source permission failure is visible.
- [ ] Approved repository content is preserved after failure.
- [ ] Stale-source status is reported.
- [ ] Credentials and private data are absent from logs.

### AC-08: Operational readiness

- [ ] Maintainers can run a dry run locally.
- [ ] Scheduled refresh is configured.
- [ ] On-demand refresh is documented.
- [ ] Troubleshooting guidance exists.
- [ ] Ownership for source, automation and review is documented.

### AC-09: Downstream readiness

- [ ] Merged Markdown is readable independently.
- [ ] Structured JSON is documented.
- [ ] The manifest links outputs to sources.
- [ ] Website integration can consume approved outputs without accessing Google sources directly.

---

## 20. Proposed implementation phases

### Phase 0: Discovery and governance

Deliver:

- source audit;
- authoritative-source decisions;
- field schema;
- privacy/publication rules;
- ownership confirmation;
- repository visibility decision;
- technical design.

Exit criteria:

- authoritative directory Sheet identified;
- approved test sources accessible;
- public fields confirmed;
- initial source mappings agreed.

### Phase 1: Repository foundation

Deliver:

- repository structure;
- source registry;
- core documentation;
- canonical models;
- schemas;
- local CLI skeleton;
- test fixtures;
- CI workflow.

### Phase 2: Google Sheets minimum viable pipeline

Deliver:

- directory Sheet connector;
- row mapping;
- canonical record model;
- Markdown generation;
- JSON generation;
- validation;
- dry-run reporting;
- automated pull request.

This is the recommended first end-to-end vertical slice because the directory records are the key operational content.

### Phase 3: Google Docs and Drive ingestion

Deliver:

- Drive allowlist;
- Docs-to-Markdown transformation;
- source provenance;
- asset handling rules;
- unsupported-content reporting;
- source-specific pull request summaries.

### Phase 4: Taxonomy, quality and governance automation

Deliver:

- taxonomy validation;
- quality rubric representation;
- editorial status rules;
- privacy controls;
- owner-based review;
- deletion safeguards.

### Phase 5: Publishing integration

Deliver:

- website-consumable build output;
- content manifest contract;
- approved publication trigger;
- staging validation;
- operational handover.

---

## 21. MVP definition

The MVP is complete when:

1. The authoritative trainer directory Google Sheet is configured.
2. The workflow can retrieve it using read-only credentials.
3. Each publishable row becomes a validated canonical entity.
4. Each entity generates stable Markdown.
5. A consolidated JSON output is generated.
6. Personal/private fields are excluded.
7. Provenance metadata is stored.
8. A changed Sheet creates a reviewable pull request.
9. An unchanged Sheet creates no content diff.
10. A failed retrieval preserves current approved content.
11. Maintainers can manually run and diagnose the workflow.
12. The outputs are ready for downstream website consumption.

Google Docs and broader Drive ingestion can follow immediately after the Sheet-based vertical slice unless an approved narrative document is required for the MVP website.

---

## 22. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Source URLs or permissions are incomplete | Pipeline cannot retrieve required content | Complete source audit and use explicit disabled entries for missing sources |
| Sheet contains private fields | Sensitive information enters repository | Field allowlist, private-by-default mapping and leakage tests |
| Repository becomes a competing authoring location | Content drift and confusion | Mark generated files, document source ownership and prohibit direct edits |
| Upstream schema changes | Broken or incorrect transformations | Header/schema validation and pull request failure |
| Source access temporarily fails | Stale or missing output | Preserve last approved content and report staleness |
| Row numbers are used as IDs | Renames/reordering create incorrect diffs | Introduce stable record IDs |
| Generated formatting changes cause noisy diffs | Review becomes difficult | Deterministic renderer and snapshot tests |
| Automation publishes unapproved listings | Governance and reputational risk | Publication status field, required review and protected branch |
| Source deletion removes public content unexpectedly | Accidental content loss | Deletion protection and mass-deletion threshold |
| Google credentials are over-privileged | Security or privacy exposure | Dedicated read-only identity and file-level sharing |
| Prototype fields differ from source schema | Incomplete canonical model | Reconcile prototype display fields during audit |
| Taxonomy is not controlled | Inconsistent filters and navigation | Versioned taxonomy and validation |
| Quality scoring is treated as authoritative | Unaccountable inclusion decisions | Human approval and clear separation of validation from judgement |

---

## 23. Open decisions

| Decision | Why it matters | Required owner |
|---|---|---|
| Public or private GitHub repository | Decided: public at `cknzraposo/nzait`, contributions via reviewed pull requests | Working group / AI Forum |
| Directory Sheet tab/range and read-only access | Spreadsheet URL is confirmed; ingestion scope and access are required for the MVP | Directory owner / technical owner |
| Associated Google Form | Required to map submission intake | Directory owner |
| Canonical entity model | Determines schemas and output structure | Working group |
| Public field allowlist | Required for privacy | Content and governance owners |
| Stable identifier strategy | Required for reliable refresh and diffing | Directory and technical owners |
| Approved taxonomy source | Required for validation | Taxonomy and QA owner / working group |
| Approved quality rubric source | Required for quality representation | Quality owner / working group |
| Publication approval owner | Required before website automation | AI Forum / working group |
| Google authentication model | Required for secure automation | Technical owner |
| Website integration method | Determines downstream output contract | AI Forum digital owner |
| Image/asset policy | Determines Drive retrieval and repository storage | Website/content owners |
| Source deletion policy | Determines withdrawal and archival behaviour | Content owner |

---

## 24. GitHub implementation brief

When this PRD is supplied to a GitHub coding agent, the agent should:

1. Read the complete PRD before creating files.
2. Treat unknown source URLs, schemas and credentials as unresolved inputs.
3. Never fabricate Google resource IDs or authentication details.
4. Create a secure repository scaffold that can run with fixtures before live credentials are provided.
5. Implement modular source adapters and canonical models.
6. Start with a read-only, dry-run-capable Google Sheets vertical slice.
7. Use generated test fixtures that contain no real personal information.
8. Document every assumption.
9. Add tests before enabling scheduled production refreshes.
10. Avoid direct commits to the protected default branch.
11. Use pull requests for generated content changes.
12. Keep raw private source exports out of Git history.
13. Make generated files deterministic and clearly marked.
14. Stop and report when privacy, ownership or publication rules are unresolved.

---

## 25. Definition of done

The product is done for its initial release when the working group can answer yes to all of the following:

- Can an approved Google source be registered without changing ingestion code?
- Can the system securely retrieve approved Google Sheet and Google Doc content?
- Can it reproducibly convert that content into canonical Markdown and structured data?
- Can every generated artefact be traced to its source?
- Are private fields excluded before repository write operations?
- Does every material source change produce a clear, reviewable pull request?
- Does a failed refresh preserve the last approved content?
- Can owners understand what changed and why?
- Can reviewers approve or reject changes before they are merged?
- Can the AI Forum website consume merged outputs without directly depending on Google Drive or Sheets?
- Can a future maintainer operate the solution using repository documentation?

---

## 26. Initial next actions

1. GitHub owner and visibility decided: public repository `cknzraposo/nzait`.
2. Confirm the authoritative directory Sheet's tab/range and verify read-only access for the refresh identity.
3. Obtain the Google Form URL and confirm how submissions reach the Sheet.
4. Confirm the public field allowlist and private fields.
5. Confirm stable record identifiers.
6. Audit the supplied Google Drive folder and Directory Launch spreadsheet.
7. Confirm the authoritative taxonomy and quality rubric.
8. Select the Google authentication approach.
9. Create the repository scaffold and fixture-based CI.
10. Implement the Google Sheets MVP pipeline.
11. Demonstrate a dry run and generated pull request.
12. Add Google Docs/Drive ingestion after the content allowlist is approved.
13. Define the website publication contract.

