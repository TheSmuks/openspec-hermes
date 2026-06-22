# OpenSpec for Hermes

Hermes integration for [Fission-AI/OpenSpec](https://github.com/Fission-AI/openspec).

This repo makes OpenSpec easy to use from Hermes Agent by packaging the full OpenSpec workflow as native Hermes skills. It covers the core workflow, expanded workflow, CLI management, validation, customization, workspaces, context stores, and initiatives.

## What is included

OpenSpec workflows:

- `openspec-explore` for `/opsx:explore`
- `openspec-propose` for `/opsx:propose`
- `openspec-new-change` for `/opsx:new`
- `openspec-continue-change` for `/opsx:continue`
- `openspec-ff-change` for `/opsx:ff`
- `openspec-apply-change` for `/opsx:apply`
- `openspec-verify-change` for `/opsx:verify`
- `openspec-sync-specs` for `/opsx:sync`
- `openspec-archive-change` for `/opsx:archive`
- `openspec-bulk-archive-change` for `/opsx:bulk-archive`
- `openspec-onboard` for `/opsx:onboard`

Companion skills:

- `openspec` overview and command map
- `openspec-cli` setup, init, update, browsing, validation, workspaces, context stores, initiatives, completions
- `openspec-customize` project config, rules, custom schemas, templates

## Requirements

- Hermes Agent installed
- Node.js 20.19.0 or newer
- OpenSpec CLI: `npm install -g @fission-ai/openspec@latest`
- Python 3.9+ only for the installer and tests in this repo

## Install

```bash
git clone https://github.com/TheSmuks/openspec-hermes.git
cd openspec-hermes
python scripts/install.py --with-openspec
```

The installer copies skills into `$HERMES_HOME/skills/openspec/<skill-name>/SKILL.md`. If `HERMES_HOME` is not set, it uses `~/.hermes`.

## Bootstrap a project

From any project root:

```bash
openspec init --tools none
```

`--tools none` is recommended for Hermes-only use because this repo supplies Hermes skills directly. If you also use Claude, Cursor, Codex, or other assistants, use OpenSpec's normal tool generation separately.

## Use from Hermes

```bash
hermes -s openspec-propose chat -q "Use OpenSpec to propose add-dark-mode"
hermes -s openspec-apply-change chat -q "Apply the add-dark-mode OpenSpec change"
hermes -s openspec-verify-change chat -q "Verify add-dark-mode"
```

Inside an interactive Hermes session, use `/skill <name>` to load one of the skills, then tell Hermes what to do.

## Recommended full workflow

Quick path:

```text
openspec-propose -> review artifacts -> openspec-apply-change -> openspec-verify-change -> openspec-archive-change
```

Expanded path:

```text
openspec-new-change -> openspec-continue-change repeated, or openspec-ff-change -> openspec-apply-change -> openspec-verify-change -> openspec-archive-change
```

Parallel changes:

```text
Use explicit change names, verify each change, then use openspec-bulk-archive-change.
```

## Why this is not just basic functionality

The integration includes every current OpenSpec surface documented in the upstream repo:

- All 11 workflow actions
- JSON-first CLI inspection and validation flows
- Official artifact dependency graph via `openspec status` and `openspec instructions`
- Sync/archive behavior and bulk archive conflict handling
- Project config context and per-artifact rules
- Custom schemas, templates, schema validation, and schema precedence
- Workspaces, context stores, initiatives, and workspace-local update guidance
- Shell completion and feedback commands

## Keep in sync with upstream OpenSpec

```bash
npm install -g @fission-ai/openspec@latest
python tests/test_repo.py
```

If upstream adds workflows, update `skills/openspec/*` and `docs/command-map.md`.

## License

MIT
