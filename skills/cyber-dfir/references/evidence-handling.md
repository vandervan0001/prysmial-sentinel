# Evidence handling and incident records

Use a small, traceable record for each investigation. This is a working template for the analyst, not a new scanner-import format or a guarantee of forensic admissibility. Follow the engagement's retention, legal-hold and storage requirements.

## Evidence register

| Field | Record |
|---|---|
| Identity | Case ID, evidence ID, affected asset/account reference, collector and responsible owner |
| Origin | Source system/tenant, collection method, tool/version, export/query parameters reference and permission scope |
| Time | Acquisition start/end in UTC, original timezone, known clock offset, event time range and retention limit |
| Integrity | Original artifact location under restricted access, byte size, digest algorithm and digest |
| Completeness | Pagination, filters, inaccessible sources, sampling, parse errors, gaps and collection side effects |
| Custody | Each transfer/access or transformation, actor, time, purpose, input/output evidence IDs and digest |
| Sharing | Data owner, source restrictions, permitted recipients, approved sanitized derivative and retention decision |

Preserve original bytes separately from analysis copies. An exported log may already have been filtered or normalized; retain this limitation. Hash the original and each derivative, including redacted reports, without replacing the original digest. Acquisition may itself create events or affect a volatile system; document such effects and use the least disruptive collection that answers the question.

## Timeline and uncertainty

Keep separate fields for event time, ingestion time and acquisition time. Retain the original timestamp and timezone when converting to UTC. Record ordering uncertainty when clocks cannot be reconciled. Distinguish `observed`, `inferred` and `unknown`; link each statement to evidence IDs and note a plausible alternative explanation. An IP address, filename, malware-family match or ATT&CK technique alone does not identify an actor.

For searches that return nothing, state the assets, accounts, time interval, event types and collection coverage that were checked. Missing logs cannot prove there was no exfiltration, no persistence or no earlier compromise. Ask for the smallest missing artifact that can change the response decision.

## Action log

Record `action_id`, `status` (`proposed`, `performed`, `failed` or `reversed`), responsible operator, authorization reference, scope, time, expected effect, observed effect, evidence IDs, dependencies and rollback. Record the actual result before considering the action complete. Credential rotation needs verification of affected sessions, applications and services; restoration needs acceptance criteria and monitoring.

## Sharing and minimization

Redact secrets, access tokens, personal data and unnecessary internal identifiers before display or export. Keep raw originals restricted; do not commit client evidence into the skill repository. Use neutral evidence identifiers in queries and consolidated reports. Uploading a sample, log, hash-linked private dataset or source excerpt to a sandbox, AI provider or enrichment service requires permission appropriate to that disclosure.

When the source applies [FIRST TLP 2.0](https://www.first.org/tlp/), preserve its label and recipient boundaries, including `TLP:AMBER+STRICT` where supplied. TLP describes information-sharing boundaries; it does not replace access controls, legal duties, consent or contractual restrictions. Do not downgrade a label merely because the report was redacted.

Reference: [NIST SP 800-61 rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), final April 2025. For a specialized forensic collection, verify platform-specific acquisition guidance and preserve the limitations of the chosen method.
