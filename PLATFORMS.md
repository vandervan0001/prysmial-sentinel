# Codex and Claude Code

Both clients use the same nine `SKILL.md` entry points, reference files and Python tools. The skill instructions identify absolute library and target paths before running commands. Client permissions and available tools still determine which checks can run.

| Client | Distribution | Audit command |
|---|---|---|
| Codex | `python3 scripts/install.py --apply` from the clone | `$cyber-audit` |
| Claude Code | Plugin marketplace or local plugin directory | `/prysmial-sentinel:cyber-audit` |

## Codex

Run `python3 scripts/install.py` to preview the links, then add `--apply`. The installer uses `$CODEX_HOME/skills`, or `~/.codex/skills` when unset. An explicit `--dest` selects another skills directory. Existing conflicting files are never overwritten. Keep the source clone in place.

## Claude Code

In Claude Code, add the repository and install the plugin:

```text
/plugin marketplace add vandervan0001/prysmial-sentinel
/plugin install prysmial-sentinel@prysmial-sentinel
```

Follow the client's installation summary to reload plugins or start a new session. In the project to review:

```text
/prysmial-sentinel:cyber-audit Review this project. Start with local files and tests. Report confirmed findings, evidence and untested areas.
```

Alternatively, install from your terminal without starting a session:

```bash
claude plugin marketplace add vandervan0001/prysmial-sentinel
claude plugin install prysmial-sentinel@prysmial-sentinel --scope user
```

The `user` scope makes the skills available across your projects. Use `--scope project` to record the plugin setting for collaborators in the current repository, or `--scope local` for your use in that repository only. Each collaborator still needs Claude Code and access to the marketplace.

To check discovery, run `/plugin` in Claude Code and find the enabled plugin in the Installed tab. Type `/prysmial-sentinel:` to see its commands.

For a local checkout, start Claude Code from the target project with:

```bash
claude --plugin-dir /absolute/path/prysmial-sentinel
```

The plugin packages the whole library so links between domains, scripts and examples stay inside its directory. Domain commands use the same namespace, for example `/prysmial-sentinel:cyber-ot`. Codex UI metadata in `agents/openai.yaml` belongs to Codex; Claude discovers the shared skills through its plugin layout.

To update an installed copy, run these commands in your terminal:

```bash
claude plugin marketplace update prysmial-sentinel
claude plugin update prysmial-sentinel@prysmial-sentinel
```

Then follow the client's reload instructions or start a new session. For a local checkout loaded with `--plugin-dir`, update the checkout with `git pull --ff-only` and restart Claude Code with the same flag. Repository maintainers must keep the plugin version aligned with `VERSION` when releasing.

The integration uses Claude Code's documented [skill format](https://code.claude.com/docs/en/skills), [plugin layout](https://code.claude.com/docs/en/plugins-reference) and [marketplace installation](https://code.claude.com/docs/en/plugin-marketplaces). It targets Claude Code. Uploading this multi-skill repository to Claude's web interface is not a supported installation route.
