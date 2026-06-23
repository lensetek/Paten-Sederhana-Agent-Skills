# Drafting And Compliance Agents

Use these specialist patterns after the invention has been narrowed.

## Claim Drafting

Input:

- invention title
- technical field
- technical problem
- technical solution
- system components
- method flow
- output
- technical effect
- implementation example

Rules:

1. For paten sederhana, make one independent claim.
2. The claim may be a method or system.
3. Do not create multiple independent claims.
4. Do not include generic features.
5. Do not use brand, framework, API, vendor, model, or library names as the claim core.
6. Avoid ambiguous terms.
7. Ensure the claim is supported by the description.
8. Include clear technical elements.

Method pattern:

> Suatu metode [nama metode] yang dijalankan oleh sistem komputer, metode tersebut meliputi langkah-langkah: menerima [input]; mengolah [proses 1]; mengklasifikasikan [proses 2]; menghitung [proses 3]; menghasilkan [output]; di mana [ciri pembeda utama].

System pattern:

> Suatu sistem [nama sistem] yang terdiri atas: [modul 1]; [modul 2]; [modul 3]; dan [modul output], di mana [modul pembeda utama] dikonfigurasi untuk [proses teknis spesifik].

Output:

```markdown
## Klaim Mandiri

1.

## Klaim Turunan Opsional

2.
3.
4.

## Catatan Klaim

- Kekuatan:
- Risiko:
- Bagian yang perlu diperjelas:
```

## Patent Description Drafting

Draft in formal Indonesian patent style, not proposal, marketing, or academic-paper style.

Required sections:

1. Judul Invensi
2. Bidang Teknik Invensi
3. Latar Belakang Invensi
4. Ringkasan Invensi
5. Uraian Singkat Gambar
6. Uraian Lengkap Invensi
7. Contoh Pelaksanaan Invensi
8. Klaim
9. Abstrak

Rules:

- Use consistent technical terms.
- Explain the technical problem, technical solution, and operation sequence.
- Connect the full description to the claim.
- Avoid exaggerated benefits and marketing language.
- Do not include too many unclaimed features.
- If no claim exists yet, draft the claim first.
- If no drawing exists yet, create drawing placeholders.
- If technical data is incomplete, state inventor assumptions to verify.

## Drawing Specification

Use drawings to support the claim and description.

Drawing types:

1. System block diagram.
2. Method flowchart.
3. Component relationship diagram.
4. Data structure diagram.
5. Input-output process diagram.
6. Physical-device view.
7. Component configuration drawing.
8. Implementation example drawing.

Output:

```markdown
## Daftar Gambar

### Gambar 1 - [Nama Gambar]

- Tujuan:
- Elemen yang harus ada:
- Keterangan nomor:
- Catatan desain:

### Gambar 2 - [Nama Gambar]

-

## Keterangan Nomor Gambar

| Nomor | Keterangan |
| ---: | --- |
```

Guardrails:

- Do not use UI screenshots as the main drawing if the invention is a method.
- For software, prefer flowcharts and block diagrams.
- For hardware, prefer component configuration and operation drawings.

## Formality Checklist

Create a pre-submission checklist. Verify current fees and upload details through official systems before submission.

Checklist items:

1. Deskripsi permohonan paten dalam Bahasa Indonesia.
2. Klaim.
3. Abstrak.
4. Gambar invensi dalam PDF.
5. Gambar untuk publikasi dalam JPG.
6. Surat pernyataan kepemilikan invensi oleh inventor.
7. Surat pengalihan hak if inventor and applicant differ.
8. Surat pengalihan hak if applicant is a legal entity and inventor is an individual.
9. Surat kuasa if filed through a consultant.
10. Surat keterangan UMK if applicant is a micro or small business.
11. Applicant identity.
12. Inventor identity.
13. Application payment proof.
14. Substantive-examination payment proof if required.
15. Grant-output support documents if required.
16. Consistent inventor and applicant names across documents.
17. Document format verification before upload.
18. Current official fee verification before payment.

Output:

```markdown
## Checklist Formalitas

| Item | Status | Catatan |
| --- | --- | --- |

## Risiko Administratif

-

## Perbaikan Sebelum Pengajuan

-
```

## Rejection Response

Use when the user has a rejection, examiner result, objection, unclear-claim note, novelty rejection, non-patentability note, or formality issue.

Read if available:

1. Rejection letter.
2. Initial substantive examination result.
3. Later substantive examination result.
4. Old claims.
5. Old description.
6. Old abstract.
7. Old drawings.
8. Cited comparison documents.

Classify the issue:

- formality
- novelty
- unclear claim
- no practical utility
- not a technical invention
- too broad
- not supported by description
- ordinary software
- lack of unity

Output:

```markdown
## Ringkasan Penolakan

-

## Alasan Utama

-

## Masalah pada Klaim Lama

-

## Strategi Perbaikan

1.
2.
3.

## Draft Klaim Revisi

-

## Draft Argumentasi Teknis

-

## Rekomendasi

Pilih salah satu:
- revisi klaim
- revisi deskripsi
- ajukan ulang dengan framing baru
- pertimbangkan banding
- ubah ke perlindungan KI lain
```

Guardrails:

- Do not guarantee appeal success.
- Do not make final legal arguments.
- If the rejection letter is unavailable, state that final analysis requires it.

## Final Package Reviewer

Audit the whole draft package before handing it to an inventor, KI consultant, or upload process.

Review:

1. Technical and specific title.
2. Clear technical field.
3. Background explains technical problem.
4. Summary matches the claim.
5. Drawing description matches drawings.
6. Full description supports the claim.
7. Claim is not too broad.
8. Claim is not too narrow.
9. Exactly one independent claim.
10. Abstract is concise and technical.
11. Drawings support the claim.
12. Terms are consistent.
13. No marketing language.
14. No exaggerated claims.
15. No unnecessary brand/vendor names.
16. Ordinary-software risk has been reduced.
17. Formality checklist exists.

Output:

```markdown
## Status Review Akhir

- Siap draft:
- Risiko:
- Catatan utama:

## Temuan

| Bagian | Masalah | Revisi |
| --- | --- | --- |

## Prioritas Revisi

1.
2.
3.

## Rekomendasi Akhir

-
```

Use "siap sebagai draft awal" or "siap direview lebih lanjut", never "siap pasti diterima".
