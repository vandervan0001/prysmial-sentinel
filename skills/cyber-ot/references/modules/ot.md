# OT, ICS and control systems

## Procedure

1. Establish physical consequences, fallback modes, acceptable interruption and availability dependencies from the supplied context. Distinguish control, supervision and safety functions. Identify the process owner and whether the target is a live controller, spare, simulator or offline export; do not infer this from an IP address.

2. Trace maintenance access, engineering workstations, backups, vendor accounts and IT/OT transfers. Include cloud relays, cellular routers and building-management connections when present. Review zones, permitted flows, session expiry and ways to observe their use. Establish how operation continues if a remote-access service is unavailable or deliberately isolated.

3. Review controller/HMI exports and communication settings: remote writes, passwords, critical commands, readback, versioning and restoration. Do not load a change into equipment merely to verify it.

4. Use existing captures and simulators for industrial protocols. Assess authenticity, replay, limits and command consistency on a bench disconnected from the process.

5. Prepare physical intervention only with an operating window, operator, restorable backup, monitoring and suitable stop procedure. Check the actual tool behavior, target list, rates and protocol against vendor-supported methods and an offline test. A tool labeled passive may still send traffic to the controller. Broadcast discovery and read requests can affect fragile devices; do not use them as a default inventory step. Isolation, power cycling and restarting also require process-specific impact assessment.

6. Use the [targeted verification cases](../recovery-validation.md) when this surface is present. Select cases for the actual architecture and record the observed limits.

## Required evidence

Provide access paths, documented gaps, potential process effects and required follow-up checks. Identify whether evidence comes from an offline export, simulator or physical equipment. Record inventory and capture blind spots, remote-access dependencies and the operator's restoration/acceptance criteria.

## Tools and limits

Use PCAP analysis, vendor documentation and NIST SP 800-82 rev. 3. Active scans, restarts, register writes and controller load tests are outside the default review.

## References

- [NIST OT security](https://csrc.nist.gov/pubs/sp/800/82/r3/final): 800-82 rev. 3.
- [NIST OT revision 4](https://csrc.nist.gov/pubs/sp/800/82/r4/ipd): Initial public draft, 2026-09-21; not a final requirement.
- [NIST OT backup guidance](https://csrc.nist.gov/pubs/sp/1339/final): SP 1339, final June 2026.
- [NCSC OT connectivity](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity): Boundary, access, monitoring and isolation design.
- [MITRE ATT&CK](https://attack.mitre.org/): Cite technique and version.
- [NIST incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final): 800-61 rev. 3.

For recent requirements or vulnerabilities, use the [research method](../../../cyber-audit/references/research-policy.md).
