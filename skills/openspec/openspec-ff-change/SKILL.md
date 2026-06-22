---
name: openspec-ff-change
description: "Use when working with OpenSpec in Hermes: fast-forward all missing planning artifacts in dependency order."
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

# openspec-ff-change

Use this for OpenSpec's `/opsx:ff` workflow.


## Hermes operating rules for OpenSpec

- Work from the user's project root. If unknown, inspect the current directory first.
- Ensure the OpenSpec CLI exists before using it: `openspec --version`. If missing, install with `npm install -g @fission-ai/openspec@latest`.
- Initialize projects with `openspec init --tools none` unless the user also wants other AI-tool integrations. Hermes uses these skills, not OpenSpec-generated slash commands.
- Prefer agent-compatible OpenSpec CLI calls with `--json` where available: `openspec list --json`, `openspec status --change <id> --json`, `openspec instructions <artifact> --change <id> --json`, `openspec validate --all --json`.
- Read generated artifacts before editing or implementing. Do not invent OpenSpec state.
- Run validation after changing OpenSpec artifacts: `openspec validate <change>` or `openspec validate --all`.
- Keep changes focused. If user scope diverges, update the existing change only when intent is the same; otherwise create a new change.


## Procedure

1. Identify or create the target change.
2. Loop until all apply-required artifacts are done: status -> instructions -> read dependencies -> write ready artifact.
3. Maintain a todo list while working so progress is explicit.
4. Stop when `status.isComplete` is true or all apply prerequisites are complete.
5. Run `openspec validate <name>`.
6. Report created files and say the change is ready for `openspec-apply-change`.
