# Installation

## Requirements

Use Git to obtain this repository. Python 3.10+ is needed only to run the included deterministic review scripts; they use the standard library. Third-party scientific programs, licenses, and HPC accounts are not installed or configured by this project.

## Load the Skill

```bash
git clone https://github.com/jianzushen/computational-chemistry-skill.git
cd computational-chemistry-skill
```

Keep `SKILL.md` at the repository root and retain its relative `references/` and `scripts/` directories. In a platform that supports custom Skills, load this repository according to that platform's custom-Skill procedure and select the root `SKILL.md` entry point. Platform-specific one-click installation is not claimed because it has not been verified here.

For a manual installation, copy the complete repository directory to the location required by your Agent environment; do not copy only `SKILL.md`. Verify recognition by starting a conversation that asks for a Stage 1 calculation plan and confirm that the response requests approval before model generation.

## Update and uninstall

Update with `git pull` after reviewing local changes. Uninstall by removing the copied Skill directory from the Agent's Skill location. Do not use `pip install computational-chemistry-skill`: this repository is not published as a Python package.
