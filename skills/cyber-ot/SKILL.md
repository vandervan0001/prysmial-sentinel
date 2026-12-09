---
name: cyber-ot
description: "Review OT/ICS architecture, captures and exports using protocol, firmware, vendor and IEC 62443 methods."
---

# Industrial OT and ICS security

Review OT/ICS architecture, captures and exports using protocol, firmware, vendor and IEC 62443 methods.

Read the [shared contract](../cyber-audit/references/engagement.md). Start from the available evidence and permissions already established in the session. Load the method that addresses the question.

## Methods

| Method | Use |
|---|---|
| [OT, ICS and control systems](references/modules/ot.md) | Review industrial architecture, controllers, supervision and maintenance access from documents or laboratory evidence. |
| [Firmware, IoT and embedded devices](references/modules/firmware.md) | Review firmware and IoT devices using supplied images, source code and laboratory interfaces. |

Read the [domain guide](references/domain.md) for tool selection and handoffs. Bundled third-party references do not authorize tool execution.

For restoration or maintenance access, use [recovery validation](references/recovery-validation.md). For equipment traffic or assurance requirements, use [protocol analysis](references/protocols.md) and [IEC 62443 applicability](references/iec62443.md). Start from supplied files and existing captures; an industrial device being reachable does not make a general network scan appropriate.

Report findings with the [evidence template](../cyber-audit/references/finding-template.md), separating verified coverage, hypotheses and untested checks.
