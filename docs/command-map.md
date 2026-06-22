# OpenSpec to Hermes command map

## Recommended single-skill paths

| Skill | Runs | Purpose |
| --- | --- | --- |
| `openspec-quick-path` | propose -> apply -> verify -> archive when safe | Normal default path from idea to shipped change |
| `openspec-expanded-path` | new -> ff -> apply -> verify -> archive when safe | Expanded workflow path with scaffold semantics |
| `openspec-ship-change` | detect state -> finish planning -> apply -> verify -> archive when safe | Finish an existing or interrupted change |

## Individual workflow skills

| OpenSpec slash command | Hermes skill | Purpose |
| --- | --- | --- |
| `/opsx:explore` | `openspec-explore` | Investigate before committing to a change |
| `/opsx:propose` | `openspec-propose` | Create a change and full planning artifacts |
| `/opsx:new` | `openspec-new-change` | Create only the change scaffold |
| `/opsx:continue` | `openspec-continue-change` | Create the next ready artifact |
| `/opsx:ff` | `openspec-ff-change` | Create all missing planning artifacts |
| `/opsx:apply` | `openspec-apply-change` | Implement tasks and check them off |
| `/opsx:verify` | `openspec-verify-change` | Validate implementation against artifacts |
| `/opsx:sync` | `openspec-sync-specs` | Merge delta specs without archiving |
| `/opsx:archive` | `openspec-archive-change` | Archive one completed change |
| `/opsx:bulk-archive` | `openspec-bulk-archive-change` | Archive multiple completed changes |
| `/opsx:onboard` | `openspec-onboard` | Guided tutorial on a real small change |

Companion skills:

- `openspec`: overview and end-to-end guidance
- `openspec-cli`: setup, update, browsing, validation, workspace/context/initiative operations
- `openspec-customize`: project config, rules, custom schemas, templates
