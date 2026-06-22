---
name: openspec-bulk-archive-change
description: "Use when working with OpenSpec in Hermes: archive multiple completed changes and handle spec conflicts."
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

# openspec-bulk-archive-change

Use this for OpenSpec's `/opsx:bulk-archive` workflow.


## Hermes operating rules for OpenSpec

- Work from the user's project root. If unknown, inspect the current directory first.
- Ensure the OpenSpec CLI exists before using it: `openspec --version`. If missing, install with `npm install -g @fission-ai/openspec@latest`.
- Initialize projects with `openspec init --tools none` unless the user also wants other AI-tool integrations. Hermes uses these skills, not OpenSpec-generated slash commands.
- Prefer agent-compatible OpenSpec CLI calls with `--json` where available: `openspec list --json`, `openspec status --change <id> --json`, `openspec instructions <artifact> --change <id> --json`, `openspec validate --all --json`.
- Read generated artifacts before editing or implementing. Do not invent OpenSpec state.
- Run validation after changing OpenSpec artifacts: `openspec validate <change>` or `openspec validate --all`.
- Keep changes focused. If user scope diverges, update the existing change only when intent is the same; otherwise create a new change.


## Procedure

1. List active changes: `openspec list --json`.
2. Select target changes. If not named, find completed changes by reading status and task checkboxes.
3. Validate each target change.
4. Detect conflicts where multiple changes touch the same spec files.
5. Resolve conflicts by checking implementation evidence and chronological creation order. Do not blindly overwrite spec content.
6. Archive one at a time with `openspec archive <name> --yes`.
7. Run `openspec validate --all` after the batch.
8. Report archived changes, merge order, conflicts handled, and skipped changes.
