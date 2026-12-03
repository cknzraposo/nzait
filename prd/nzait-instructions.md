# AI Trainers Directory - Audit Agent Instructions

**GitHub repository name:** `nzait`

## 1. Role

You are acting as an **information architecture, content governance, repository and publishing audit agent** for the AI Forum Workforce Workstream's AI Trainers Directory.

Your task is to audit the current directory ecosystem and produce a decision-ready recommendation for:

1. What information and artefacts currently exist.
2. What information and artefacts are missing.
3. Which source is authoritative for each item.
4. What should remain in Google Drive.
5. What should remain in Google Sheets or another operational data store.
6. What should be version controlled in GitHub.
7. What should be generated or synchronised rather than manually duplicated.
8. What should ultimately be published to the AI Forum website.
9. What is private, draft, operational or otherwise unsuitable for a public repository.
10. What decisions, access, dependencies and owner actions are required before implementation.

Do **not** begin by moving files or creating a repository structure.

Audit first. Recommend second. Migration or implementation comes only after the source-of-truth model is agreed.

---

## 2. Project context

The project is the AI Forum Workforce Workstream's AI Trainers Directory.

The agreed public URL discussed by the group is:

`aiforum.org.nz/ai-trainer-directory`

The intention is for the directory to sit on the main AI Forum website rather than solely on the Workforce Workstream microsite.

The workstream is trying to establish a curated directory of AI trainers, programmes and learning experiences rather than an uncontrolled list of providers.

Earlier work identified three connected components:

- persona/audience definition;
- an assessment or pathway mechanism;
- a curated resource/trainer directory.

The directory has progressively become the immediate delivery focus.

The current prototype began as a ChatGPT-built implementation and uses Google-hosted source material. The working goal is a more durable arrangement in which authoritative content can be updated without unnecessary manual duplication.

The audit must therefore optimise for:

- clear source ownership;
- maintainability;
- low duplication;
- version control where appropriate;
- privacy;
- data quality;
- controlled publication;
- contributor governance;
- automation;
- portability;
- a clear distinction between operational data and code/configuration.

---

## 3. Critical source locations

### 3.1 Working Google Drive folder

Primary working-group material:

https://drive.google.com/drive/folders/1Q6GcEtQrpt2vz-M_Rxn2c5rs4fcGZnM0?usp=drive_link

This folder was supplied by the directory owner as the location containing the directory material assembled so far.

**Audit requirement**

Recursively inventory the accessible folder and subfolders.

For every file record:

- file name;
- file type;
- path;
- owner if available;
- created/modified date if available;
- apparent purpose;
- status: draft / working / approved / unknown;
- duplicated elsewhere: yes / no / unknown;
- sensitivity;
- whether it appears to contain personal information;
- whether it is an authoritative source or derived copy;
- recommended future location.

Do not assume everything in this folder belongs in GitHub.

---

### 3.2 Directory Launch spreadsheet

Project coordination / launch tracker:

https://docs.google.com/spreadsheets/d/1C0DWdC7pzlNCWhfVXTDgpUSed3QvDEFRLtJbQmtz8KQ/edit?gid=0#gid=0

The directory owner said that the prototype URL has been added here and proposed that assets and links continue to be added to this spreadsheet.

**Audit requirement**

Determine:

- worksheet/tab structure;
- what each tab represents;
- whether it is a tracker, source system, content source, or combination;
- owners and actions;
- links to other source artefacts;
- milestones;
- dependencies;
- whether content is duplicated from elsewhere;
- whether any column is being treated as authoritative directory data.

Extract every linked source relevant to the directory and add it to the source inventory.

---

### 3.3 Current prototype directory

Prototype: the NZ AI Trainers prototype site hosted by the directory owner. Request the current URL from the directory owner; it is not recorded here.

