---
name: cyber-detection
description: "Write and verify Sigma, YARA and SIEM detections against defined telemetry, with positive and benign test cases."
---

# Detection engineering

Write and verify Sigma, YARA and SIEM detections against defined telemetry, with positive and benign test cases.

Read the [shared contract](../cyber-audit/references/engagement.md). Start from the available evidence and permissions already established in the session. Load the method that addresses the question.

## Methods

| Method | Use |
|---|---|
| [Detection and telemetry](references/modules/detection.md) | Review detection coverage and write Sigma, YARA or network rules using laboratory traces. |

Read the [domain guide](references/domain.md) for tool selection and handoffs. Bundled third-party references do not authorize tool execution.

Use [telemetry validation](references/telemetry-validation.md) before claiming coverage or interpreting a negative hunt. Report separately whether the rule parsed, matched stored fixtures, ran against collected data and delivered an alert. A source rule's `stable` status does not establish that it works in the local pipeline.

Report findings with the [evidence template](../cyber-audit/references/finding-template.md), separating verified coverage, hypotheses and untested checks.
