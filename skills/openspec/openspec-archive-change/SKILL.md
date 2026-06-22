---
name: openspec-archive-change
description: "Use when working with OpenSpec in Hermes: archive one completed change, optionally syncing specs first."
version: 1.0.0
author: TheSmuks + Hermes Agent
license: MIT
platforms: [windows, macos, linux]
metadata:
  hermes:
    category: software-development
    tags: [openspec, sdd, spec-driven-development, hermes]
    homepage: https://github.com/Fission-AI/openspec
---

# openspec-archive-change

Use this for OpenSpec's `/opsx:archive` workflow.


## Hermes operating rules for OpenSpec

- Work from the user's project root. If unknown, inspect the current directory first.
- Ensure the OpenSpec CLI exists before using it: `openspec --version`. If missing, install with `npm install -g @fission-ai/openspec@latest`.
- Initialize projects with `openspec init --tools none` unless the user also wants other AI-tool integrations. Hermes uses these skills, not OpenSpec-generated slash commands.
- Prefer agent-compatible OpenSpec CLI calls with `--json` where available: `openspec list --json`, `openspec status --change <id> --json`, `openspec instructions <artifact> --change <id> --json`, `openspec validate --all --json`.
- Read generated artifacts before editing or implementing. Do not invent OpenSpec state.
- Run validation after changing OpenSpec artifacts: `openspec validate <change>` or `openspec validate --all`.
- Keep changes focused. If user scope diverges, update the existing change only when intent is the same; otherwise create a new change.


## Procedure

1. Identify the change.
2. Run `openspec status --change <name> --json` and inspect task completion.
3. Run `openspec validate <name>` unless explicitly skipped.
4. Prefer `openspec archive <name> --yes` so the CLI performs official merge and archive flow.
5. Use `--skip-specs` only for changes that genuinely do not alter specs.
6. Verify archived folder exists at `openspec/changes/archive/YYYY-MM-DD-<name>/`.
7. Run `openspec validate --all` after archiving.
8. Report archive path and validation result.
