# Third-party notices and provenance

Project authorship is recorded in [CREDITS.md](CREDITS.md). The notices below apply to redistributed third-party material.

## Trail of Bits

Source: [trailofbits/skills](https://github.com/trailofbits/skills), commit `149d7b21f4067765b82e67029730b42d228ef4b4`, retrieved on 9 December 2026. Authors: Trail of Bits and contributors. Licence: Creative Commons Attribution-ShareAlike 4.0 International. The [full licence is included](skills/cyber-audit/references/upstream/trailofbits/LICENSE).

Copied sets: constant-time-analysis, property-based-testing, variant-analysis, semgrep-rule-creator, zeroize-audit, agentic-actions-auditor, supply-chain-risk-auditor and testing-handbook-skills. They contain 338 files and 22 documentation entry points. File contents are unchanged from the pinned source. The 22 `SKILL.md` filenames were renamed to `SOURCE.md` to prevent discovery as additional skills. [upstream-lock.json](skills/cyber-audit/references/upstream-lock.json) records the path mapping and SHA-256 hashes.

These resources retain their attribution and licence terms. Their application-specific workflows are not automatically activated. Their scripts have not been validated or executed as part of this delivery.

## MITRE ATT&CK

© 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

Source: [mitre-attack/attack-stix-data](https://github.com/mitre-attack/attack-stix-data), release `v20.1`, commit `f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7`, retrieved on 9 December 2026. [MITRE licence and disclaimers](skills/cyber-core/references/attack/LICENSE.txt).

The Enterprise, ICS and Mobile bundles were transformed into a local index. The transformation selects active objects relevant to the library, removes revoked or deprecated objects and normalizes fields. The result is not a complete STIX bundle. [provenance.json](skills/cyber-core/references/attack/provenance.json) records the sources, input hashes and transformation.

ATT&CK does not guarantee exhaustive coverage of adversary behavior. Its descriptions are reference data and do not authorize audit actions.
