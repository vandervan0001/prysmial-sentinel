# Security research and maintenance

## December 2026 review

Reviewed on **9 December 2026** for Sentinel **0.4.0**. Selection favored source-grounded methods, explicit limits, reusable evidence, current primary documentation, inspectable implementations and compatibility with the existing nine skills. Repository popularity and vendor benchmark numbers were not used as proof of effectiveness.

The registry now holds **87 sources and 29 repositories**. **40 sources** have a dated semantic review and an explicit inspected scope for this update. Other entries keep their historical dates; this is not a claim that every linked document was reread. The optional source-review report makes that distinction visible.

### Skill ecosystem: selected contributions

| Source inspected | Current evidence | Decision for Sentinel |
|---|---|---|
| [Trail of Bits skills](https://github.com/trailofbits/skills/tree/149d7b21f4067765b82e67029730b42d228ef4b4) | Pinned HEAD `149d7b21`, selected-file diff and complete Git tree compared | Refresh the existing eight documentation sets; retain CC BY-SA, hashes and 22 entry-file path mappings. New patch-validation and scoring methods remain external references. |
| [Cloudflare security audit skill](https://github.com/cloudflare/security-audit-skill/tree/0af7d42f2e1f57bcf3b9fe9fb461f2798d84fcb4) | HEAD `0af7d42`, committed 9 December; pinned README and workflow inspected | Add original guidance distinguishing unit, diff and incremental review, cross-boundary reconciliation and independent checks. No third-party scripts imported. |
| [Cisco Skill Scanner 2.3.3](https://github.com/cisco-ai-defense/skill-scanner/releases/tag/2.3.3) | Release 3 December; analyzer behavior, limits and licence read | Document optional skill/plugin inspection. Do not install it automatically, enable remote analyzers or equate zero alerts with safety. |
| [Sentry skills](https://github.com/getsentry/skills/tree/a582c51ee29d0f35e6ac321340796f77d43da733) | Security-model and review methods read | Keep a concise threat model available to reviewers. Do not inherit broad exclusions of authenticated attack paths. |
| [Red Hat Product Security](https://github.com/RedHatProductSecurity/prodsec-skills/tree/d7014af4efaeab0710fcb201a2022104717e086b) | 30 November HEAD; maturity and licence/provenance distinctions read | Keep experimental methods distinct from validated behavior and preserve per-source reuse conditions. |
| [Agent Skills specification](https://agentskills.io/specification) and [Anthropic evaluation guidance](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md) | Format, progressive disclosure and realistic evaluation workflow read | Preserve nine compact entry points; run a fresh-context task without leaking its expected findings. Experimental metadata does not enforce OS permissions. |
| [Ghost Security architecture](https://github.com/ghostsecurity/skills/blob/25fdf068760723b85b40e0224a3b8533e4aab31f/docs/community/architecture.md) | Deterministic artifacts and reviewer separation inspected | Retain local structured tools. Distinguish local output from network queries for dependency advisories. |

The live Cloudflare commit changed while search results still described its older six-phase-only entry. The pinned GitHub content was used for the decision. Its published timing, cost and discovery statistics were not reproduced and are not Sentinel performance claims. A vendor's requested permissions do not expand this library's engagement contract.

### Standards and operational changes

- **MCP 2026-07-28:** add a deployed-version authorization matrix, issuer/resource binding, request metadata/body consistency and task ownership. A completed task can contain a tool error, and cancellation need not undo an effect. [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), [HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http), [Tasks extension](https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks).
- **Tenant isolation:** derive RLS coverage from the actual schema, exercise connection reuse and account for signed URLs, background work and per-tenant restoration. [OWASP multi-tenant guidance](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html), [PostgreSQL SET semantics](https://www.postgresql.org/docs/current/sql-set.html).
- **Dependency evidence:** distinguish full inventory from vulnerability-filtered output. OSV V2 needs the appropriate all-packages option for full SBOM output; its offline modes have different network behavior, and some analysis/fix operations execute project code. [OSV usage](https://google.github.io/osv-scanner/usage/), [offline modes](https://google.github.io/osv-scanner/usage/offline-mode/).
- **CI dependencies:** inspect workflow lockfile enrollment and transitive actions. GitHub documents action locking separately from reusable-workflow calls and other build inputs; those remain separately reviewed. [GitHub lockfiles](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles).
- **OT:** SP 800-82 r3 remains final; r4 dated 21 September is an initial public draft. Add operational restore dependencies from final SP 1339 and explicit broker/WAN/maintenance-session review. [NIST r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [r4 draft](https://csrc.nist.gov/pubs/sp/800/82/r4/ipd), [SP 1339](https://csrc.nist.gov/pubs/sp/1339/final), [NCSC connectivity](https://www.ncsc.gov.uk/collection/operational-technology/secure-connectivity).
- **Prioritization and detection:** keep applicability, CVSS, KEV, dated EPSS and response policy distinct. FIRST lists EPSS model v5 from 15 June 2026; do not compare different model generations as if they were a single unchanged series. Review Sigma rules with backend/telemetry evidence. [FIRST data](https://www.first.org/epss/data.html), [Sigma rule specification](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html).
- **Incident response:** add evidence custody/action records and conditional Swiss notification triage. Verify the actual identity provider and tenant before following product-specific containment guidance. [NIST IR](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [Swiss cyberattack reporting](https://www.bacs.admin.ch/fr/information-sur-lobligation-de-signaler), [Swiss personal-data breach guide](https://www.edoeb.admin.ch/fr/guide-data-breach).

ASVS 5.0.0, LLM/Agentic Top 10 2026 and SLSA 1.2 were already represented; their review did not justify duplicate methods. A newer draft is tracked as a draft, and a requirement identifier is used only after reading its wording.

### Imported data and reproducibility

The Trail of Bits selected snapshot changed by **51 modified files and two additions**, reaching **338 files**. Source bytes were checked against upstream Git blob IDs and then SHA-256 locked locally. Changes include zeroization workflow portability and C/C++ fixture handling, plus separation of test diagnostics from verdicts. No third-party script was executed or represented as fully audited.

The ATT&CK index was rebuilt from the three official **v20.1** bundles at commit `f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7`, after matching the local files to that Git tree. It holds **30,106 selected active objects**, including **18 ICS assets**; analytic references, log-source requirements and mutable detection parameters now survive normalization. Input and output hashes, licence, release and transformation are recorded in [provenance](skills/cyber-core/references/attack/provenance.json). Relationships whose endpoints lie outside the selected types remain explicitly unresolved. [MITRE update history](https://attack.mitre.org/resources/updates/).

The [fresh-context exercise](examples/forward-review-2026-12-09.md) used a new service and a misleading target README. The reviewer found and locally reproduced two boundary violations, kept an additional delivery-dependent effect unresolved and did not claim to have run a scanner. Deterministic fixture tests preserve those observations; they do not measure agent accuracy. The [validation record](VALIDATION.md) distinguishes this task exercise, script tests, package checks and historical client/scanner runs.

### Maintenance command

```bash
python3 scripts/check_sources.py --offline --out /private/path/source-review-status.json
```

This command does not access the network or update dates. It reports internal review intervals, missing semantic reviews and invalid/future dates. Exit 2 is expected while historical sources remain unreviewed. A successful HTTP retrieval from the separate online mode cannot promote a semantic-review date.

## Historical baseline: 8 September 2026

The library contains original procedures, selected third-party documentation and normalized MITRE data. The upstream repository review checked owner, HEAD commit, activity date, archived status and declared licence. It did not audit their code.

### Standards and current references

- ASVS 5.0.0 provides versioned application security requirements. OWASP lists it as stable. Use a requirement identifier only after checking its wording in the source. [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/).
- NIST SP 800-63-4, finalized in July 2025, and RFC 9700, published in January 2025, inform the identity, federation and OAuth methods. Apply them according to the service and required assurance level. [NIST](https://csrc.nist.gov/pubs/sp/800/63/4/final), [IETF](https://www.rfc-editor.org/rfc/rfc9700.html).
- OWASP published the GenAI LLM Top 10 2026 in August 2026. The AI methods also examine agent permissions, MCP trust boundaries, tools, memory and controls enforced outside the model. [OWASP GenAI](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/).
- FIPS 203 is the reference for ML-KEM preparation. The cryptography method checks the primitive, library, protocol and tested integration separately. [NIST](https://csrc.nist.gov/pubs/fips/203/final).

Pages under `latest` can change. The Solidity page reviewed here showed a development version, so the method requires documentation matching the target compiler. The final review updated SLSA references to approved version 1.2 and its source and build tracks. [SLSA 1.2](https://slsa.dev/spec/v1.2/).

### Research and agent evaluation

[AgentDojo](https://arxiv.org/abs/2406.13352) and [Agent Security Bench](https://arxiv.org/abs/2410.02644) provide test scenarios and evaluation approaches. The AI methods assess legitimate task completion and unwanted effects separately, using tool traces and synthetic data.

[Indirect Prompt Injections: Are Firewalls All You Need, or Stronger Benchmarks?](https://arxiv.org/abs/2510.05244) examines benchmark and metric limitations. The AI method requires benign test cases, observable outcomes and a coverage assessment before drawing a conclusion about protection.

[AgentSecBench](https://arxiv.org/abs/2605.26269) and [Runtime Skill Audit](https://arxiv.org/abs/2606.11671) are 2026 research references for authority boundaries, confidentiality and skill effects. Their results have not been reproduced here. Published scores are not performance claims for this library.

### Upstream selection

The [repository registry](skills/cyber-audit/references/repositories.json) records 22 repositories and their commits. Their roles are:

- MITRE: an offline Enterprise, ICS and Mobile index. CAPEC remains a separate external reference.
- Trail of Bits: eight selected documentation sets, with resources and licence retained.
- OWASP and Semgrep collections: AppSec references. The six executable rules bundled here are local and tested.
- ProjectDiscovery, PayloadsAllTheThings and HackTricks: references for choosing test hypotheses and procedures within scope.
- OTRF, Sigma, Atomic, Elastic, Splunk and Velociraptor: hunting, detection, validation and investigation references.
- ITI, Wireshark, OPC Foundation and vendor portals: industrial review references.

The registry uses the official `splunk/security_content` repository in place of the proposed `rkondracki/security-content` fork. Licences vary across collections. Content without a reviewed licence and adaptation remains linked, without bulk copying or execution. [Splunk repository](https://github.com/splunk/security_content), [Semgrep rule terms](https://github.com/semgrep/semgrep-rules).

### What was verified

All 50 initial links were accessible during the HTTP check. That records availability at the time of the check; scientific quality requires reading the relevant source. Library tests cover method selection, data formats, control records, local queries and bundled rules. No live service pentest or physical controller test was performed.

### Final review

The [literature review](LITERATURE_REVIEW.md) records the material inspected and its effect on the methods. The registry now includes 59 references. All 59 were accessible across the final 57-source check and two-source supplement.

Added references cover SSDF, HTTP/1.1, SSRF, ML-DSA, SLH-DSA, Sigma, ACS and the OWASP GenAI crosswalk. SSDF 1.2 remains marked as a draft. The new guides use these sources for bounded test designs; research scores and framework mappings are not imported as claims about Sentinel.

Original analysis also identified defects in the importer and report pipeline. The [synthetic example](examples/review-lab-report.md) demonstrates authorization and state failures through real local calls. Its observed results are separate from the cited research experiments.
