# OpenSpec for Hermes

[![CI](https://github.com/TheSmuks/openspec-hermes/actions/workflows/ci.yml/badge.svg)](https://github.com/TheSmuks/openspec-hermes/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenSpec](https://img.shields.io/badge/OpenSpec-full%20workflow-blue)](https://github.com/Fission-AI/openspec)
[![Hermes Agent](https://img.shields.io/badge/Hermes-skills-purple)](https://hermes-agent.nousresearch.com/docs)

Use [Fission-AI/OpenSpec](https://github.com/Fission-AI/openspec) from Hermes Agent without manually running every `/opsx:*` step.

This repo packages the complete OpenSpec workflow as native Hermes skills, including one-shot skills for the recommended default paths.

## Install in one command

Bash, Git Bash, macOS, Linux, WSL:

```bash
curl -fsSL https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.sh | bash
```

PowerShell:

```powershell
iwr https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.ps1 -UseB | iex
```

By default the installer also installs `@fission-ai/openspec` if missing. To only install Hermes skills:

```bash
curl -fsSL https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.sh | WITH_OPENSPEC=0 bash
```

```powershell
$env:WITH_OPENSPEC="0"; iwr https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.ps1 -UseB | iex
```

Install and initialize the current project:

```bash
curl -fsSL https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.sh | BOOTSTRAP_PROJECT="$PWD" bash
```

The installer copies skills into `$HERMES_HOME/skills/openspec/<skill-name>/SKILL.md`. If `HERMES_HOME` is not set, it uses `~/.hermes`.

## Recommended single-skill workflows

Use these when you want Hermes to drive the whole path:

| Skill | Runs | Best for |
| --- | --- | --- |
| `openspec-quick-path` | propose -> apply -> verify -> archive when safe | Normal feature/bug work from an idea |
| `openspec-expanded-path` | new -> ff -> apply -> verify -> archive when safe | Users who prefer explicit scaffold semantics |
| `openspec-ship-change` | detect current state -> finish planning -> apply -> verify -> archive when safe | Existing or interrupted changes |

Example:

```bash
hermes -s openspec-quick-path chat -q "Use OpenSpec to add dark mode"
```

Inside an interactive Hermes session:

```text
/skill openspec-quick-path
Add dark mode with persisted system preference support
```

## Individual workflow skills

Use these when you want manual review between stages:

| OpenSpec command | Hermes skill |
| --- | --- |
| `/opsx:explore` | `openspec-explore` |
| `/opsx:propose` | `openspec-propose` |
| `/opsx:new` | `openspec-new-change` |
| `/opsx:continue` | `openspec-continue-change` |
| `/opsx:ff` | `openspec-ff-change` |
| `/opsx:apply` | `openspec-apply-change` |
| `/opsx:verify` | `openspec-verify-change` |
| `/opsx:sync` | `openspec-sync-specs` |
| `/opsx:archive` | `openspec-archive-change` |
| `/opsx:bulk-archive` | `openspec-bulk-archive-change` |
| `/opsx:onboard` | `openspec-onboard` |

Companion skills:

| Skill | Covers |
| --- | --- |
| `openspec` | Overview and command map |
| `openspec-cli` | Setup, init, update, browsing, validation, workspaces, context stores, initiatives, completions |
| `openspec-customize` | Project config, rules, custom schemas, templates |

## Bootstrap a project manually

From any project root:

```bash
openspec init --tools none
```

`--tools none` is recommended for Hermes-only use because this repo supplies Hermes skills directly. If you also use Claude, Cursor, Codex, or other assistants, use OpenSpec's normal tool generation separately.

## Why this is not just basic functionality

The integration includes every current OpenSpec surface documented in the upstream repo:

- All 11 workflow actions
- Single-skill automation for the recommended default paths
- JSON-first CLI inspection and validation flows
- Official artifact dependency graph via `openspec status` and `openspec instructions`
- Sync/archive behavior and bulk archive conflict handling
- Project config context and per-artifact rules
- Custom schemas, templates, schema validation, and schema precedence
- Workspaces, context stores, initiatives, and workspace-local update guidance
- Shell completion and feedback commands
- One-command curl/bash and PowerShell installers

## Hermes skill publishing

This repo is a Hermes-compatible skill tap. Users can add it with:

```bash
hermes skills tap add TheSmuks/openspec-hermes
```

Then inspect or install individual skills, for example:

```bash
hermes skills inspect skills-sh/TheSmuks/openspec-hermes/openspec/openspec-quick-path
hermes skills install skills-sh/TheSmuks/openspec-hermes/openspec/openspec-quick-path --yes
```

Direct URL install also works:

```bash
hermes skills install https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/skills/openspec/openspec-quick-path/SKILL.md --yes
```

See [docs/hermes-compliance.md](docs/hermes-compliance.md) for the full compliance checklist and publishing notes.

## Keep in sync with upstream OpenSpec

```bash
npm install -g @fission-ai/openspec@latest
python tests/test_repo.py
```

If upstream adds workflows, update `skills/openspec/*` and `docs/command-map.md`.

## License

MIT