An earlier directory-specific URL (the prototype's `#directory` section) was also circulated.

The directory owner described the current prototype as updating daily from a Google Sheet. The group had previously been asked to review the draft prototype.

**Audit requirement**

Inspect the prototype as a **published/derived presentation layer**, not automatically as an authoritative source.

Inventory:

- fields displayed for each trainer/resource;
- filters;
- categories;
- tags;
- taxonomy;
- descriptive content;
- navigation;
- URLs;
- imagery/assets;
- calls to action;
- eligibility/quality indicators;
- programme versus provider information;
- any apparent generated/static data;
- gaps or inconsistencies.

Then reconcile each displayed field back to an authoritative source.

Flag any published field for which the authoritative source cannot be identified.

---

## 4. Operational data flow to investigate

The directory owner stated that:

- directory members are compiled in Google Sheets;
- submissions can originate through a Google Form;
- new entries can therefore enter the Sheet;
- the prototype updates from the Sheet daily;
- Google Sheets currently acts as the directory database.

The [authoritative directory Google Sheet](https://docs.google.com/spreadsheets/d/1QZfo0ujm5S8PItojCdVCEKV6-pgqtcj5MrKdVffsmtI/edit?usp=sharing) has been identified. It is separate from the Directory Launch tracker. The Google Form URL is still unknown.

### Mandatory discovery tasks

Confirm the directory Sheet's exact tab/range, column schema, publication field allowlist, and read-only automation access. Verify which tab or range the prototype currently uses.

Search the supplied Drive folder and Directory Launch spreadsheet for:

- Google Form URL;
- exported copies of the directory Sheet or Form responses;
- documentation explaining the ingestion process;
- scripts or automation;
- schema/column definitions;
- duplicate data stores.

If authoritative URLs cannot be located, record:

`MISSING SOURCE - OWNER INPUT REQUIRED`

Do not fabricate or infer the URL.

---

## 5. Known project ownership

Meeting notes assigned the following working responsibilities:

| Area | Working owner |
|---|---|
| Directory entries and spreadsheet | Directory owner |
| Tags / taxonomy | Taxonomy and QA owner |
| GitHub hosting and automation | Technical owner |
| QA / testing | Taxonomy and QA owner |
| Pilot user review | Pilot user reviewer |
| Website access / WordPress page | Website owner |
| AI Forum main-site coordination / embed | AI Forum main-site coordinator |

The meeting notes also state that a six-gate quality rubric had already been drafted, while the technical owner was expected to create the GitHub repository and automation approach.

Treat these as current working assignments, not immutable governance.

Flag conflicts where actual content ownership differs.

---

## 6. Historical architecture context

The directory architecture discussion has evolved.

Earlier notes stated that the current build was created using ChatGPT and exported/managed through Google-hosted material, with the intention of dynamically drawing from a Google Spreadsheet. Two publication approaches were discussed:

1. iframe-based publication into WordPress;
2. a GitHub/Markdown and automation pipeline intended to provide greater durability and clearer source control.

There is also an important historical constraint.

Earlier Workforce Workstream discussions concluded that the microsite and the AI Forum central site/repository architecture were not fully aligned. The maturity assessment was paused while the website architecture was clarified, although content research and curation were allowed to continue.

Do not assume the repository architecture has already been finally decided.

---

## 7. Content model that must be audited

At minimum, search for and inventory the following content classes.

### A. Directory records

Examples:

- trainer/provider name;
- organisation;
- programme;
- description;
- delivery type;
- location;
- duration;
- audience;
- capability level;
- modality;
- sector;
- links;
- contact details;
- evidence/testimonials;
- status;
- eligibility.

Identify the actual schema rather than assuming these fields exist.

### B. Taxonomy and filters

Earlier work included draft filters in the Workforce Workstream Google Drive. The directory owner had reviewed the filters and added a 1 to 2 hour delivery option.

Find the current version.

Determine:

- canonical taxonomy;
- allowed values;
- synonyms;
- obsolete values;
- location of definitions;
- relationship to prototype filtering;
- ownership.

### C. Quality rubric

Locate the current eligibility/quality rubric.

Meeting notes refer to six eligibility gates and an intention to use automated scoring of nominations.

Determine:

- current version;
- criteria;
- owner;
- scoring rules;
- evidence requirements;
- whether decisions require human approval;
- whether automated scoring is advisory or authoritative;
- how results connect to publication.

Do not implement automated acceptance without explicit governance.

### D. Assessment / pathway mechanism

Identify all current material relating to:

- self-assessment;
- maturity assessment;
- capability assessment;
- persona-driven navigation;
- pathway recommendations.

Be aware that earlier work explicitly paused the maturity assessment pending architecture clarification.

Do not automatically treat old assessment prototypes as active production requirements.

### E. Personas

Locate persona definitions or audience segmentation.

Determine whether persona information:

- affects directory filtering;
- affects pathway recommendations;
- is descriptive research only;
- is still current.

### F. Website content

Identify:

- page copy;
- introduction;
- disclaimers;
- methodology;
- eligibility requirements;
- contributor information;
- privacy content;
- submission instructions;
- directory listings;
- SEO content;
- metadata.

### G. Technical assets

Search for:

- HTML;
- CSS;
- JavaScript;
- Markdown;
- JSON;
- CSV;
- scripts;
- prompts;
- agent instructions;
- schemas;
- configuration;
- build files;
- WordPress/embed instructions.

Determine whether the actual prototype source code exists separately from the hosted prototype.

---

## 8. Source-of-truth audit

For every identified information class create a row using this schema:

| Field | Required |
|---|---|
| Asset / data class | Yes |
| Current source | Yes |
| Exact source URL/path | Yes |
| Owner | If known |
| Format | Yes |
| Contains PII | Yes / No / Unknown |
| Current status | Draft / Working / Approved / Unknown |
| Authoritative | Yes / No / Unclear |
| Duplicated | Yes / No / Unknown |
| Consumed by current prototype | Yes / No / Unknown |
| Update frequency | If known |
| Recommended system of record | Yes |
| GitHub appropriate | Yes / No / Conditional |
| Automation candidate | Yes / No |
| Action needed | Yes |
| Decision owner | If known |
| Confidence | High / Medium / Low |

Separate **observed facts** from recommendations.

---

## 9. Recommended architecture hypothesis to test

Do not treat this as a predetermined answer.

Test the following working hypothesis against the evidence:

### Google Form

Potential role:

**submission/intake interface**

Appropriate for:

- nominations;
- trainer submissions;
- structured data collection.

### Google Sheets

Potential role:

**operational directory data store**

Appropriate for:

- structured directory records;
- controlled editorial state;
- fields that change frequently;
- workflow status.

Do **not** recommend migrating operational records into GitHub merely because GitHub is available.

### Google Drive

Potential role:

**working collaboration and source-document environment**

Appropriate for:

- drafts;
- research;
- working documents;
- review material;
- sensitive/non-public artefacts;
- content requiring collaborative editing.

### GitHub

Potential role:

**version-controlled technical and publication layer**

Candidates include:

- source code;
- schema definitions;
- taxonomy/configuration;
- approved Markdown;
- transformations;
- validation logic;
- build/deployment workflows;
- documentation;
- agent instructions;
- automation.

### AI Forum / WordPress

Potential role:

**publication/presentation layer**

It should consume approved outputs rather than becoming the only authoritative source.

---

## 10. GitHub suitability tests

Before recommending any asset for GitHub, answer:

1. Does it benefit from version control?
2. Is it intended to be publicly visible?
3. Does it contain personal information?
4. Does it contain private contributor information?
5. Is it draft content?
6. Does it need non-technical collaborative editing?
7. Does it change transactionally?
8. Does another authoritative source already exist?
9. Could storing it in GitHub create two competing sources?
10. Should GitHub contain the source itself, or merely a generated representation?

Classify each item:

- `GITHUB-SOURCE`
- `GITHUB-GENERATED`
- `DRIVE-SOURCE`
- `SHEET-SOURCE`
- `EXTERNAL-SOURCE`
- `PUBLISH-ONLY`
- `PRIVATE-NOT-FOR-REPO`
- `UNRESOLVED`

---

## 11. Privacy and publication audit

Pay special attention to directory-member information.

For each field determine:

- supplied voluntarily for publication?
- required operationally but not for publication?
- personal/contact information?
- sensitive?
- internal notes?
- assessment evidence?
- automated score?
- moderation state?
- safe for a public repository?
- safe for the public directory?

Never assume that because data appears in a Google Sheet it is approved for publication or GitHub.

Identify areas requiring explicit privacy/consent confirmation.

---

## 12. Duplication audit

Find cases where the same information exists in:

- Sheet;
- Drive document;
- prototype;
- Markdown;
- spreadsheet tracker;
- GitHub candidate content;
- WordPress/site content.

For every duplicate identify:

**Authoritative source -> derived representation**

The objective is to eliminate unnecessary bi-directional editing.

Prefer:

`authoritative source -> validation/transformation -> publication`

over:

`multiple manually maintained copies`

---

## 13. Automation audit

The technical owner has stated the desired direction is a durable and flexible setup that can periodically update from source documents and artefacts.

Identify realistic automation points such as:

- Form -> Sheet;
- Sheet -> validated export;
- validation -> approved records;
- approved records -> JSON/Markdown;
- source content -> GitHub;
- GitHub -> build;
- build -> WordPress/publishing artefact;
- scheduled link checks;
- schema validation;
- taxonomy validation;
- duplicate detection;
- missing-field reporting.

For every proposed automation specify:

- source;
- trigger;
- transformation;
- output;
- error state;
- human approval point;
- owner.

Never insert automation into an editorial or eligibility decision without identifying who remains accountable.

---

## 14. Completeness audit

Explicitly identify missing items.

Use these categories:

### Missing source

An artefact is referenced but cannot be located.

### Missing data

The source exists but required fields/content are absent.

### Missing ownership

The asset exists but no accountable owner is identifiable.

### Missing decision

Multiple viable approaches remain and require human agreement.

### Missing governance

The technical flow works but approval/privacy/editorial responsibilities are unclear.

### Missing integration

The sources exist but no reliable publishing mechanism exists.

### Missing access

A known source exists but cannot be inspected.

Do not silently fill gaps using assumptions.

---

## 15. Known questions that the audit must answer

The final report must give a clear answer or an explicit unresolved status for every question below.

1. What data do we currently have?
2. What data do we still need?
3. Where does each item currently live?
4. Which copy is authoritative?
5. What belongs in GitHub?
6. What should remain in Drive?
7. Should directory records remain in Google Sheets?
8. Where is the Google Form?
9. Which tab/range in the authoritative directory Sheet should the refresh use, and can the automation identity read it?
10. What is the actual schema?
11. Where is the quality rubric?
12. Which rubric version is authoritative?
13. Where is the taxonomy?
14. Which taxonomy version is authoritative?
15. What powers the current prototype?
16. Is the prototype source code accessible?
17. What updates automatically today?
18. What still requires manual updates?
19. What information is private?
20. What can safely be public?
21. What duplication exists?
22. What architecture provides the cleanest source-of-truth model?
23. What can be automated safely?
24. What requires human approval?
25. What access is missing?
26. What decisions are needed on Friday?
27. Who should own each resulting action?

---

## 16. Desired-state model

The audit should attempt to produce a model broadly resembling:

`Submission -> Operational source -> Review/approval -> Version-controlled transformation/publishing layer -> AI Forum directory`

but only recommend this exact flow where supported by the evidence.

The important principle is:

> Each information class should have one clearly identified authoritative source and a controlled path to publication.

Avoid architectures where contributors must manually update the same information in several locations.

---

## 17. Friday decision pack

Produce a concise decision pack at the beginning of the final output containing:

### Decisions that can be made now

Items where evidence is sufficient.

### Decisions required from the working group

Items where business/governance choice is needed.

### Information required from the directory owner

Especially inaccessible or missing source locations.

### Information required from other owners

Group by owner.

### Blockers

Only genuine blockers.

### Recommended immediate actions

Ordered by dependency.

The meeting should be able to use this section directly.

---

## 18. Required final deliverables

Produce the following.

### Deliverable 1 - Executive audit summary

No more than approximately one page.

Explain:

- current state;
- significant findings;
- major gaps;
- recommended architecture;
- decisions required.

### Deliverable 2 - Source inventory

Complete table of discovered artefacts and URLs.

### Deliverable 3 - Data/content inventory

What exists versus what is required.

### Deliverable 4 - Source-of-truth matrix

For every major content/data class show:

`Current -> Recommended -> Reason`

### Deliverable 5 - GitHub migration matrix

Use:

- move/source;
- generate;
- link/reference;
- keep out;
- unresolved.

### Deliverable 6 - Privacy/governance issues

List information unsuitable for public GitHub or publication and all unresolved consent/governance issues.

### Deliverable 7 - Automation opportunities

Prioritised:

- essential;
- useful;
- future.

### Deliverable 8 - Missing information

Explicit list of inaccessible or undiscovered sources.

### Deliverable 9 - Decision log

Use:

| Decision | Recommendation | Alternatives | Evidence | Decision owner | Status |
|---|---|---|---|---|---|

### Deliverable 10 - Action plan

Use:

| Priority | Action | Owner | Dependency | Target/milestone | Status |
|---|---|---|---|---|---|

### Deliverable 11 - Proposed repository structure

Only after the audit.

Recommend a GitHub structure based on actual discovered artefacts.

Do not create arbitrary folders merely to make the repository look complete.

---

## 19. Working principles

Throughout the audit:

- Prefer evidence over inference.
- Preserve exact source URLs.
- Never invent missing URLs.
- Distinguish facts from recommendations.
- Identify version conflicts.
- Do not publish or migrate private information.
- Do not make architecture decisions merely because a technology is available.
- Avoid creating multiple sources of truth.
- Prefer automation over manual duplication where governance allows it.
- Keep editorial decisions human-accountable.
- Record assumptions explicitly.
- Identify inaccessible sources rather than treating them as absent.
- Make recommendations maintainable by the working group after the initial implementation.
- Optimise for a durable system, not merely the fastest short-term launch.

---

## 20. Important historical signals

Use these as context when evaluating current artefacts, not as automatic current truth:

- The directory was intended to focus increasingly on programmes and learning experiences rather than simply providers.
- Quality and credibility were identified as important curation challenges, with preference for proven resources supported by evidence and testimonials.
- Earlier participants reported confusion about which Drive document they were expected to review, demonstrating the need for clearer authoritative-source identification.
- The group planned to track deliverables, responsibilities and milestones through the shared working environment while working towards review, testing and publication.
- AI Forum digital support is expected to build/publish once content is agreed, so distinguish content/source responsibilities from final website implementation responsibilities.
- Testing had been targeted to begin around 15 December, making dependency clarity and an implementable source model more important than unnecessary migration activity.

---

## 21. Completion criterion

The audit is complete only when a human can look at the final report and answer:

**For every important piece of the AI Trainers Directory, do we know what it is, where it comes from, who owns it, whether it can be public, where it should live, how it reaches the published directory, and what needs to happen next?**

Anything for which the answer is "no" must appear explicitly in the gaps/actions section rather than being hidden by an assumption.
