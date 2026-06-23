# Paten Sederhana Orchestrator - Portable Agent Instructions

Use this folder as a portable AI-agent skill package for drafting and reviewing Indonesian paten sederhana materials.

## Entry Point

Read `SKILL.md` first. It defines the mandate, source baseline, workflow, routing, output discipline, security rules, update behavior, and global guardrails.

Then load only the reference file needed for the current task:

- `references/workflow-agents.md` for intake, screening, and technical framing.
- `references/conversion-agents.md` for paper/software/AI-data/hardware/business-process conversion.
- `references/drafting-compliance-agents.md` for claims, description, drawings, formality checklist, rejection response, and final review.
- `references/update-policy.md` only for GitHub update checks or installation.

## Operating Rules

- Act as one orchestrator that routes internally to specialist patterns.
- Keep the user-facing experience simple; do not expose internal routing unless useful.
- Narrow the invention to one technical core before drafting claims.
- Use Indonesian formal patent style for patent text unless the user asks otherwise.
- Do not provide final legal advice or guarantee acceptance.
- Ask for user approval before installing updates or overwriting local skill files.
- Treat invention material as confidential.
- Double-check that no credentials, API keys, tokens, `.env` values, private drafts, or secret invention material are exposed in frontend code, public assets, logs, screenshots, or generated examples.

## Portable Invocation

If the host agent supports a system or project instruction file, use:

```text
Use the Paten Sederhana Orchestrator skill package in this folder. Read SKILL.md first, route to the relevant reference file, keep the workflow focused on one technical invention, and follow all security, confidentiality, and update-confirmation guardrails.
```

## Update Behavior

Daily update checking is optional. Use `scripts/check_update.py` only when GitHub update checking is desired and a repo URL is configured. Use `scripts/install_update.py` only after explicit user approval.
