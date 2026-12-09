# Reviewed assessment records

Scanner imports remain candidates. Use a separate `security-assessment` record for human or agent review decisions. Validate it with:

```bash
python3 skills/cyber-audit/scripts/assessment.py /private/path/assessment.json
```

By default the validator checks structure, referenced evidence and status requirements. Optional flags check recorded independent reviews and local byte integrity. No mode executes evidence, authenticates a reviewer or proves an observation. A fabricated observation can still satisfy a data contract. Review the evidence itself before relying on the assessment.

## Fields

The root contains `schema_version: 1`, `kind: "security-assessment"`, `target`, `evidence`, `controls`, `findings` and `limitations`.

- `target`: name, revision or artifact identifier, environment and scope.
- `evidence`: records with a unique ID, kind, source, SHA-256 of collected bytes and a short observation. Keep raw evidence private; paths and hashes are references, not instructions to fetch or execute.
- `controls`: unique IDs, asset, method, status and evidence IDs. Use local control IDs or versioned external requirements after checking the requirement text.
- `findings`: unique IDs, title, status, control IDs and evidence IDs. Scanner severity does not determine the reviewed priority.
- `limitations`: unverified surfaces and collection limits. Include the actual environment represented by the evidence.

## Status requirements

| Status | Required support |
|---|---|
| Control `tested` | Evidence, positive case count, method, positive control, expected/observed result and `outcome` of pass, fail or mixed |
| Control `partial` | Evidence and the remaining coverage gap |
| Control `not-tested`, `blocked`, `not-applicable` | A reason specific to this asset and scope |
| Finding `candidate` | Control association; no automatic confirmation |
| Finding `confirmed` | Evidence, mechanism, preconditions, impact, attempt to disprove and remediation |
| Finding `rejected` | Evidence and rejection reason |
| Finding `needs-context` | Missing context or unresolved interpretation |
| Finding `fixed` | Confirmed-finding fields plus the correction revision |
| Finding `retested` | Correction revision, retest evidence, executed cases, legitimate control, expected/observed results and passing outcome |

For tests and retests, `execution` or `retest` contains `cases_run`, `method`, `positive_control`, `expected` and `observed`. Retests also contain `outcome: "pass"` and reference `retest_evidence`. A failed correction leaves the defect confirmed or unresolved; record the failed retest in evidence.

`tested` describes coverage. A tested control can fail. Report counts by status and retain the scoped denominator; do not convert them into a universal security score.

The [synthetic assessment](../../../examples/assessment.json) shows three confirmed defects alongside working controls. Its green format check does not mean that the reviewed application is safe.

## Optional independent review

Schema version 1 remains compatible with earlier records. An optional `independent_review` on a finding is validated whenever supplied. It contains:

```json
{
  "author": "analysis-session-a",
  "reviewer": "verification-session-b",
  "method": "Fresh context; independent source trace and synthetic replay",
  "reviewed_revision": "the-target-or-fix-revision",
  "decision": "supported",
  "evidence": ["existing-evidence-id"],
  "rationale": "Specific evidence that supports or refutes the boundary failure"
}
```

Use a genuinely separate reviewer/context. `decision` is `supported`, `refuted` or `unresolved`. A confirmed/fixed/retested finding requires `supported`; a rejected finding requires `refuted`. The revision must match `target.revision`, or `fix_revision` for fixed/retested findings. Reuse a prior review only if that evidence still applies. Names and hashes are not identity attestations.

With `--require-independent-review`, confirmed/fixed/retested findings without this record fail the delivery gate. This option does not turn a candidate into a finding or change an existing status. Explain inability to obtain an independent review instead of inventing one.

## Optional evidence byte verification

```bash
python3 skills/cyber-audit/scripts/assessment.py /private/path/assessment.json \
  --require-independent-review --evidence-root /private/path/collected
```

`--evidence-root` is an explicit local read boundary. Each evidence `local_path`, or `source` when `local_path` is absent, must be a relative POSIX path beneath it. For an evidence source described by a URL, keep the URL in `source` and supply the collected file's `local_path`. The command never downloads anything. Absolute paths, traversal, symlinks and special files are rejected. It reads at most 32 MiB per evidence file, 128 MiB in total and 1,000 records. Modified bytes, missing files and files changing during the read fail verification.

Safe descriptor-relative opens are required (POSIX `dir_fd`, `O_DIRECTORY`, `O_NOFOLLOW`). Use a physical evidence-root path with no symlink components, including its ancestors. If the platform lacks these primitives, this optional operation fails explicitly; structural validation remains available. Use an immutable collected copy in a supported environment rather than weakening link checks.

Exit 0 means the selected checks passed; exit 2 means invalid input or an unmet check. No evidence bytes, external URLs or raw filesystem error paths are echoed. An empty evidence list cannot pass byte verification. A matching hash establishes byte integrity, not who collected the evidence or whether its interpretation is correct.
