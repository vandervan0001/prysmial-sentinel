# Incident response and evidence

## Procedure

1. Establish the incident owner, affected service and immediate safety or continuity constraints. Preserve available evidence with source, time, timezone, hash and collection method using the [evidence handling record](../evidence-handling.md). Work on copies and distinguish observations, hypotheses and missing data. Identify time-sensitive retention and notification decisions early.

2. Build a correlated timeline of identities, access, deployments and changes. Preserve original timestamps alongside normalized UTC and distinguish event, ingestion and acquisition times. Check clock offsets, collection gaps and shared identities before inferring causation or attribution.

3. Define confirmed scope and possible extensions. Missing exfiltration traces are inconclusive when telemetry could not observe the transfer.

4. Prepare proportionate containment for affected sessions, keys, resources and dependencies. Explain effects and rollback before any action that could interrupt service. For OT, coordinate isolation and recovery with the process owner; a generic endpoint-isolation or shutdown action may remove a required control function. Maintain separate proposed and performed action records.

5. Verify recovery from a clean source, required rotations, restored controls and monitoring. Restarting a service does not establish that the cause was removed. Record recovery acceptance, residual exposure and a follow-up observation period; feed corrective actions back into preparation and governance.

6. Assess applicable notification and contractual obligations with the responsible owner using current official sources. For Switzerland, use [Swiss reporting triage](../swiss-reporting.md). Track the discovery time, decision and applicable deadline separately from incident occurrence; preparing a notification does not authorize sending it.

## Required evidence

Provide the timeline, confidence, evidence identifiers, collection limits, alternative explanations, completed actions and pending decisions. Separate containment recommendations from actions actually taken. Include the incident owner, recovery acceptance criteria and reporting applicability/decision without exposing private evidence in the report.

## Tools and limits

Use log analysis, cloud exports and disk images within the mandate. A diagnostic request alone does not authorize evidence deletion, reinstallation or access revocation.

## References

- [NIST incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final): 800-61 rev. 3.
- [FIRST TLP 2.0](https://www.first.org/tlp/): Preserve source-defined sharing restrictions.
- [Swiss OFCS reporting](https://www.bacs.admin.ch/fr/information-sur-lobligation-de-signaler): Verify scope and exemptions.
- [Swiss FDPIC breach guidance](https://www.edoeb.admin.ch/fr/guide-data-breach): Personal-data breach assessment.
- [MITRE ATT&CK](https://attack.mitre.org/): Cite technique and version.

For recent requirements or vulnerabilities, use the [research method](../../../cyber-audit/references/research-policy.md).

SP 800-61 rev. 3 was finalized on 2025-04-03 and supersedes rev. 2. Apply its CSF 2.0 integration: preparation through Govern/Identify/Protect, incident work through Detect/Respond/Recover, and improvement across the cycle. This procedure is not a claim of certification.
