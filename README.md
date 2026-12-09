# Prysmial Sentinel

Prysmial Sentinel is a cybersecurity skill library for reviewing software, infrastructure and industrial systems in Codex and Claude Code. It covers code review, pentesting, detection, threat hunting and incident response, with a shared format for evidence and findings.

Created by [vandervan](https://github.com/vandervan0001), as part of [Prysmial](https://prysmial.com).

The library contains nine skills: one audit coordinator and eight domains. They provide 36 specialist methods and 58 searchable controls. Local tools handle project inventory, audit planning, a limited Semgrep scan and scanner report imports. The methods guide the rest of the review.

Targeted guides provide test cases for authorization across jobs and caches, parser boundaries, agent permissions, MCP authorization, release provenance, cryptographic migration, telemetry and OT recovery. A [reproducible review example](examples/review-lab-report.md) shows three defects that the bundled scanner patterns do not detect.

## December 2026 update — 0.4.0

- Focused, full, diff and incremental [review workflows](skills/cyber-audit/references/review-workflow.md), with cross-boundary checks and traceable independent verification.
- Optional assessment gates for independent reviewers and local evidence SHA-256 checks, while preserving existing assessment records.
- ATT&CK **20.1**: 30,106 indexed objects across Enterprise, ICS and Mobile; ICS assets and analytic/log-source context retained.
- Updated selected Trail of Bits material: **338 pinned files**, licence and path mappings preserved.
- Detailed MCP authorization and asynchronous-task cases; tenant/RLS lifecycle, OSV inventory and CI dependency verification.
- OT backup and remote-maintenance checks, incident evidence handling, conditional Swiss reporting guidance and dated vulnerability prioritization.
- **87 source references**, including 40 with a dated semantic review for this update, plus an offline review-date report. Older sources retain their historical dates.

The [research review](RESEARCH.md#december-2026-review) explains the selected approaches, exact upstream commits and limits. A [fresh-context exercise](examples/forward-review-2026-12-09.md) records the new skill's behavior against a synthetic service and a misleading target README.

## Install and start

Use Python 3.10 or later for the library's local tools. Both clients use the same nine skills, including their references and scripts.

### Claude Code

Install [Claude Code](https://code.claude.com/docs/en/overview) and sign in if you have not already. Open a terminal in the project you want to review, then start the client:

```bash
claude
```

Run these two commands **inside Claude Code**, one at a time:

```text
/plugin marketplace add vandervan0001/prysmial-sentinel
/plugin install prysmial-sentinel@prysmial-sentinel
```

Choose **user** scope to use the nine skills across your projects, or **project** scope to share the plugin setting with collaborators in the current repository. Follow the client's reload instructions or start a new Claude Code session.

Run `/plugin` and check that `prysmial-sentinel` appears as enabled in the Installed tab. Then start an audit in the project to review:

```text
/prysmial-sentinel:cyber-audit Review this project in depth. Start with the repository and local tests. Report confirmed findings, supporting evidence and checks that still require the running application.
```

To use a domain directly, replace `cyber-audit` with its name, for example `/prysmial-sentinel:cyber-ot`. The plugin includes all nine skills; you do not need to copy them individually into `.claude/skills`.

For an existing installation, run these commands **in your terminal**, outside Claude Code:

```bash
claude plugin marketplace update prysmial-sentinel
claude plugin update prysmial-sentinel@prysmial-sentinel
```

Then follow the client's reload instructions or start a new session. See [client setup](PLATFORMS.md#claude-code) for installation from the terminal and local plugin loading. These instructions are for Claude Code; uploading this repository to the Claude web chat does not install the plugin. Installation and update commands follow the [Claude Code documentation](https://code.claude.com/docs/en/plugins/install).

### Codex

Clone the repository, preview the installation and apply it:

```bash
git clone https://github.com/vandervan0001/prysmial-sentinel.git
cd prysmial-sentinel
python3 scripts/install.py
python3 scripts/install.py --apply
```

A ZIP and SHA-256 checksum are also available in the [GitHub releases](https://github.com/vandervan0001/prysmial-sentinel/releases).

The installer links the nine skills into the Codex skills directory. It refuses conflicting paths and preserves existing skills. Keep this repository in place; if you move it, recreate the links. Codex may need a new task or a skill reload to discover them.

Start the review with:

```text
$cyber-audit Review this project in depth. Start with the repository and local tests. Report confirmed findings, supporting evidence and checks that still require the running application.
```

You can also call a domain directly:

```text
$cyber-ot Review this architecture and these Siemens exports. Check S7 access, maintenance access, backups and segmentation.

$cyber-hunting Test this hypothesis against the supplied logs. Include a known event to check collection coverage and explain any gaps.
```

## Choose a domain

| Skill | Scope |
|---|---|
| [cyber-audit](skills/cyber-audit/SKILL.md) | Inventory the project, select methods and consolidate findings and coverage |
| [cyber-core](skills/cyber-core/SKILL.md) | Threat models, MITRE references, controls, research and evidence assessment |
| [cyber-pentest](skills/cyber-pentest/SKILL.md) | Attack surface, networks, Windows/AD, Linux and authorized active tests |
| [cyber-appsec](skills/cyber-appsec/SKILL.md) | Code, APIs, identity, cloud, CI/CD, AI/MCP/RAG, mobile, desktop, native code and cryptography |
| [cyber-detection](skills/cyber-detection/SKILL.md) | Sigma, YARA, Elastic/Splunk, telemetry and rule tests |
| [cyber-hunting](skills/cyber-hunting/SKILL.md) | Hypotheses, log queries, investigative pivots and alternative explanations |
| [cyber-purple-team](skills/cyber-purple-team/SKILL.md) | Controlled tests from observed behavior through to alert delivery |
| [cyber-dfir](skills/cyber-dfir/SKILL.md) | Endpoint evidence, suspicious files, timelines and incident response |
| [cyber-ot](skills/cyber-ot/SKILL.md) | OT/ICS architecture, protocols, firmware, vendor guidance and IEC 62443 applicability |

The [catalogue](CATALOG.md) lists each method. The [architecture](ARCHITECTURE.md) defines domain responsibilities and handoffs.

The OT domain includes Modbus, S7, PROFINET, EtherNet/IP/CIP and OPC UA, plus Siemens, Rockwell, Schneider and Omron checks. Reviews start from architecture, exports, captures and simulators. Physical tests require preparation for the specific equipment and process.

## Included tools

- Local inventory and audit plans, with file limits and exclusions recorded.
- Semgrep scans on a temporary file copy, using six bundled rules with positive and negative test cases.
- Semgrep, SARIF 2.1.0, Gitleaks and Trivy imports, with sanitized JSON and Markdown reports.
- Offline searches across MITRE ATT&CK Enterprise, ICS and Mobile, and controls filtered by domain or protocol.
- Checks for catalogue consistency, local links, skill metadata and imported file integrity.
- Assessment validation that requires supporting evidence for reviewed finding and coverage statuses.
- Optional independent-review gates and bounded local byte verification, with no evidence download or execution.
- Offline source-review status that distinguishes semantic review from a reachable URL.
- Versioned release archives with complete file manifests and verification without extraction.

See the [commands and limits](skills/cyber-audit/references/tooling.md). Semgrep must already be installed to run a scan. Other tools mentioned in the methods need to be selected, installed and checked for the project. Imported findings remain candidates until their cause and impact are verified.

## Validation

The December update passes the local tool and fixture tests, package verification and source-integrity checks. It also received an independent code review and a fresh-context agent exercise. The earlier Semgrep execution and native Claude installation checks remain historical; those clients were not available to rerun here. See the [validation record](VALIDATION.md) for exact results, dates and limits. These checks do not establish coverage across every stack or live client system.

Technical references and review history are kept in the [research notes](RESEARCH.md). [Third-party notices](THIRD_PARTY_NOTICES.md) cover bundled documentation and data.

## Creator and Prysmial

[vandervan](https://github.com/vandervan0001) created Prysmial Sentinel to organize security review methods, local tooling and evidence requirements in one repository.

[Prysmial](https://prysmial.com) builds business software and process automation, including CRMs, applications, portals and AI integrations. For project work or collaboration, contact [vandervan on LinkedIn](https://www.linkedin.com/in/tai-van/).

See [project credits](CREDITS.md) for authorship. To reference Sentinel in an article, workshop or audit, use the [citation metadata](CITATION.cff) and identify the version you used.

## Maintain the library

Edit a method in its domain, then regenerate the control catalogue and run the checks:

```bash
python3 scripts/compile_controls.py
python3 -m unittest discover -s tests -v
python3 scripts/test_rules.py
python3 scripts/validate_library.py
```

Keep raw audit evidence in a private output directory. Record untested areas in each report, including checks that require a deployed service, authenticated session or physical device.

See [contribution guidance](CONTRIBUTING.md) for method and release changes, and [SECURITY.md](SECURITY.md) for vulnerability reports and tool boundaries.
