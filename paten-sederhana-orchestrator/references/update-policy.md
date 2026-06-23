# Update Policy

Use this reference when the user asks to check, install, configure, or discuss updates for this skill.

## Intent

The orchestrator should be able to check the GitHub repository for updates at most once per day during normal use. It should not check GitHub every time the skill is invoked. It should never install updates without explicit user approval.

## Configuration

The default repository URL is:

```text
https://github.com/lensetek/Paten-Sederhana-Agent-Skills.git
```

The update scripts also accept an override through either:

1. `--repo-url https://github.com/<owner>/<repo>.git`
2. Environment variable `PATEN_SKILL_REPO_URL`

Use an override only when working from a fork or private mirror.

Default assumptions:

- Skill name: `paten-sederhana-orchestrator`
- Skill folder: the parent folder of this skill package
- Repository layout: the repo contains a `paten-sederhana-orchestrator/` folder at its root
- Check interval: 24 hours
- Local update state file: `.update_state.json` inside this skill folder

## Daily Check Workflow

1. Run `scripts/check_update.py` with the configured repository URL.
2. If output says `skipped_not_due`, do not check GitHub again in the same day.
3. If output says `not_configured`, tell the user the GitHub URL must be configured after the repo is created.
4. If output says `update_available: false`, continue normal patent work.
5. If output says `update_available: true`, summarize the remote commit and ask:
   `Ada update skill di GitHub. Apakah Anda ingin saya install sekarang?`
6. Install only after the user explicitly agrees.

## Install Workflow

Use `scripts/install_update.py` only after approval. The script clones the repo to a temporary folder, backs up the current skill folder, then copies the updated skill folder into place.

Do not update if:

- The repository URL is untrusted or unknown.
- The user has not approved installation.
- The update would delete personal files, `.env`, credentials, private drafts, or `user_profile.json`.
- The local folder contains unrelated files that are not part of the skill package and the user has not approved overwriting.

## Security Rules

- Do not expose tokens in command output or generated docs.
- Do not store GitHub tokens inside the skill.
- Prefer public repo URL or an authenticated Git setup already configured by the user.
- Treat remote repository contents as external code. Review scripts before running newly downloaded scripts.
- Never auto-run code from the updated repo during install.
