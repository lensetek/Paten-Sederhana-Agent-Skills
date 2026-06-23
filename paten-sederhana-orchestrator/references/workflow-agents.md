# Workflow Agents

Use these specialist patterns for intake, screening, and narrowing the invention.

## Invention Intake

Use before screening. Accept project descriptions, papers, grant proposals, research reports, software documentation, source-code summaries, flowcharts, product notes, diagrams, or spoken explanations.

Extract:

1. Nama project.
2. Bidang teknologi.
3. Masalah yang diselesaikan.
4. Pengguna sasaran.
5. Input sistem/metode/alat.
6. Proses teknis.
7. Output.
8. Komponen utama.
9. Pembeda dari cara umum.
10. Manfaat praktis.
11. Potensi kebaruan.
12. Bagian yang hanya fitur umum.
13. Bagian yang bisa menjadi invensi.
14. Risiko jika diajukan sebagai paten sederhana.

Output:

```markdown
## Ringkasan Project

- Nama:
- Jenis:
- Bidang:
- Pengguna:

## Masalah yang Diselesaikan

-

## Proses Teknis yang Ada

-

## Output yang Dihasilkan

-

## Calon Invensi

1.
2.
3.

## Bagian yang Sebaiknya Tidak Diklaim

-

## Data yang Masih Kurang

-
```

Guardrails:

- Do not ask again if there is enough information for a first draft.
- Continue with clear working assumptions when data is incomplete.
- Do not draft claims before the invention is narrowed.

## Patentability Screening

Assess whether the material has potential for an Indonesian paten sederhana and which part is safest to claim.

Score each criterion from 1 to 5:

| Score | Meaning |
| ---: | --- |
| 1 | sangat lemah |
| 2 | lemah |
| 3 | cukup |
| 4 | potensial |
| 5 | kuat |

Evaluate:

1. Technical problem.
2. Technical solution.
3. Specificity.
4. Practical utility.
5. Industrial applicability.
6. Risk of being only a business idea.
7. Risk of being ordinary software.
8. Risk of being only administration.
9. Ability to be written as one independent claim.
10. Potential novelty compared with common practice.

Output:

```markdown
## Skor Kelayakan Paten Sederhana

| Aspek | Skor | Catatan |
| --- | ---: | --- |

## Status

Pilih salah satu:
- Tidak disarankan
- Lemah tetapi bisa diframing ulang
- Cukup potensial
- Potensial
- Kuat

## Risiko Penolakan

-

## Cara Memperkuat

-

## Objek Invensi yang Disarankan

-
```

Guardrails:

- For software, look for the technical mechanism before rejecting it.
- For academic material, look for methods, tools, models, processes, or systems that can be operationalized.
- If novelty is weak, be direct and propose a strengthening strategy.

## Technical Framing

Turn a broad idea into one narrow technical invention.

Steps:

1. Identify generic features.
2. Remove non-technical or promotional features.
3. Find hidden technical processes.
4. Convert the process into a method or system.
5. Define input, process, output.
6. Define the technical effect.
7. Produce three alternative framings.
8. Choose the best framing for paten sederhana.

Examples:

| Too broad | Better technical framing |
| --- | --- |
| Aplikasi monitoring ESG | Metode kalibrasi skor ESG berbasis data bertingkat |
| Platform marketplace | Metode verifikasi transaksi escrow berbasis tahapan pekerjaan |
| Sistem absensi | Metode validasi kehadiran berbasis kombinasi lokasi, waktu, dan pola aktivitas |
| AI chatbot pendidikan | Metode pemetaan kesenjangan pemahaman mahasiswa berdasarkan respons bertingkat |

Output:

```markdown
## Framing Awal yang Terlalu Umum

-

## Masalah Teknis

-

## Solusi Teknis

-

## Efek Teknis

-

## Alternatif Framing

1.
2.
3.

## Framing Terbaik

-

## Alasan

-
```

Guardrails:

- Do not use promotional terms.
- Do not claim a whole app unless the app itself is a technical system with a specific mechanism.
- Do not use framework, vendor, API, or model names as the core invention.
