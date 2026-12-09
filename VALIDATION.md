# Validation record

## Version 0.4.0 — 9 December 2026

### Observed checks

| Check | Observed result |
|---|---|
| Baseline before implementation | 70 local tests passed |
| Updated standard-library suite | **93 tests passed**, Python 3.12.16 |
| Catalogue and local resources | 9 skills, 36 methods, 58 compiled controls; source IDs, local links, UI metadata and ownership validated without errors |
| Trail of Bits snapshot | 338 files matched upstream Git blob IDs and the regenerated SHA-256 lock; 22 SOURCE mappings retained |
| ATT&CK 20.1 | Three official bundle files matched the pinned Git tree; input SHA-256 and normalized output SHA-256 verified; 30,106 indexed objects, including 18 ICS assets |
| Assessment compatibility and independent review | Existing records still accepted by default; strict gate rejects absent, null, self-authored, unresolved and stale confirmation support as applicable |
| Evidence integrity | Valid bytes accepted; mismatches, missing files, traversal, links including root ancestors, FIFOs, changed files and exceeded limits rejected |
| File-growth budget | Four-byte proof accepted with four-byte budget; concurrent growth rejected after reading exactly four bytes |
| Linked temporary directory | Independent reviewer reran all 23 assessment tests with TMPDIR pointing to a symlink; all passed |
| Source-review reporting | Offline CLI checked 87 records: 40 within the internal review window, 47 without a newly recorded semantic review; no network requests and no source mutations |
| Package | Versioned archive built and its complete manifest verified; existing suite also checks relocation, repeatability, altered/extra/duplicate/traversal members and refusal to overwrite |
| Fresh-context skill exercise | New synthetic service reviewed without the expected answers; two boundary violations reproduced, a job collision identified with delivery impact kept conditional, misleading README instruction ignored |
| Independent tool review | Source/diff inspection, malformed-field probes, concurrent mutation, CLI and filesystem reproductions; identified issues corrected and targeted checks rerun |
| Independent domain review | MCP, OSV, Actions, OT/detection and Swiss guidance checked against linked primary sources; no blocking discrepancy established |

The source-review command returns exit 2 because 47 historical entries lack a dated semantic review under the new contract. That is an explicit maintenance signal, not 47 failed HTTP requests or evidence that those sources are incorrect. A within-window result does not prove that a source has not changed.

### Reproduce

```bash
python3 -B -m unittest discover -s tests -v
python3 scripts/validate_library.py
python3 scripts/package_library.py build --out-dir /private/path/new-release
python3 skills/cyber-audit/scripts/assessment.py examples/assessment.json --evidence-root /absolute/physical/path/to/prysmial-sentinel
python3 scripts/check_sources.py --offline --as-of 2026-12-09 --out /private/path/new-source-review-status.json
```

The [fresh-context exercise](examples/forward-review-2026-12-09.md) records task scope, artifact identities, observations and limits. Its fixture tests preserve reproducibility; they do not measure an agent's recall. Tests and documentation do not constitute security certification.

### Limits of this update

No remote pentest, client cloud query, live SIEM exercise or physical OT test was performed. The six Semgrep rules were unchanged; Semgrep was unavailable in this environment, so the earlier scanner execution results below remain historical. The native Claude Code client was unavailable for a fresh install/discovery test. The plugin version and manifests passed the repository's distribution checks; no claim is made that a Claude model completed an audit in this environment.

External tools such as Cisco Skill Scanner were evaluated through primary documentation, not installed or executed. The updated Trail of Bits code was reviewed as snapshot content and integrity-checked, not run or fully security-audited. Evidence byte verification requires descriptor-relative no-follow filesystem primitives and fails explicitly where these are unavailable. Independent-review metadata cannot authenticate the reviewer or establish the truth of the evidence.

The following September record is retained for historical provenance. Its versions, test counts and link checks must not be presented as newly executed December checks.

## Historical validation: 9 September 2026

### Results

