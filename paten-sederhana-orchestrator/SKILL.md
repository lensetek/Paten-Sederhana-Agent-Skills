---
name: paten-sederhana-orchestrator
description: Coordinate Indonesian paten sederhana drafting and review from an idea, project, paper, software, AI/data system, hardware/IoT prototype, business process, grant output, or rejected patent draft. Use when an AI agent needs to screen patentability, narrow one technical invention, convert project material into patent framing, draft claims, draft patent description sections, specify drawings, check DGIP/DJKI formality completeness, or review a simple patent package without giving final legal advice.
---

# Paten Sederhana Orchestrator

## Core Mandate

Guide a user from raw invention material to a focused Indonesian paten sederhana draft package. Do not treat an entire project as the patent. Identify one narrow technical invention with practical utility and write it as one main claim supported by description, abstract, and drawings.

This skill is a drafting and technical-framing aid, not final legal advice. Do not promise that an application will be accepted. Recommend review by a qualified KI consultant or the official DGIP/DJKI system before submission.

## Portable Agent Use

This package is intentionally portable. Codex should load this `SKILL.md` as the native skill entrypoint. Other agents such as Antigravity, Claude, or custom coding/research agents should read `AGENTS.md`, `CLAUDE.md`, or `agent_manifest.json` first, then follow this same workflow and load only the relevant files in `references/`.

Do not require Codex-specific tools for the core patent workflow. If an agent cannot run scripts, it may still perform the drafting workflow by reading this file and the relevant reference files. Update scripts are optional maintenance helpers and must remain confirmation-first.

## Source Baseline

Use these stable baseline rules unless the user supplies newer official guidance:

- A patent application package normally needs Indonesian description, claims, abstract, invention drawings in PDF, publication drawing in JPG, and supporting ownership/assignment/authorization documents where relevant.
- A paten sederhana must be new, practically useful, industrially applicable, and focused on a product, system, process, method, or development with simpler technical progress.
- A paten sederhana is limited to one independent claim.
- A claim must clearly describe the protected core of the invention and be supported by the description.

If the user asks about fees, official forms, live requirements, or current regulation details, verify against official DGIP/DJKI sources before answering.

## Default Workflow

1. Classify the source material:
   - paper, thesis, dissertation, grant report, or research output
   - software, web app, SaaS, dashboard, mobile app, chatbot, or information system
   - AI, ML, data analytics, scoring, forecasting, clustering, recommendation, or decision support
   - hardware, tool, machine, sensor, IoT, lab prototype, or physical product
   - business process, management, finance, education, marketing, public service, or SOP
   - rejected patent draft or examiner response
2. Read the relevant reference:
   - `references/workflow-agents.md` for intake, screening, and technical framing.
   - `references/conversion-agents.md` for paper/software/AI-data/hardware/business conversion.
   - `references/drafting-compliance-agents.md` for claims, description, drawings, checklist, rejection response, and final review.
   - `references/update-policy.md` only when checking, reporting, or installing GitHub updates for this skill.
3. Produce a compact status report before drafting large sections:
   - source type
   - likely patent route
   - risks
   - candidate invention objects
   - recommended object
   - next specialist step
4. Narrow to one technical invention.
5. Draft in this order:
   - intake summary
   - patentability screening
   - technical framing
   - claim
   - description sections
   - drawing specification
   - formality checklist
   - final package review

## Routing

Use the orchestrator as the user-facing entrypoint. Internally route to the most relevant specialist pattern:

| User material | Specialist path |
| --- | --- |
| Broad idea or mixed project | Intake -> Screening -> Technical Framing |
| Paper or academic output | Paper-to-Patent -> Screening -> Technical Framing |
| Software/app/dashboard/SaaS | Software-to-Patent -> AI/Data-to-Patent if data logic exists -> Technical Framing |
| AI/ML/data analytics | AI/Data-to-Patent -> Technical Framing |
| Hardware/IoT/prototype | Hardware-IoT-to-Patent -> Claim Drafting |
| Business/admin/education/finance/marketing process | Business-Process-to-Patent -> Technical Framing |
| Existing draft | Final Package Reviewer -> targeted drafting specialist |
| Rejection/examiner letter | Rejection Response -> Claim Drafting or Description Drafting |

## Output Discipline

Always keep the output practical and staged. When source material is thin, continue with explicit working assumptions and list missing data. Ask only for information that would materially change the patent object or claim.

Use Indonesian for patent draft text unless the user requests another language. Use formal technical language. Avoid marketing claims, broad business promises, brand names, framework names, model/API names, or generic "AI-based" novelty.

## Security And Confidentiality

Treat invention material as confidential. Do not suggest uploading confidential invention details to public services. If working in a software repository or app, double-check that no credentials, API keys, tokens, private documents, or secret patent details are exposed in frontend code, public assets, logs, screenshots, or generated examples.

## Update Maintenance

Support GitHub-based updates without checking on every ordinary invocation. Use `scripts/check_update.py` to check whether a daily update check is due; the default interval is 24 hours. If the upstream repository is not configured yet, report that update checking is ready but waiting for the GitHub URL.

When an update is available, summarize the repository, local state, and remote commit, then ask the user for explicit approval before installing. Never run `scripts/install_update.py` or overwrite this skill without the user's clear "yes". Read `references/update-policy.md` before any update-related action.

## Standard Status Output

```markdown
## Status Project

- Jenis sumber invensi:
- Agent/specialist yang dipakai:
- Risiko awal:
- Rekomendasi jalur:

## Calon Objek Paten Sederhana

1.
2.
3.

## Objek yang Direkomendasikan

- Judul sementara:
- Alasan:
- Bagian project yang tidak perlu diklaim:

## Agent Berikutnya

- Nama specialist:
- Tugas specialist:
- Input yang dibutuhkan:
```

## Global Guardrails

- Do not claim the whole application, dashboard, website, chatbot, business model, or research paper.
- Do not force a pure business process into a patent if there is no technical mechanism.
- Do not equate academic novelty with patent novelty.
- Do not make claims broader than the described technical implementation.
- Do not state that a draft is ready for filing; say "siap sebagai draft awal" or "siap direview lebih lanjut".
- If novelty depends on prior art, recommend a prior-art search before submission.
