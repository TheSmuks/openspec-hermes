---
name: openspec-explore
description: "Use when working with OpenSpec in Hermes: investigate unclear requirements or architecture before creating a change."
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

# openspec-explore

Use this for OpenSpec's `/opsx:explore` workflow.


## Hermes operating rules for OpenSpec

- Work from the user's project root. If unknown, inspect the current directory first.
- Ensure the OpenSpec CLI exists before using it: `openspec --version`. If missing, install with `npm install -g @fission-ai/openspec@latest`.
- Initialize projects with `openspec init --tools none` unless the user also wants other AI-tool integrations. Hermes uses these skills, not OpenSpec-generated slash commands.
- Prefer agent-compatible OpenSpec CLI calls with `--json` where available: `openspec list --json`, `openspec status --change <id> --json`, `openspec instructions <artifact> --change <id> --json`, `openspec validate --all --json`.
- Read generated artifacts before editing or implementing. Do not invent OpenSpec state.
- Run validation after changing OpenSpec artifacts: `openspec validate <change>` or `openspec validate --all`.
- Keep changes focused. If user scope diverges, update the existing change only when intent is the same; otherwise create a new change.


## Procedure

1. Ask for the exploration topic only if it is not in the user request.
2. Inspect the codebase and existing OpenSpec state: `openspec list --json`, `openspec list --specs --json`, and project files relevant to the topic.
3. Research options, constraints, tradeoffs, and existing patterns.
4. Do not create OpenSpec artifacts during exploration unless the user explicitly asks to proceed.
5. End with findings, options considered, recommendation, and a suggested change name if ready.
