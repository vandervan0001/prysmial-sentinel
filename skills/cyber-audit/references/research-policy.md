# Updating references

The initial baseline is 8 September 2026. `sources.json` separates published standards, evolving documentation, repositories and research. Record access dates separately from publication dates. `upstream-lock.json` identifies the bundled third-party file contents.

The 9 December update adds a semantic `reviewed_at` and `review_scope` only for sources actually inspected in that review. Historical entries are retained as historical. A GitHub HEAD, a released tag and a search-engine snippet can describe different revisions; inspect the pinned files and publication status before changing a recommendation. An initial public draft does not become final when its comment period ends.

At the start of an audit, check vendor advisories for the deployed versions, then OSV/GHSA, KEV and applicable standard errata. For API and CLI options, read the installed version's help before adapting a command. Library examples do not pin the target software version.

For AI research, compare a specification with a reproducible evaluation. Record model, version, budget, dataset, attacks, benign tasks, metrics, costs and limitations. Benchmark scores do not establish the product's protection rate. Keep preprints identified as research.

Before importing a repository, review owner, activity, relevant history, licence, dependencies and installation scripts. Pin a full commit, preserve licence and attribution, read the diff and run relevant tests in an isolated directory. GitHub stars do not establish quality. Do not use `curl | sh` or automatically update target code or imported resources.

`scripts/check_sources.py` checks links and records HTTP status on request. It does not assess scientific validity or update third-party files. Mark a `403` or timeout as unverified access for that check.

For a network-free maintenance report, use `scripts/check_sources.py --offline --out /private/path/new-review-status.json`. Select specific sources with repeated `--id`. `--as-of YYYY-MM-DD` supports dated analysis. The internal review windows are 30 days for drafts/tools/repositories, 60 for evolving documentation and 180 for stable standards/research, with per-source `refresh_days` overrides. A window is a maintenance convention, not evidence of currency. Missing review scope, invalid/future dates and older unreviewed sources remain visible; the command never rewrites their dates.
