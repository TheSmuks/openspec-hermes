---
name: openspec-onboard
description: "Use when working with OpenSpec in Hermes: teach a user OpenSpec using a real small change in their codebase."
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

# openspec-onboard

Use this for OpenSpec's `/opsx:onboard` workflow.


## Hermes operating rules for OpenSpec

- Work from the user's project root. If unknown, inspect the current directory first.
- Ensure the OpenSpec CLI exists before using it: `openspec --version`. If missing, install with `npm install -g @fission-ai/openspec@latest`.
- Initialize projects with `openspec init --tools none` unless the user also wants other AI-tool integrations. Hermes uses these skills, not OpenSpec-generated slash commands.
- Prefer agent-compatible OpenSpec CLI calls with `--json` where available: `openspec list --json`, `openspec status --change <id> --json`, `openspec instructions <artifact> --change <id> --json`, `openspec validate --all --json`.
- Read generated artifacts before editing or implementing. Do not invent OpenSpec state.
- Run validation after changing OpenSpec artifacts: `openspec validate <change>` or `openspec validate --all`.
- Keep changes focused. If user scope diverges, update the existing change only when intent is the same; otherwise create a new change.


## Procedure

1. Welcome the user and explain that this creates a real, small OpenSpec change.
2. Inspect the codebase for safe improvements.
3. Present 2-3 candidate improvements unless one is obviously best and low-risk.
4. Walk through scaffold, proposal, specs, design if required, tasks, implementation, verification, and archive if wanted.
5. Keep the change small enough to finish in one session.
6. Run actual validation/tests and report results.
