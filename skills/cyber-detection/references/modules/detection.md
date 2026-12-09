# Detection and telemetry

## Procedure

1. Start with the behavior to observe and its preconditions. Map ATT&CK or ATLAS techniques to data actually ingested, retaining the domain and dataset version. Select the required data components, platform and asset context; a technique tag does not prove the event is observable.

2. Review collection, timestamps, identity, enrichment, normalization and retention. Fields in source logs may disappear before correlation.

3. Write rules against stable fields and relevant variants. Add positive and benign events, then test schema validation, backend conversion and actual query syntax. Record conversion warnings, unsupported conditions and processing-pipeline versions. Preserve upstream licence, identity and maturity status; a derived rule needs traceable provenance.

4. Measure matches, false positives and volume in an identified corpus. Include near-miss benign activity, missing/null fields, case variants and timing effects where relevant. Record examined and matched object counts separately; a parse failure or an empty corpus is not a negative test. For YARA, assess string cost and engine limits; for network rules, assess direction, protocol and flow state.

5. Test event → rule → alert → notification using authorized synthetic data. A matching query does not prove the operator received an alert.

6. Use the [targeted verification cases](../telemetry-validation.md) when this surface is present. Select cases for the actual architecture and record the observed limits.

## Required evidence

Provide the rule, source/licence, engine and conversion versions, sanitized corpus, positive and negative cases, and alert delivery stage actually verified. Record missing fields, collection limits and untested variants as gaps in coverage. Keep source maturity separate from local validation status.

## Tools and limits

Use Sigma, YARA-X, Suricata and the selected SIEM. Use harmless markers; keep existing malicious samples isolated and do not execute them to test a static rule.

## References

- [Sigma rules](https://github.com/SigmaHQ/sigma): External detection reference.
- [Sigma rule specification](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html): Version 2.1.0, released 2025-08-02; verify the deployed converter.
- [MITRE ATT&CK updates](https://attack.mitre.org/resources/updates/): Check upstream changes separately from local snapshot provenance.
- [Suricata documentation](https://docs.suricata.io/en/latest/): Match the deployed engine.
- [MITRE ATT&CK](https://attack.mitre.org/): Cite technique and version.
- [MITRE ATLAS](https://atlas.mitre.org/): AI taxonomy.

For recent requirements or vulnerabilities, use the [research method](../../../cyber-audit/references/research-policy.md).
