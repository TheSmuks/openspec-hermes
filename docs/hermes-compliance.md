# Hermes skill compliance and publishing

This repository is structured as a Hermes skill tap and also supports direct URL installation.

## Compliance checklist

Checked against the Hermes skills documentation:

- Skills live under `skills/<category>/<skill-name>/SKILL.md`.
- Each `SKILL.md` starts with YAML frontmatter as the first bytes.
- Required frontmatter is present:
  - `name`
  - `description`
  - `version`
  - `author`
- Descriptions are below the 1024 character limit and start with a clear `Use when...` trigger.
- Each skill has a non-empty body with procedure-oriented instructions.
- Optional but useful metadata is present:
  - `license: MIT`
  - `platforms: [windows, macos, linux]`
  - `metadata.hermes.category: software-development`
  - `metadata.hermes.tags`
- No secrets are required, so `required_environment_variables` is intentionally omitted.
- No binary assets or helper dependencies are required for the skills themselves.
- Installer scripts are outside skill directories, so installed skills stay portable and standards-compatible.

## Install options for users

### Recommended: one-line installer

Bash:

```bash
curl -fsSL https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.sh | bash
```

PowerShell:

```powershell
iwr https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/scripts/install.ps1 -UseB | iex
```

### Install through Hermes as a tap

A tap exposes all skills in this repo to Hermes:

```bash
hermes skills tap add TheSmuks/openspec-hermes
hermes skills inspect skills-sh/TheSmuks/openspec-hermes/openspec/openspec-quick-path
hermes skills install skills-sh/TheSmuks/openspec-hermes/openspec/openspec-quick-path --yes
```

The tap path defaults to `skills/`, which matches this repository.

### Install one skill directly by URL

```bash
hermes skills install https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/skills/openspec/openspec-quick-path/SKILL.md --yes
```

Direct URL installs are useful for a single skill, but the installer or tap is better for this repo because the skills are designed as a set.

## Publishing to the Hermes ecosystem

There are three practical publishing routes:

1. Public GitHub tap, already done here.
   - Keep skills under `skills/`.
   - Users run `hermes skills tap add TheSmuks/openspec-hermes`.

2. Direct GitHub URL install.
   - Any skill can be installed from its raw `SKILL.md` URL.

3. Hermes publish command.
   - For one skill directory:

```bash
hermes skills publish skills/openspec/openspec-quick-path --to github --repo TheSmuks/openspec-hermes
```

`hermes skills publish --help` currently supports `--to github` and `--to clawhub`. The tap route is preferable for this project because it publishes the complete skill set, not only one skill.

## Validation commands used

```bash
python tests/test_repo.py
bash -n scripts/install.sh
python -m py_compile scripts/install.py
hermes skills tap add TheSmuks/openspec-hermes
hermes skills inspect skills-sh/TheSmuks/openspec-hermes/openspec/openspec-quick-path
hermes skills install skills-sh/TheSmuks/openspec-hermes/openspec/openspec-quick-path --yes
hermes skills install https://raw.githubusercontent.com/TheSmuks/openspec-hermes/main/skills/openspec/openspec-quick-path/SKILL.md --yes
```

## Notes

Hermes security scan reports a medium supply-chain warning for skills that install or use an external CLI (`npm install -g @fission-ai/openspec@latest`). That is expected and the scan still returns `SAFE`. The README and skill text keep this explicit so users know OpenSpec CLI is the external dependency.
