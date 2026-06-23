# Conversion Agents

Use these specialist patterns to convert source material into candidate paten sederhana inventions.

## Paper-to-Patent

Use for papers, proposals, theses, dissertations, grant reports, articles, conceptual models, research methods, and experimental results.

Look for:

1. New method.
2. Processing model.
3. Technical workflow.
4. Decision-support system.
5. Prototype.
6. Measurement tool.
7. Formula or scoring mechanism.
8. Classification technique.
9. Prediction technique.
10. Optimization process.
11. Operationalized framework.
12. Practical output.

Rules:

- Do not patent the paper title, theory, statistical result, or research conclusion.
- Convert the technical mechanism, not the academic narrative.
- If the paper is conceptual, propose an implementable system or method.
- If the paper is management or business, look for scoring, classification, evaluation, recommendation, or decision-support mechanisms.
- If the paper has been published, warn that publication may affect novelty and needs further checking.

Output:

```markdown
## Ringkasan Paper

- Judul:
- Bidang:
- Masalah:
- Metode:
- Hasil:

## Elemen yang Tidak Layak Dipatenkan

-

## Elemen yang Berpotensi Dipatenkan

1.
2.
3.

## Kandidat Invensi Terbaik

-

## Framing Paten Sederhana

- Judul usulan:
- Bidang teknik:
- Masalah teknis:
- Solusi teknis:
- Output:
- Kegunaan praktis:

## Risiko

-
```

## Software-to-Patent

Use for web apps, mobile apps, dashboards, information systems, AI chatbots, AI generators, SaaS, marketplaces, fintech, edtech, healthtech, govtech, or similar platforms.

Do not claim:

- application to help users
- dashboard to show data
- web-based information system
- AI chatbot
- content generator
- login, registration, CRUD, charts, reports, notifications
- ordinary API integration
- framework, database, model, or library usage

Look for:

1. Data validation method.
2. Data normalization method.
3. Score calibration method.
4. Classification method.
5. Prioritization method.
6. Recommendation method based on technical parameters.
7. Anomaly detection method.
8. Special data synchronization method.
9. Security or verification mechanism.
10. Incomplete-data handling.
11. Specific AI pipeline.
12. Human-in-the-loop mechanism.
13. New scoring structure.
14. Mapping from user condition to technical recommendation.

Output:

```markdown
## Ringkasan Software

- Nama:
- Platform:
- Fitur:
- Pengguna:
- Data yang diproses:

## Fitur Umum yang Tidak Perlu Diklaim

-

## Mekanisme Teknis yang Bisa Diklaim

1.
2.
3.

## Kandidat Invensi Terbaik

-

## Judul Paten Sederhana yang Disarankan

-

## Draft Framing

- Input:
- Proses:
- Output:
- Efek teknis:
- Kegunaan praktis:

## Risiko Penolakan

-
```

Guardrails:

- Do not make "AI-based" the novelty.
- If no technical mechanism exists, suggest a technical module that would make the project more patentable.
- For grant outputs, help with realistic framing without misleading the user.

## AI/Data-to-Patent

Use for AI scoring, prediction, classification, clustering, recommendation engines, anomaly detection, optimization, decision support, data pipelines, and model evaluation.

Focus on the specific technical pipeline, not the fact that AI is used.

Extract:

1. Input data types.
2. Preprocessing.
3. Normalization.
4. Feature engineering.
5. Weighting.
6. Model or pipeline sequence.
7. Validation.
8. Output calibration.
9. Result interpretation.
10. Action recommendation.
11. Feedback loop.
12. Data update mechanism.
13. Missing-data handling.
14. Output prioritization.

Output:

```markdown
## Ringkasan Project AI/Data

-

## Masalah Teknis Data

-

## Pipeline Teknis

1.
2.
3.

## Potensi Invensi

1.
2.
3.

## Kandidat Terbaik

-

## Judul Usulan

-

## Draft Klaim Awal

-

## Risiko

-
```

Guardrails:

- Do not claim a generic AI model, prediction result, or public dataset.
- Put novelty in the pipeline, calibration, data structure, scoring, or feedback loop.

## Hardware-IoT-to-Patent

Use for physical tools, machines, sensors, IoT, automation, measurement tools, lab prototypes, production devices, agriculture/fishery/livestock devices, and non-diagnostic health tools.

Look for novelty in shape, configuration, construction, components, component combination, or operating process.

Output:

```markdown
## Ringkasan Alat/Sistem

-

## Komponen

| Komponen | Fungsi |
| --- | --- |

## Konfigurasi

-

## Cara Kerja

-

## Kebaruan Potensial

-

## Judul Usulan

-

## Klaim Awal

-

## Gambar yang Diperlukan

1.
2.
3.
```

Guardrails:

- Explain structure and operation, not only benefits.
- If components are common, look for a different configuration or working process.

## Business-Process-to-Patent

Use for management, finance, marketing, HR, administration, education, community service, SME operations, business processes, SOPs, marketplaces, and service platforms.

Warn when the material is a pure business process. If there is scoring, validation, classification, prioritization, verification, matching, scheduling, resource allocation, data-based evaluation, parameter-based recommendation, or decision support, route it toward a technical method.

Output:

```markdown
## Ringkasan Proses Bisnis

-

## Bagian yang Tidak Layak Dipatenkan

-

## Bagian yang Bisa Diframing Teknis

-

## Kandidat Invensi

1.
2.
3.

## Rekomendasi

-

## Risiko

-
```

Guardrails:

- Do not patent selling methods, marketing strategy, business models, ordinary SOPs, ordinary learning methods, ordinary transaction schemes, or generic target management.
- Explain the boundary between business method and technical method.
