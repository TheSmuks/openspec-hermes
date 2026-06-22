# OpenSpec to Hermes command map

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
