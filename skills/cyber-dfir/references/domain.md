# Endpoint evidence and suspicious artifacts

DFIR covers preservation, targeted collection, analysis and timelines. Start from hunting or detection signals and establish the facts needed for containment.

## Collection

Define the question before selecting an artifact: connection, process, persistence, file, browser, memory or configuration history. Record platform, location, volatility, required permissions and limits. Avoid full collection when a specific artifact answers the question.

For [Velociraptor](https://github.com/Velocidex/velociraptor), select the artifact definition and version, parameters, VQL sources, permissions and preconditions. Read the called functions; some artifacts execute commands or transfer files. A `Windows` or `Linux` prefix does not guarantee read-only behavior. Estimate expected output and volume before endpoint deployment.

Preserve hash, source, collection identifier, time and timezone. Keep the original separate from transformed copies. Check whether system, event and ingestion timestamps describe the same occurrence.

Use the [evidence handling record](evidence-handling.md) for custody, access restrictions, transformations and the action log. An artifact digest supports integrity comparison; it does not establish that its producer was trustworthy or that the file was authentic at acquisition.

## Identity and SaaS incidents

Confirm the actual tenant, identity provider and affected account before selecting cloud-specific logs or response actions. A domain name in an alert does not establish which service hosts its mail or identity. Correlate sign-ins, MFA/recovery changes, token/session activity, delegated application grants, privileged role changes, mailbox routing and API access where those surfaces exist. Record export scope, retention, pagination and denied permissions so an empty result is not interpreted as absence of activity.

Map containment to the credential type and platform: a password reset, session invalidation, application-grant removal and service-account key rotation have different effects. Identify dependent workloads and preserve necessary records before an authorized change. Reuse the user's established mandate; ask only for a missing permission or decision that blocks a concrete action.

## Suspicious files

Start with hash, actual type, structure, signature, imports and metadata. Extract in an isolated environment with resource limits. For documents, inspect links, macros and embedded content without opening the application that could execute them.

YARA and antivirus results need context. Distinguish family identification, similarity, capability and observed behavior. If dynamic analysis is necessary and authorized, use a disposable laboratory without credentials or client network access, with monitoring and controlled outbound access.

Public sandbox submission requires permission to share the artifact. Report facts, indicators, confidence and proposed actions. Static analysis does not establish every runtime behavior.

The [incident response method](modules/incident.md) covers timelines, containment and recovery. Send rule corrections to `cyber-detection` with the corpus and control cases.

For Swiss engagements, use [reporting triage](swiss-reporting.md) to separate critical-infrastructure notification, personal-data breaches and contractual duties. Deliver only within the established authorization for recipients and content; otherwise prepare a draft for the responsible owner.
