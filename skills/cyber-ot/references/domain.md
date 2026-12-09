# Industrial review by process and system boundary

OT covers the physical process, operating constraints, segmentation and equipment behavior. Select methods from the observed process, exports and network. A reachable controller still requires a test approach matched to its physical effects.

| Available input | Method |
|---|---|
| Architecture and maintenance access | [OT architecture](modules/ot.md) |
| Software image and update chain | [Firmware](modules/firmware.md) |
| Network capture or flow list | [Protocols and network analysis](protocols.md) |
| Model, part number, firmware and engineering tools | [Vendor checks](vendors.md) |
| Zone, supplier or integrator requirements | [IEC 62443 applicability](iec62443.md) |
| Backups, restoration, maintenance expiry or isolation | [Recovery and change verification](recovery-validation.md) |

Start with the consequences of an incorrect command, loss of supervision or interruption. Map owners, zones, flows, remote access, engineering workstations, backups and safety functions. An incomplete controller export cannot establish the process limits.

Query ICS techniques in the [local reference](../../cyber-core/references/domain.md), then select relevant [structured controls](../../cyber-core/references/controls.json). An ICS technique describes possible behavior; feasibility still depends on the equipment model.

ITI/ICS-Security-Tools provides leads. Check older utilities, captures and scripts for date, protocol, version, licence and behavior before reuse. Third-party PCAPs may contain real data; use authorized excerpts or synthetic captures. The library does not replay these captures or run their executables.

Report gaps by zone and equipment, with potential effect, offline evidence, compensating control and next measurement. Physical tests require a specific mandate, operating window, restorable backup and suitable stop procedure.

## Current guidance and its status

The baseline review on 2026-12-09 confirmed [NIST SP 800-82 rev. 3](https://csrc.nist.gov/pubs/sp/800/82/r3/final) as the final OT guide. [Revision 4](https://csrc.nist.gov/pubs/sp/800/82/r4/ipd), published 2026-09-21, is an initial public draft; its comment period has closed, which does not make it final. Track its expanded building automation, cloud/IIoT, asset management and CSF 2.0 coverage as developing guidance. Do not present draft text as an adopted contractual requirement.

[NIST SP 1339](https://csrc.nist.gov/pubs/sp/1339/final), final 2026-06-17, adds a practical OT backup reference. [NCSC secure connectivity principles](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity) provide design questions for remote access, monitored boundaries and an isolation plan. Keep the actual equipment/vendor constraints and the engagement's accepted standard edition in each recommendation.
