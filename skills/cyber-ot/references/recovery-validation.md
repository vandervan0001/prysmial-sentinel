# OT recovery and change verification

Use this procedure when reviewing backups, updates, remote maintenance or incident recovery. Start with process constraints and the equipment version. NIST SP 800-82 rev. 3 treats OT safety, reliability and availability as operating constraints; an IT recovery sequence cannot be assumed suitable for a controller. [NIST OT guidance](https://csrc.nist.gov/pubs/sp/800/82/r3/final).

## Evidence by layer

| Layer | Evidence | Remaining limit |
|---|---|---|
| Backup exists | Identified program, parameters, firmware, licences and hashes | Existence does not establish restorability |
| Offline restore | Vendor tool opens the backup with dependencies resolved | Does not establish behavior on the installed controller |
| Laboratory restore | Identified bench restores configuration and test behavior | Simulator and hardware may differ from the process |
| Physical validation | Authorized test against the loaded version and observed process state | Applies to that operating window and tested conditions |

Record which state is persistent, volatile, recipe-controlled or owned by another device. Include certificates, trusted peers, engineering access and historian/supervision dependencies. Restore tests use a prepared bench; do not overwrite production to assess a backup.

Use [NIST SP 1339](https://csrc.nist.gov/pubs/sp/1339/final) (final June 2026) to complete the recovery inventory: program and logic files, I/O lists, HMI graphics, firmware, parameter sets, licence keys, exact engineering-tool versions, VM/OS images, vendor documentation and compatible replacement hardware. Keep key material restricted. Record backup time, last accepted change, retention, independent/offline copies, integrity checks, recovery sequence and realistic recovery-time dependencies. A PLC upload may omit source comments, HMI assets, drive parameters or licensed tools; state what is absent.

For a proposed change, compare intended values, encoded representation, transferred artifact and readback. Check units, signedness, byte/word order, scaling, bounds and invalid values where relevant to the protocol. A successful transfer only proves that the transfer completed. Define the process observation that establishes correct behavior.

Review remote maintenance through its whole lifecycle: approval, named identity, path opened, recorded access, expiry and removal. Test expiration on a laboratory path while preserving the operational fallback procedure. An account disabled in one directory may leave another credential or session active.

For a brokered or cellular maintenance path, trace the remote operator, identity service, cloud broker, gateway and allowed destination; include supplier tenancy boundaries and emergency access. Verify from exports or a bench whether expired access terminates existing sessions, whether the gateway allows only intended protocols/hosts, and what remains reachable after the broker or WAN fails. Document an isolation plan with the operator, including dependencies that must remain available. These checks apply the [NCSC connectivity principles](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity); they do not authorize disconnecting a running process.

For incident recovery, separate preserved evidence, containment, restoration and confirmation that the original cause has been removed. Record the operator responsible for process acceptance and the criteria for stopping. [NIST incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final).

The recovery result records tested hardware/firmware, restored artifact hashes, elapsed time, unresolved dependencies, readback and an agreed process observation. Mark an unperformed step as untested; do not convert “backup opens” or “controller runs” into a successful end-to-end recovery claim.

This is a Sentinel verification procedure. It neither supplies IEC 62443 requirement numbers nor replaces vendor instructions, safety engineering or process acceptance.