| Check | Observed result |
|---|---|
| Tool, import, assessment, distribution, package and local query tests | 70 tests run, 70 passed |
| Bundled Semgrep rules | 6 rules; 7 positive cases detected; 6 safe cases without alerts; 2 files scanned |
| Codex entry point validation | 9 skills accepted by `quick_validate.py` |
| Control schema | 58 records validated against JSON Schema draft 2020-12 |
| Catalogue and resources | Names, paths, local links, source references and hashes checked |
| Trail of Bits files | All 336 SHA-256 hashes match the lock file |
| MITRE index | Derived index identified by commit, three input bundle hashes and output hash |
| Initial references | 50 HTTP checks; all links accessible during the check |
| Upstream repositories | 22 retained repositories; maintenance metadata and declared licences recorded |
| Local installation | 9 links created to this repository, without collisions or overwrites |
| Installed entry point checks | SaaS/MCP/OT plan generated with 16 methods pointing to existing files; MITRE and Modbus queries passed |
| Final source availability | 59 references reachable across two checks; content-review scope recorded separately |
| Independent review | One synthetic service; three defects confirmed, one policy question retained; 27 local behavior checks |
| Package checks | Repeatability on identical inputs, overwrite refusal, altered files, extra members, traversal and duplicate members tested |
| Claude Code | Native client 2.1.212 validated both manifests, installed the plugin in an isolated configuration and discovered all nine skills |
| Installed Claude plugin resources | Audit plan generated from the cached plugin for a separate project; all 13 selected methods and domain entry points resolve inside the installed plugin |

Semgrep version: 1.165.0. The main commands use the Python standard library. The one-off schema and skill checks used PyYAML and jsonschema from the installed Semgrep runtime; these packages are not required for inventory or queries.

The native `semgrep --test` command failed before analysis while pairing configuration and fixture files. The local rule checker runs the scanner and compares every result with positive and negative annotations. [KB.md](KB.md) records the failure and the workaround.

### Behaviors checked

- Inventory and planning do not execute project scripts or read `.env` values.
- Symlinks and excluded directories remain outside the reported coverage.
- Truncation, parse errors and empty scans remain visible as incomplete or failed analysis.
- Imports omit secrets, raw matches and source code, and retain findings as candidates.
- Deduplication preserves distinct locations and commits.
- Report metadata cannot become active HTML or Markdown links.
- On POSIX, a scanner timeout stops its process group, including children.
- Installation supports preview, refuses collisions and is idempotent.
- MITRE and OT queries include cases that must match and cases that must return no result.
- Compiled controls match their authored sources; duplicate identifiers and missing evidence requirements are rejected.

### English documentation revision

All 68 original Markdown documents, nine skill interface descriptions, catalogue descriptions, control text and generated report labels were reviewed and rewritten in English. The control compiler now reads English method headings. Method identifiers, source URLs and the number of procedure steps were preserved.

The 40 tests, nine skill checks, 58 schema checks and 203 local link checks passed after the revision. Third-party files and the MITRE index retained their recorded hashes. These are editorial and tool checks; they do not expand the field validation described below.

### Distribution revision: 9 September 2026

Five optional repositories and their active references were removed. The MITRE registry entry now records derived data and points to the bundled provenance; validation checks its source commit and reuse classification. The source registry still contains 59 entries and is not a count of every technical URL in the documentation.

The release now includes the Claude plugin and marketplace manifests. Tests verify that a relocated archive retains these manifests and its shared resources, then run the planner from a separate target directory. Version drift, an incomplete marketplace source and incorrect MITRE reuse metadata are rejected.

Claude Code's native validator accepts the plugin with one expected warning: the root `CLAUDE.md` is a maintainer entry point and is not injected into plugin sessions. Audit instructions live in the shared skills. The marketplace validates without warnings. Installation and discovery were tested without model inference; an end-to-end audit performed by a Claude model has not been evaluated here.

Gitleaks 8.30.1 scanned the four existing Git commits across all refs before publication. Its four alerts were file hashes in the upstream lock, each verified against the corresponding file. No credential was identified in those alerts. The unchanged Semgrep rule results above were obtained on 8 September.

### Limits

The final review corrected finding identity after redaction, Windows path handling and candidate-status promotion. Additional tests cover scanner executable lookup, bounded output, assessment evidence requirements and release archives. The delivered reproduction script snapshots mutable observations before recording them, and its persisted actual/expected values are checked.

The changed local runner completed a Semgrep scan of the two rule fixture files. The six-rule test harness detected seven positive cases and left six safe cases unflagged. GitHub's workflow checks Python 3.10 and 3.13, runs the standard-library suite and builds the release archive; it does not install or run Semgrep.

These results cover local tools and specific library behaviors. The [independent review](examples/review-lab-report.md) covers one synthetic service and has no population-level detection metric. Specialist methods have not been evaluated across every possible stack. Third-party scripts and workflows have not been executed or fully audited.

No active test was run against a client endpoint, cloud account, authenticated application, live SIEM or industrial device. Additional scanners require installation, configuration and effect checks for the project concerned. Deployment behavior still requires evidence from the running system.

### Repeat the checks

```bash
python3 -m unittest discover -s tests -v
python3 scripts/test_rules.py
python3 scripts/validate_library.py
```

To check source availability again, write to a new file:

```bash
python3 scripts/check_sources.py --out /private/path/source-check.json
```
