# Paten Sederhana Agent Skills

Portable AI-agent skill package for helping draft and review Indonesian `paten sederhana` materials.

The package is designed to work across multiple agent environments:

- Codex: use `paten-sederhana-orchestrator/SKILL.md`
- Antigravity or generic agents: use `paten-sederhana-orchestrator/AGENTS.md`
- Claude: use `paten-sederhana-orchestrator/CLAUDE.md`
- Custom agents: read `paten-sederhana-orchestrator/agent_manifest.json`

## What It Does

The orchestrator helps convert project material, papers, software, AI/data systems, hardware or IoT prototypes, business processes, grant outputs, or rejected patent drafts into a focused simple-patent drafting workflow.

It routes internally to specialist patterns for:

- invention intake
- patentability screening
- technical framing
- paper-to-patent conversion
- software-to-patent conversion
- AI/data-to-patent conversion
- hardware/IoT conversion
- business-process framing
- claim drafting
- patent description drafting
- drawing specification
- formality checklist
- rejection response
- final package review

## Important Guardrails

- This is not final legal advice.
- It does not guarantee that a patent application will be accepted.
- It narrows broad projects to one technical invention before drafting claims.
- It avoids overbroad claims, marketing language, and generic "AI-based" novelty.
- It treats invention material as confidential.
- It includes security guardrails to avoid exposing credentials, tokens, `.env` values, private drafts, or secret invention material.

## Updates

The skill includes optional GitHub update helpers:

- `scripts/check_update.py`: checks whether an update is due, defaulting to once every 24 hours.
- `scripts/install_update.py`: installs an update only after explicit user approval.

The default update URL is this repository:

```text
https://github.com/lensetek/Paten-Sederhana-Agent-Skills.git
```

Set `PATEN_SKILL_REPO_URL` or pass `--repo-url` only when using a fork or mirror.

## Folder

The actual skill package lives in:

```text
paten-sederhana-orchestrator/
```
