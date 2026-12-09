# Library architecture

Codex and Claude Code discover the same nine skills. The audit coordinator selects from eight domains, which load their methods as needed. Each method belongs to one domain. A handoff passes the evidence and the question the next domain needs to resolve.

```mermaid
flowchart TD
    A[cyber-audit: context and plan] --> C[cyber-core: references and evidence]
    A --> P[cyber-pentest]
    A --> S[cyber-appsec]
    A --> O[cyber-ot]
    A --> H[cyber-hunting]
    H --> F[cyber-dfir]
    H --> D[cyber-detection]
    D --> V[cyber-purple-team]
    V --> D
    P --> R[Findings and coverage]
    S --> R
    O --> R
    F --> R
    V --> R
    R --> C
```

The arrows show information flow. They do not trigger agent delegation or tool execution.

## Responsibilities

| Domain | Responsible for | Handoff when needed |
|---|---|---|
| Core | Controls, taxonomies, evidence and priorities | Send the scenario and question to the technical domain |
| Pentest | Exposure and authorized active verification | Send code causes to AppSec and industrial equipment checks to OT |
| AppSec | Code, application configuration and fixes | Send remote verification to Pentest and detection signals to Detection |
| Detection | Rules, telemetry requirements and tests | Send alert delivery tests to Purple team |
| Hunting | Investigative hypotheses and pivots | Send incidents to DFIR and repeatable detections to Detection |
| Purple team | Test scenarios and evidence at each stage | Send failures to the responsible component owner |
| DFIR | Preservation, collection, timelines and analysis | Send fixes to AppSec and rule changes to Detection |
| OT | Physical process, equipment, protocols and operating constraints | Send embedded code questions to AppSec with the OT constraints |

## Files

```text
skills/
  cyber-audit/       audit coordination, shared contract, local tools and source registry
  cyber-core/        threat models, research, triage, controls and ATT&CK index
  cyber-pentest/     network exposure, Windows/AD and Linux
  cyber-appsec/      code, platforms, cloud and AI
  cyber-detection/   Sigma, YARA and SIEM
  cyber-hunting/     hypothesis-driven investigation
  cyber-purple-team/ detection chain validation
  cyber-dfir/        evidence, endpoints and incident response
  cyber-ot/          architecture, protocols, firmware and vendors
scripts/            compilation, validation, installation and source checks
tests/              tool tests, queries and Semgrep fixtures
examples/           synthetic review, reproduction and assessment records
```

Edit methods in `references/modules/*.md` or the domain reference files. Additional specialist controls live in `domain-controls.json`. `compile_controls.py` builds 58 records containing applicability, procedure, evidence requirements, references and execution conditions. They can be queried offline.

The MITRE snapshot is a derived index, identified by its source commit and input bundle hashes. Trail of Bits file contents are unchanged. Their entry files are named `SOURCE.md` to prevent discovery as additional skills. The provenance lock records the path mapping.

The December snapshot uses ATT&CK 20.1 and retains ICS asset objects, analytic references, log-source context and mutable detection parameters. `knowledge.py attack --type` narrows queries to a supported object type and every response identifies the snapshot release/commit. This is a dated, selected-field index, not a live threat feed or a full STIX database.

Claude Code's plugin manifests live in `.claude-plugin/`. The plugin contains the whole library, preserving references between domains. Codex continues to use the symlink installer. [PLATFORMS.md](PLATFORMS.md) documents both clients.

Targeted guides live beside the domain references and are loaded through the relevant methods. They add test matrices without adding discoverable skill entry points. Scanner candidates and [reviewed assessments](skills/cyber-audit/references/assessment-format.md) have separate contracts; structural validity does not establish security.

## Handoff and results

Pass the objective, asset and version, identity, established permissions, hypothesis, available evidence and unresolved question. Return the finding, status, preconditions, effect, reference, proposed fix and a check that could disprove the finding.

Plan entries remain `not-tested` until execution. Scanner imports remain `candidate`. A status of `confirmed`, `fixed` or `retested` requires an explicit decision and evidence in the audit record. Coverage records distinguish tested, partial, untested, inapplicable and blocked checks.

The [review workflow](skills/cyber-audit/references/review-workflow.md) distinguishes full, focused, diff and incremental review. Reuse the control ledger for bounded units and reconcile cross-unit paths. Optional independent-review records bind a distinct author/reviewer and a decision to the target or fix revision. The validator enforces this contract when supplied or explicitly required; it cannot authenticate a reviewer.

Optional evidence byte verification uses an explicitly supplied physical root, descriptor-relative no-follow reads, regular files and fixed byte limits. It never fetches source URLs or executes evidence. Platforms without the necessary filesystem primitives fail this optional check explicitly.

## Updates

Review one source at a time. Compare versions, check licence and compatibility, then rerun the relevant tests. A standard update must not silently change control identifiers in an existing report. Select payload and detection references for a specific question; importing a collection does not add an autonomous scan capability.

`scripts/build_attack_index.py` builds a candidate index from explicitly supplied local STIX bundles, a commit and a licence. It writes to a new directory. Check the input hashes against the stated commit before adopting the result. It does not download data or replace the active snapshot.
