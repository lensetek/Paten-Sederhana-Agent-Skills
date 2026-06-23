# Paten Sederhana Agent Skills

[English](#english) | [Indonesia](#indonesia)

---

## English

**Paten Sederhana Agent Skills** is a portable AI-agent skill package for turning project ideas, research outputs, software, AI/data systems, hardware prototypes, business processes, grant outputs, or rejected patent drafts into a focused Indonesian `paten sederhana` drafting workflow.

This package is built around one main orchestrator: `paten-sederhana-orchestrator`. The orchestrator talks to the user, identifies the source material, routes internally to the right specialist pattern, narrows the work to one technical invention, and prepares draft-ready patent materials.

It is not final legal advice and does not guarantee patent acceptance. It is designed to help inventors, researchers, lecturers, students, startup builders, and innovation teams prepare a stronger first draft before formal review by a qualified IP consultant or the official DGIP/DJKI process.

### What This Agent Does

- Reads raw invention material and extracts the patent-relevant technical core.
- Screens whether the material is suitable for an Indonesian simple patent.
- Converts papers, software, AI/data systems, hardware, IoT, and business processes into patentable technical framing.
- Drafts one independent claim for `paten sederhana`.
- Drafts patent description sections, abstract, drawing specifications, and formality checklist.
- Reviews rejected drafts and proposes technical revision strategies.
- Keeps the workflow portable for Codex, Antigravity, Claude, and other agents.
- Includes optional daily GitHub update checking, with installation only after user approval.

### Agent List And Roles

| Agent / Specialist | Main Task |
| --- | --- |
| Patent Simple Orchestrator | Main entrypoint; routes the workflow and keeps the invention focused. |
| Invention Intake | Extracts project name, problem, technical process, output, components, and candidate inventions. |
| Patentability Screening | Scores technical strength, practical utility, industrial applicability, and rejection risks. |
| Technical Framing | Converts broad ideas into one narrow technical invention. |
| Paper-to-Patent Converter | Converts papers, theses, dissertations, grant reports, and academic outputs into candidate inventions. |
| Software-to-Patent Converter | Finds patentable mechanisms inside apps, dashboards, SaaS, chatbots, or information systems. |
| AI/Data-to-Patent Converter | Finds specific data pipelines, scoring logic, calibration, validation, or feedback loops. |
| Hardware-IoT-to-Patent Converter | Maps physical components, configurations, operating processes, and required drawings. |
| Business-Process-to-Patent Converter | Separates pure business methods from technical scoring, validation, matching, or decision-support methods. |
| Claim Drafting | Drafts one independent claim and optional dependent claims. |
| Patent Description Drafting | Drafts formal Indonesian patent sections. |
| Patent Drawing Specification | Defines diagrams, flowcharts, component views, and figure numbering. |
| Formality Checklist | Checks draft package completeness before submission review. |
| Rejection Response | Analyzes rejection reasons and proposes claim/description revision strategy. |
| Final Package Reviewer | Reviews the full draft package for consistency, claim support, risk, and next actions. |
| Update Checker | Checks GitHub updates at most once per day and installs only after explicit approval. |

### How To Use

Use this package by asking your AI agent to install or load the skill into your project, then give the project, paper, software description, draft patent, or rejection letter you want to process.

Recommended install prompt:

```text
Download dan install agent skills ini kedalam project saya:
https://github.com/lensetek/Paten-Sederhana-Agent-Skills
```

Alternative prompt:

```text
Download dan install Paten Sederhana Agent Skills dari GitHub ke project ini, lalu gunakan orchestrator untuk membantu saya menyiapkan draft paten sederhana.
```

After installation, use prompts like:

```text
Gunakan paten-sederhana-orchestrator untuk menilai apakah project ini bisa diframing menjadi paten sederhana.
```

```text
Gunakan paten-sederhana-orchestrator untuk mengubah paper ini menjadi kandidat invensi paten sederhana.
```

```text
Gunakan paten-sederhana-orchestrator untuk membuat draft klaim, deskripsi, abstrak, dan daftar gambar.
```

### Agent Compatibility

- Codex: read `paten-sederhana-orchestrator/SKILL.md`
- Antigravity or generic agents: read `paten-sederhana-orchestrator/AGENTS.md`
- Claude: read `paten-sederhana-orchestrator/CLAUDE.md`
- Custom agents: read `paten-sederhana-orchestrator/agent_manifest.json`

### Repository Structure

```text
paten-sederhana-orchestrator/
  SKILL.md
  AGENTS.md
  CLAUDE.md
  agent_manifest.json
  agents/openai.yaml
  references/
    workflow-agents.md
    conversion-agents.md
    drafting-compliance-agents.md
    update-policy.md
  scripts/
    check_update.py
    install_update.py
```

### Security And Confidentiality

Treat invention material as confidential. Do not expose credentials, API keys, tokens, `.env` values, private drafts, or secret invention material in frontend code, public assets, logs, screenshots, generated examples, or public prompts.

---

## Indonesia

**Paten Sederhana Agent Skills** adalah paket skill AI-agent yang portable untuk mengubah ide project, hasil penelitian, software, sistem AI/data, prototipe hardware, proses bisnis, luaran hibah, atau draft paten yang pernah ditolak menjadi workflow penyusunan `paten sederhana` Indonesia yang lebih fokus.

Paket ini memakai satu pintu utama: `paten-sederhana-orchestrator`. Orchestrator berbicara dengan user, mengenali jenis sumber invensi, mengarahkan proses ke specialist yang tepat, mempersempit objek menjadi satu invensi teknis, lalu membantu menyiapkan bahan draft paten.

Ini bukan nasihat hukum final dan tidak menjamin paten akan diterima. Tujuannya adalah membantu inventor, peneliti, dosen, mahasiswa, startup builder, dan tim inovasi membuat draft awal yang lebih rapi sebelum direview oleh konsultan KI atau diproses melalui sistem resmi DGIP/DJKI.

### Fungsi Utama Agent

- Membaca bahan invensi mentah dan mengekstrak inti teknis yang relevan untuk paten.
- Menilai apakah bahan tersebut berpotensi menjadi paten sederhana Indonesia.
- Mengubah paper, software, sistem AI/data, hardware, IoT, dan proses bisnis menjadi framing invensi teknis.
- Menyusun satu klaim mandiri untuk `paten sederhana`.
- Menyusun bagian deskripsi paten, abstrak, spesifikasi gambar, dan checklist formalitas.
- Meninjau draft yang ditolak dan menyusun strategi revisi teknis.
- Bisa dipakai lintas agent: Codex, Antigravity, Claude, dan agent lain.
- Memiliki helper cek update GitHub harian, dengan instalasi hanya setelah user menyetujui.

### List Agent Dan Tugasnya

| Agent / Specialist | Tugas Utama |
| --- | --- |
| Patent Simple Orchestrator | Pintu masuk utama; mengatur alur kerja dan menjaga fokus invensi. |
| Invention Intake | Mengekstrak nama project, masalah, proses teknis, output, komponen, dan calon invensi. |
| Patentability Screening | Memberi skor kekuatan teknis, kegunaan praktis, penerapan industri, dan risiko penolakan. |
| Technical Framing | Mengubah ide luas menjadi satu invensi teknis yang sempit. |
| Paper-to-Patent Converter | Mengubah paper, skripsi, tesis, disertasi, laporan hibah, dan output akademik menjadi calon invensi. |
| Software-to-Patent Converter | Mencari mekanisme teknis yang bisa diklaim dari aplikasi, dashboard, SaaS, chatbot, atau sistem informasi. |
| AI/Data-to-Patent Converter | Mencari pipeline data, scoring, kalibrasi, validasi, atau feedback loop yang spesifik. |
| Hardware-IoT-to-Patent Converter | Memetakan komponen fisik, konfigurasi, cara kerja, dan gambar yang dibutuhkan. |
| Business-Process-to-Patent Converter | Memisahkan proses bisnis murni dari metode teknis seperti scoring, validasi, matching, atau decision support. |
| Claim Drafting | Menyusun satu klaim mandiri dan klaim turunan opsional. |
| Patent Description Drafting | Menyusun bagian dokumen paten dalam Bahasa Indonesia formal. |
| Patent Drawing Specification | Menentukan diagram, flowchart, gambar komponen, dan penomoran gambar. |
| Formality Checklist | Mengecek kelengkapan paket draft sebelum review/pengajuan. |
| Rejection Response | Menganalisis alasan penolakan dan menyusun strategi revisi klaim/deskripsi. |
| Final Package Reviewer | Mereview paket draft akhir dari sisi konsistensi, dukungan klaim, risiko, dan langkah berikutnya. |
| Update Checker | Mengecek update GitHub maksimal sekali sehari dan install hanya setelah user memberi izin eksplisit. |

### Cara Pakai

Gunakan paket ini dengan meminta AI agent Anda mengunduh dan memasang skill ke dalam project, lalu berikan bahan project, paper, deskripsi software, draft paten, atau surat penolakan yang ingin diproses.

Prompt instalasi yang disarankan:

```text
Download dan install agent skills ini kedalam project saya:
https://github.com/lensetek/Paten-Sederhana-Agent-Skills
```

Alternatif prompt:

```text
Download dan install Paten Sederhana Agent Skills dari GitHub ke project ini, lalu gunakan orchestrator untuk membantu saya menyiapkan draft paten sederhana.
```

Setelah terpasang, gunakan prompt seperti:

```text
Gunakan paten-sederhana-orchestrator untuk menilai apakah project ini bisa diframing menjadi paten sederhana.
```

```text
Gunakan paten-sederhana-orchestrator untuk mengubah paper ini menjadi kandidat invensi paten sederhana.
```

```text
Gunakan paten-sederhana-orchestrator untuk membuat draft klaim, deskripsi, abstrak, dan daftar gambar.
```

### Kompatibilitas Agent

- Codex: baca `paten-sederhana-orchestrator/SKILL.md`
- Antigravity atau agent umum: baca `paten-sederhana-orchestrator/AGENTS.md`
- Claude: baca `paten-sederhana-orchestrator/CLAUDE.md`
- Custom agent: baca `paten-sederhana-orchestrator/agent_manifest.json`

### Struktur Repository

```text
paten-sederhana-orchestrator/
  SKILL.md
  AGENTS.md
  CLAUDE.md
  agent_manifest.json
  agents/openai.yaml
  references/
    workflow-agents.md
    conversion-agents.md
    drafting-compliance-agents.md
    update-policy.md
  scripts/
    check_update.py
    install_update.py
```

### Security Dan Kerahasiaan

Perlakukan bahan invensi sebagai dokumen rahasia. Jangan mengekspos credential, API key, token, isi `.env`, draft privat, atau rahasia invensi di frontend code, public assets, logs, screenshot, contoh generated, atau prompt publik.
