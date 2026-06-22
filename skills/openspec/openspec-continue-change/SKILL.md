---
name: openspec-continue-change
description: "Use when working with OpenSpec in Hermes: create the next ready artifact based on the schema dependency graph."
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

# openspec-continue-change

Use this for OpenSpec's `/opsx:continue` workflow.


## Hermes operating rules for OpenSpec

- Work from the user's project root. If unknown, inspect the current directory first.
- Ensure the OpenSpec CLI exists before using it: `openspec --version`. If missing, install with `npm install -g @fission-ai/openspec@latest`.
- Initialize projects with `openspec init --tools none` unless the user also wants other AI-tool integrations. Hermes uses these skills, not OpenSpec-generated slash commands.
- Prefer agent-compatible OpenSpec CLI calls with `--json` where available: `openspec list --json`, `openspec status --change <id> --json`, `openspec instructions <artifact> --change <id> --json`, `openspec validate --all --json`.
- Read generated artifacts before editing or implementing. Do not invent OpenSpec state.
- Run validation after changing OpenSpec artifacts: `openspec validate <change>` or `openspec validate --all`.
- Keep changes focused. If user scope diverges, update the existing change only when intent is the same; otherwise create a new change.


## Procedure

1. Identify the change with `openspec list --json` if omitted.
2. Run `openspec status --change <name> --json`.
3. Pick the next artifact with status `ready`. If multiple are ready, choose dependency order from the schema unless user choice matters.
4. Run `openspec instructions <artifact> --change <name> --json`.
5. Read dependency artifacts, then create exactly that artifact.
6. Run `openspec validate <name>`.
7. Report what was created and what is ready next.

Do not fast-forward through multiple artifacts. Use `openspec-ff-change` for that.
