<div align="center">

# CASTO

### Context-Aware Strength Training Ontology
*Ontologi Latihan Kekuatan Peka Konteks*

Ontologi formal **OWL 2 DL** untuk domain latihan kekuatan yang **netral terhadap konteks**, namun mampu bernalar secara deduktif terhadap berbagai **kendala kontekstual**, seperti keterbatasan ruang, peralatan, dan kondisi fisiologis pelaku latihan.

[![OWL 2 DL](https://img.shields.io/badge/OWL%202-DL-1f4fd8?style=flat-square)](https://www.w3.org/TR/owl2-overview/)
[![SWRL](https://img.shields.io/badge/rules-22%20DL--safe%20SWRL%20clauses-0a8f6a?style=flat-square)](src/ontology/rules/casto_rules.swrl)
[![SHACL](https://img.shields.io/badge/validation-SHACL%20conforms-b45309?style=flat-square)](src/ontology/evaluation/shapes/casto_shapes.shacl.ttl)
[![Competency Questions](https://img.shields.io/badge/CQs-17%2F17%20pass-16a34a?style=flat-square)](docs/03-reports/02-validation-cq-report.md)
[![Reasoners](https://img.shields.io/badge/HermiT%20%7C%20Pellet-consistent%2C%200%20unsatisfiable-16a34a?style=flat-square)](docs/03-reports/01-verification-report.md)
[![FAIR](https://img.shields.io/badge/FAIR%20readiness-10%2F10-0891b2?style=flat-square)](docs/03-reports/01-verification-report.md)
[![License: CC BY 4.0](https://img.shields.io/badge/ontology%20%26%20docs-CC%20BY%204.0-64748b?style=flat-square)](LICENSE-CC-BY-4.0)
[![License: MIT](https://img.shields.io/badge/code-MIT-64748b?style=flat-square)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square)](src/ontology/requirements.txt)

[Quick Start](#quick-start) · [Arsitektur](#arsitektur) · [Contoh Penggunaan](#contoh-penggunaan) · [Evaluasi](#evaluasi) · [Dokumentasi](#peta-dokumentasi)

<br>

<img src="assets/casto-architecture.png" alt="Arsitektur konseptual berlapis ontologi CASTO" width="100%">

</div>

---

## Abstract

**CASTO** is an OWL 2 DL ($\mathcal{SROIQ}^{(D)}$) ontology of strength training, developed with *Ontology Development 101* and documented with the LOT ORSD template. Its core TBox/RBox is deliberately **context-neutral**: constraints such as a 3 × 3 m boarding room or daytime dry fasting during Ramadan are modelled as *individuals* of generic context classes, never as core classes. A hybrid reasoning layer, **open-world** OWL 2 DL + DL-safe SWRL (Pellet) followed by **closed-world** SPARQL `CONSTRUCT` post-processing, derives spatial feasibility, physiological contraindication, injury-aware filtering, contextual substitution and FITT-VP adaptation automatically. The result is materialised into a static RDF graph that a recommender can query in milliseconds, with no reasoner at runtime. The ontology is verified (syntax, profile, HermiT, Pellet, negative tests, OOPS! pitfalls) and validated (17 competency questions, SHACL, gold-standard coverage, task-based proxy).

---

## Daftar Isi

- [CASTO](#casto)
    - [Context-Aware Strength Training Ontology](#context-aware-strength-training-ontology)
  - [Abstract](#abstract)
  - [Daftar Isi](#daftar-isi)
  - [Ringkasan](#ringkasan)
  - [Mengapa CASTO?](#mengapa-casto)
  - [Arsitektur](#arsitektur)
  - [Anatomi Ontologi](#anatomi-ontologi)
    - [Modul TBox](#modul-tbox)
    - [Lapisan penalaran](#lapisan-penalaran)
  - [Artefak](#artefak)
  - [Contoh Penggunaan](#contoh-penggunaan)
  - [Quick Start](#quick-start)
    - [Prasyarat](#prasyarat)
    - [Instalasi dan eksekusi](#instalasi-dan-eksekusi)
    - [Menjalankan per tahap](#menjalankan-per-tahap)
    - [Inspeksi di Protégé](#inspeksi-di-protégé)
  - [Pipeline Reprodusibel](#pipeline-reprodusibel)
  - [Evaluasi](#evaluasi)
    - [Verifikasi ("building the ontology right")](#verifikasi-building-the-ontology-right)
    - [Validasi ("building the right ontology")](#validasi-building-the-right-ontology)
  - [Struktur Repositori](#struktur-repositori)
  - [Peta Dokumentasi](#peta-dokumentasi)
  - [Memperluas CASTO](#memperluas-casto)
  - [Kontrak Konsumsi untuk Sistem Rekomendasi](#kontrak-konsumsi-untuk-sistem-rekomendasi)
  - [Keterbatasan dan Disclaimer](#keterbatasan-dan-disclaimer)
  - [Roadmap](#roadmap)
  - [Metodologi dan Rujukan](#metodologi-dan-rujukan)
  - [Lisensi dan Sitasi](#lisensi-dan-sitasi)

---

## Ringkasan

Repositori ini adalah implementasi **Tahap 1** Tugas Besar *Knowledge Representation & Reasoning* (KRR): pengembangan ontologi latihan kekuatan yang siap dikonsumsi oleh sistem rekomendasi pada Tahap 2 dan aplikasi pada Tahap 3.

| Aspek | Nilai |
| :--- | :--- |
| **IRI / Namespace** | `https://purl.org/casto/ontology` / `https://purl.org/casto/ontology#` (prefiks `casto:`) |
| **Versi** | `1.0.0` |
| **Ekspresivitas** | OWL 2 DL, $\mathcal{SROIQ}^{(D)}$ |
| **Skema** | 59 kelas (38 primitif, 21 terdefinisi) dalam 7 modul, 56 properti objek (10 pasang *inverse*, 3 *property chain*), 26 properti data |
| **Instans (ABox)** | 146 individu bernama, 22 grup `owl:AllDifferent` |
| **Aturan** | 14 aturan konseptual (22 klausa *DL-safe* SWRL) + 2 aturan pascapenalaran *closed-world* (SPARQL `CONSTRUCT`) |
| **Interoperabilitas** | 84 pemetaan SKOS (22 `exactMatch`, 59 `closeMatch`, 3 `broadMatch`), **0** `owl:imports` |
| **Anotasi** | 100% kelas dan properti berlabel dwibahasa (`@en`, `@id`) |
| **Graf termaterialisasi** | 4.184 tripel inti → 7.323 tripel (**+2.097** hasil inferensi) |
| **Metodologi** | Ontology Development 101 (Noy & McGuinness, 2001) + LOT ORSD (OEG-UPM) |

---

## Mengapa CASTO?

Ontologi latihan fisik yang ada mencatat *apa* latihannya, tetapi tidak menjawab *apakah latihan itu layak di sini dan sekarang*. Dua kondisi nyata berikut tidak dimodelkan secara deduktif oleh keempat ontologi rujukan:

1. **Ruang sempit dan alat minimal.** Kamar kos dengan luas lantai efektif, tinggi plafon, batas kebisingan dan benturan lantai, serta alat yang terbatas.
2. **Puasa kering siang hari Ramadan.** Tanpa asupan cairan dan kalori, dengan batas RPE subjektif, risiko dehidrasi, dan sisa waktu menuju berbuka.

| Kapabilitas | LiFT | OPE | PACO | EXMO | **CASTO** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Granularitas otot (agonis, sinergis, antagonis) | ✓ | ◐ | — | — | **✓** |
| Peresepan program FITT-VP | ✓ | — | ◐ | ✓ | **✓** |
| Kontraindikasi cedera berbasis beban sendi | — | ◐ | — | ◐ | **✓** (inferensi) |
| Dimensi spasial kuantitatif (m², tinggi plafon) | — | — | — | — | **✓** |
| Kendala akustik dan benturan lantai | — | — | — | — | **✓** |
| Konteks puasa kering dan hidrasi | — | — | — | — | **✓** |
| Adaptasi FITT-VP otomatis berbasis konteks | — | — | — | — | **✓** |
| Substitusi latihan otomatis berbasis konteks | ◐ (manual) | — | — | — | **✓** |
| ABox dan penalaran OWL 2 DL + SWRL | ◐ | — | ◐ | ◐ | **✓** |

<sub>✓ = tercakup, ◐ = parsial, — = tidak ada. Analisis lengkap: [`docs/01-context/02-literature-review.md`](docs/01-context/02-literature-review.md).</sub>

Tantangan tugas yang sesungguhnya adalah **menangani konteks tanpa membiaskan ontologi**. Itulah yang menjadi rancangan inti CASTO.

---

## Arsitektur

CASTO menerapkan prinsip **pemisahan perhatian** (*separation of concerns*) dalam empat lapisan:

| Lapisan | Isi | Jaminan |
| :--- | :--- | :--- |
| **1. Inti latihan kekuatan** (Modul A–D, F, G) | Fakta biomekanis intrinsik: otot, pola gerak, kebutuhan ruang, RPE bawaan, tingkat kebisingan, beban sendi | `knf01_neutrality.rq` membuktikan **0** istilah konteks-spesifik di TBox/RBox inti |
| **2. Konteks umum** (Modul E) | `SpatialEnvironmentContext` dan `PhysiologicalTemporalContext` dengan atribut kuantitatif universal | Kamar kos dan puasa Ramadan hanyalah **individu** biasa, sejajar dengan kamar hotel, taman terbuka, dan puasa intermiten 16:8 |
| **3. Penalaran hibrida** | OWL 2 DL + SWRL (*open-world*) → SPARQL `CONSTRUCT` (*closed-world*) | Relasi kelayakan, kontraindikasi, substitusi, dan adaptasi diturunkan otomatis |
| **4. Interoperabilitas dan kualitas** | *Soft reuse* via SKOS, kontrak SHACL, evaluasi otomatis, antarmuka konsumsi | 0 `owl:imports`, graf lolos 100% *shapes* |

**Bukti modularitas (KNF-07).** Menambahkan konteks baru yang belum pernah ada (apartemen studio 2,2 m² dengan puasa kering 4 jam menuju rehidrasi) menghasilkan **0 perubahan aksioma TBox/RBox**. Ontologi tetap konsisten, mengklasifikasikan konteks itu sebagai `DualConstraintTrainingContext`, dan menurunkan 12 latihan layak serta 5 strategi adaptasi secara otomatis.

**Mengapa OWA lalu CWA?** OWL bekerja di bawah *open-world assumption*, sehingga "tidak ada fakta bahwa alat tersedia" tidak berarti "alat tidak tersedia". Pernyataan seperti itu, juga penyaringan rekomendasi yang bebas kontraindikasi cedera, memerlukan *negation-as-failure*. CASTO memisahkannya secara eksplisit: deduksi logis dikerjakan reasoner, penyaringan *closed-world* dikerjakan SPARQL `CONSTRUCT` setelahnya.

---

## Anatomi Ontologi

### Modul TBox

| Modul | Cakupan |
| :---: | :--- |
| **A** `ExerciseType` | `StrengthExercise` dan 11 subkelas terdefinisi lain (12 dari total 21 kelas terdefinisi): `BodyweightStrengthExercise`, `CompactSpaceExercise`, `FastingFriendlyExercise`, `HighHydrationRiskExercise`, `MultiConstraintSafeExercise`, dan seterusnya |
| **B** `AnatomicalStructure` | Regio tubuh, 18 otot (selaras NCIt/UBERON), 7 sendi; peran otot primer, sinergis, antagonis (`AllDisjointProperties`) |
| **C** `ExerciseEquipment` | 12 alat, ditaksonomi berdasarkan portabilitas, bukan ruangan |
| **D** `BiomechanicalAttribute` | 10 pola gerak, tipe kontraksi, kompleksitas gerak, tingkat kesulitan dan keparahan (peringkat ordinal agar dapat dibandingkan SWRL) |
| **E** `TrainingContextEntity` | Konteks spasial, fisiologis-temporal, konteks pelatihan gabungan, dan strategi adaptasi |
| **F** `PractitionerEntity` | Praktisi, pengalaman, tujuan, cedera |
| **G** `TrainingProgramEntity` | Program, sesi, dan preskripsi FITT-VP |

### Lapisan penalaran

| Grup | Aturan | Menurunkan |
| :--- | :--- | :--- |
| Spasial, alat, akustik | R1–R5, R6a–R6d | `satisfiesSpatialDimensionsOf`, `satisfiesEquipmentOf`, `satisfiesAcousticImpactOf`, `isSpatiallyCompatibleWith` / `isSpatiallyIncompatibleWith` |
| Fisiologis | R7–R8 | `isPhysiologicallyCompatibleWith`, `isPhysiologicallyContraindicatedIn` |
| Konteks gabungan | R9 | `isSuitableForContext` / `hasSuitableExercise` |
| Adaptasi FITT-VP | R10a–R10f | `recommendsAdaptation` |
| Substitusi | R11 | `hasContextualSubstitute` |
| Praktisi | R12–R14 | `isSkillAppropriateFor`, `isContraindicatedForPractitioner`, `isCandidateExerciseFor` |
| **CWA P1** | `CONSTRUCT` | Ketidaktersediaan alat → `isSpatiallyIncompatibleWith`, lalu propagasi substitusi |
| **CWA P2** | `CONSTRUCT` + `FILTER NOT EXISTS` | Saring kontraindikasi cedera → `isRecommendedExerciseFor` / `hasRecommendedExercise` |

Contoh aturan (R1, perbandingan numerik yang tidak dapat diekspresikan OWL murni):

```text
StrengthExercise(?e) ^ SpatialEnvironmentContext(?env) ^
requiredFloorAreaSqm(?e, ?reqArea) ^ usableFloorAreaSqm(?env, ?availArea) ^
requiredCeilingClearanceM(?e, ?reqCeil) ^ ceilingHeightM(?env, ?availCeil) ^
swrlb:lessThanOrEqual(?reqArea, ?availArea) ^ swrlb:lessThanOrEqual(?reqCeil, ?availCeil)
-> satisfiesSpatialDimensionsOf(?e, ?env)
```

Seluruh aturan didefinisikan **sekali** di `SWRL_RULE_SPECS` (`src/ontology/rules/apply_rules.py`); berkas `casto_rules.swrl` dibangkitkan otomatis darinya.

---

## Artefak

Semua artefak berada di [`src/ontology/artifacts/`](src/ontology/artifacts/) dalam dua serialisasi setara (RDF/XML `.owl` dan Turtle `.ttl`, lolos uji *round-trip*).

| Artefak | Tripel | Untuk apa |
| :--- | ---: | :--- |
| **`casto`** | 4.184 | Ontologi inti OWL 2 DL murni. Tanpa atom `swrlb:*`, sehingga **kompatibel penuh dengan HermiT** dan Protégé. |
| **`casto-with-rules`** | 5.226 | Inti ditambah 22 klausa SWRL. Dievaluasi oleh **Pellet** atau SWRLTab. |
| **`casto-inferred`** | 7.323 | Graf termaterialisasi (*asserted + inferred*). **Berkas konsumsi utama** untuk SPARQL, SHACL, dan sistem rekomendasi. |

Artefak pendukung:

- [`rules/casto_rules.swrl`](src/ontology/rules/casto_rules.swrl): spesifikasi aturan yang terbaca manusia.
- [`evaluation/shapes/casto_shapes.shacl.ttl`](src/ontology/evaluation/shapes/casto_shapes.shacl.ttl): kontrak SHACL (termasuk 4 aturan SHACL-SPARQL lintas entitas).
- [`evaluation/sparql/`](src/ontology/evaluation/sparql/): `cq01.rq`–`cq17.rq` (17 *competency questions*), audit KNF, dan kueri anomali.

---

## Contoh Penggunaan

Graf termaterialisasi dapat dimuat langsung tanpa Java dan tanpa reasoner. Contoh berikut menanyakan latihan layak dan strategi adaptasi untuk seseorang yang berlatih di kamar kos pada siang hari Ramadan:

```python
from rdflib import Graph

g = Graph().parse("src/ontology/artifacts/casto-inferred.ttl")   # 7.323 tripel, siap dikueri

QUERY = """
PREFIX casto: <https://purl.org/casto/ontology#>
PREFIX rdfs:  <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?exercise ?adaptation WHERE {
  {
    casto:Ctx_BoardingRoom_RamadanMidday casto:hasSuitableExercise ?e .
    ?e rdfs:label ?exercise . FILTER(lang(?exercise) = "en")
  } UNION {
    casto:Ctx_BoardingRoom_RamadanMidday casto:recommendsAdaptation ?a .
    ?a rdfs:label ?adaptation . FILTER(lang(?adaptation) = "en")
  }
}
"""
rows = list(g.query(QUERY))
print(len([r for r in rows if r.exercise]), "latihan layak;",
      len([r for r in rows if r.adaptation]), "strategi adaptasi")
for r in rows:
    if r.adaptation:
        print("-", r.adaptation)
```

Keluaran:

```text
17 latihan layak; 5 strategi adaptasi
- Avoid High-Glycolytic / High-Sweat Work (>3h Before Rehydration)
- Cap Subjective Intensity at RPE <= 7.0 (3-4 RIR)
- Enforce Controlled Eccentric Tempo (3-1-1) & Zero-Drop Acoustic Control
- Extend Inter-Set Rest to 120-180s
- Reduce Total Set Volume by 25-35%
```

Tidak satu pun dari relasi `hasSuitableExercise` dan `recommendsAdaptation` ditulis manual di data. Keduanya diturunkan reasoner dari atribut kuantitatif latihan dan konteks. Untuk contoh yang lebih kaya, lihat [`cq17.rq`](src/ontology/evaluation/sparql/cq17.rq) (rekomendasi akhir bagi praktisi dengan cedera lumbal di kamar kos saat puasa siang).

---

## Quick Start

### Prasyarat

- **Python 3.10+**
- **Java (JDK/JRE)** pada `PATH`, diperlukan oleh Owlready2 untuk menjalankan HermiT dan Pellet
- *(Opsional)* [Protégé Desktop](https://protege.stanford.edu/) 5.6+ untuk inspeksi visual

> [!WARNING]
> **Versi Java bergantung pada versi Owlready2.** Owlready2 `0.51` membawa jar Pellet/Jena yang dikompilasi untuk **Java 25** (galat `UnsupportedClassVersionError: class file version 69.0` pada Java yang lebih lama). Pilih salah satu:
>
> | Opsi | Java | Owlready2 |
> | :--- | :--- | :--- |
> | **A.** Sesuai lingkungan pengembangan | JDK 25 | `0.51` (terbaru, hasil `pip install -r`) |
> | **B.** Java lebih lama | JDK 21 (terverifikasi) | `pip install "owlready2==0.48"` setelah langkah instalasi |

### Instalasi dan eksekusi

<details open>
<summary><b>Linux / macOS (bash)</b></summary>

```bash
git clone https://github.com/wibotron/CASTO.git && cd CASTO

python3 -m venv .venv
source .venv/bin/activate
pip install -r src/ontology/requirements.txt
# pip install "owlready2==0.48"        # hanya untuk Opsi B (JDK 21)

python src/ontology/run_all.py
```
</details>

<details>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
git clone https://github.com/wibotron/CASTO.git; cd CASTO

python -m venv .venv
.\.venv\Scripts\pip.exe install -r src\ontology\requirements.txt
# .\.venv\Scripts\pip.exe install "owlready2==0.48"   # hanya untuk Opsi B (JDK 21)

.\.venv\Scripts\python.exe src\ontology\run_all.py
```
</details>

Eksekusi penuh memakan waktu **sekitar 3–5 menit** (penalaran Pellet dijalankan beberapa kali). Pipeline berhasil bila berakhir dengan:

```text
ALL CASTO STAGE 1 PIPELINE STEPS COMPLETED SUCCESSFULLY!
```

### Menjalankan per tahap

```bash
python src/ontology/build_ontology.py                    # 1. Bangun casto.{owl,ttl}
python src/ontology/rules/apply_rules.py                 # 2. SWRL + Pellet + CWA -> casto-with-rules, casto-inferred
python src/ontology/evaluation/verify_ontology.py        # 3. Verifikasi
python src/ontology/evaluation/validate_ontology.py      # 4. Validasi (CQ, SHACL, gold standard)
```

### Inspeksi di Protégé

1. Buka `src/ontology/artifacts/casto.owl`, pilih **Reasoner → HermiT → Start reasoner**. Di tab *Classes (Inferred)* tidak boleh ada kelas merah (*unsatisfiable*).
2. Di tab **DL Query**, ketik `CompactSpaceExercise and FastingFriendlyExercise` untuk melihat latihan yang aman pada kedua kendala sekaligus.
3. Untuk aturan, buka `casto-with-rules.owl` lalu jalankan **Pellet** atau buka **SWRLTab**.

Panduan lengkap: [`docs/GUIDE.md`](docs/GUIDE.md).

---

## Pipeline Reprodusibel

<div align="center">
<img src="assets/casto-reasoning-pipeline.png" alt="Alur pipeline rekayasa, penalaran, dan evaluasi CASTO" width="100%">
</div>

| Tahap | Skrip | Keluaran |
| :---: | :--- | :--- |
| 1. Bangun | [`build_ontology.py`](src/ontology/build_ontology.py) + [`config.py`](src/ontology/config.py) | `casto.{owl,ttl}` |
| 2. Aturan dan penalaran | [`rules/apply_rules.py`](src/ontology/rules/apply_rules.py) | `casto_rules.swrl`, `casto-with-rules.*`, `casto-inferred.*` |
| 3. Verifikasi | [`evaluation/verify_ontology.py`](src/ontology/evaluation/verify_ontology.py) | `01-verification-report.md`, `verification_results.json` |
| 4. Validasi | [`evaluation/validate_ontology.py`](src/ontology/evaluation/validate_ontology.py) | `02-validation-cq-report.md`, `validation_results.json` |

Prinsip rancangan:

- **Satu sumber kebenaran.** IRI, prefiks, metadata, dan path ada di `config.py`; aturan ada di `SWRL_RULE_SPECS`.
- **Isolasi proses.** Tiap tahap berjalan sebagai *subprocess* terpisah agar memori JVM dan *world* Owlready2 selalu bersih, dan pipeline berhenti pada kegagalan pertama.
- **Deterministik.** Membangun ulang menghasilkan jumlah tripel yang sama (4.184 / 5.226 / 7.323).

---

## Evaluasi

Evaluasi mengikuti dua pertanyaan klasik: *apakah ontologi dibangun dengan benar* (verifikasi) dan *apakah ini ontologi yang tepat* (validasi). Seluruhnya otomatis dan menghasilkan bukti yang dapat diperiksa.

### Verifikasi ("building the ontology right")

| Pemeriksaan | Hasil |
| :--- | :--- |
| Sintaks dan *round-trip* RDF/XML ↔ Turtle (3 pasang artefak) | **PASS**, 0 `rdf:nodeID` ilegal, graf setara |
| Kepatuhan profil OWL 2 DL | **0** pelanggaran konstruktor |
| Konsistensi dan *satisfiability* (HermiT, `casto`) | Konsisten, **0** kelas *unsatisfiable* |
| Konsistensi dengan SWRL (Pellet, `casto-with-rules`) | Konsisten, **+2.097** tripel termaterialisasi |
| Uji kontradiksi negatif | **6/6** PASS (`NEG-01` s.d. `NEG-06`): pelanggaran disjoin, faset datatype, fungsional, dan puasa kering terdeteksi sebagai inkonsisten |
| Netralitas konteks (KNF-01) | **0** pelanggaran |
| Modularitas (KNF-07) | **0** perubahan aksioma inti saat konteks baru ditambahkan |
| Audit *pitfall* selaras OOPS! (P04, P06, P08, P11, P13, P22, P36) | PASS (P13 diterima secara sadar dan dijustifikasi) |
| Kesiapan FAIR (indikator selaras FOOPS!) | **10/10** |

Laporan lengkap: [`docs/03-reports/01-verification-report.md`](docs/03-reports/01-verification-report.md)

### Validasi ("building the right ontology")

| Pemeriksaan | Hasil |
| :--- | :--- |
| *Competency questions* (SPARQL 1.1) | **17/17** PASS (7 kondisi normal + **10 *gap* CQ** yang tidak terjawab oleh LiFT, OPE, PACO, EXMO) |
| CQ yang bergantung pada penalaran | **15/17** memperoleh hasil hanya setelah Pellet + CWA |
| Kueri anomali keselamatan dan logika | **0** pelanggaran |
| SHACL (+ 4 aturan SHACL-SPARQL, + 2 uji negatif) | **Conforms** |
| Cakupan *gold standard* (24 konsep dari 4 ontologi dan literatur domain) | Precision `1,0` · Recall `0,9167` · **F1 `0,9565`** |
| Proksi berbasis tugas (4 persona praktisi) | **0%** pelanggaran keselamatan |

Pemetaan kebutuhan ke pengujian (jejak *traceability* CQ → kebutuhan → aksioma):

| Kebutuhan | CQ | Kategori |
| :---: | :---: | :--- |
| KF-01 Biomekanika dan anatomi | CQ-01 – 03 | Kondisi normal |
| KF-02 Program dan keselamatan cedera | CQ-04 – 07 | Kondisi normal |
| KF-03 Spasial dan substitusi | CQ-08 – 11 | **Gap** (kamar kos) |
| KF-04 Fisiologis puasa kering | CQ-12 – 15 | **Gap** (Ramadan) |
| KF-05 Multikonteks dan keterpakaian rekomendasi | CQ-16 – 17 | **Gap** (integrasi) |

Laporan lengkap: [`docs/03-reports/02-validation-cq-report.md`](docs/03-reports/02-validation-cq-report.md)

---

## Struktur Repositori

```text
.
├── README.md
├── assets/                                  # Diagram arsitektur dan pipeline (SVG + PNG)
├── docs/
│   ├── GUIDE.md                             # Panduan pengerjaan dan running guide
│   ├── 01-context/                          # Landasan konsep, kebutuhan tugas, tinjauan literatur
│   ├── 02-abstractions/
│   │   ├── 01-ontology.md                   # Dokumentasi lengkap CASTO (OD101, SWRL, evaluasi, tech stack)
│   │   ├── 01a-orsd.md                      # ORSD format LOT
│   │   ├── 02-recommender.md                # (Tahap 2: belum diisi)
│   │   └── 03-application.md                # (Tahap 3: belum diisi)
│   ├── 03-reports/                          # Laporan dan bukti mesin (.md + .json)
│   └── 04-references/                       # Artefak 4 ontologi rujukan (LiFT, OPE, PACO, EXMO)
└── src/
    ├── ontology/
    │   ├── config.py                        # Sumber kebenaran tunggal
    │   ├── build_ontology.py                # Pembangun TBox, RBox, ABox
    │   ├── run_all.py                       # Orkestrator pipeline
    │   ├── requirements.txt
    │   ├── artifacts/                       # casto / casto-with-rules / casto-inferred (.owl + .ttl)
    │   ├── rules/                           # apply_rules.py, casto_rules.swrl
    │   └── evaluation/                      # verify_ontology.py, validate_ontology.py, shapes/, sparql/
    ├── recommender/                         # (Tahap 2)
    └── app/                                 # (Tahap 3)
```

---

## Peta Dokumentasi

| Bila Anda ingin... | Baca |
| :--- | :--- |
| Memahami CASTO dalam 5 menit dan cara menjalankannya | [`docs/GUIDE.md`](docs/GUIDE.md) |
| Spesifikasi tugas besar dan kerangka evaluasi | [`docs/01-context/01-requirements.md`](docs/01-context/01-requirements.md) |
| Landasan formal KRR dan ontologi | [`docs/01-context/00-concept-understanding.md`](docs/01-context/00-concept-understanding.md) |
| Tinjauan 4 ontologi rujukan dan *gap analysis* | [`docs/01-context/02-literature-review.md`](docs/01-context/02-literature-review.md) |
| Seluruh proses rekayasa: OD101, aturan, evaluasi, tech stack | [`docs/02-abstractions/01-ontology.md`](docs/02-abstractions/01-ontology.md) |
| Kebutuhan formal (KF/KNF) dan 17 CQ | [`docs/02-abstractions/01a-orsd.md`](docs/02-abstractions/01a-orsd.md) |
| Bukti verifikasi dan validasi | [`docs/03-reports/`](docs/03-reports/) |

---

## Memperluas CASTO

Rancangan modular memungkinkan perluasan tanpa menyentuh inti. Setelah mengubah, jalankan ulang `run_all.py` agar seluruh jaminan diuji ulang.

| Tujuan | Yang diubah | Yang **tidak** perlu diubah |
| :--- | :--- | :--- |
| **Konteks baru** (hotel, studio, puasa klinis) | Tambah individu pada seksi `CONTEXT INDIVIDUALS` di `build_ontology.py` beserta grup `AllDifferent`-nya | Kelas TBox dan aturan SWRL |
| **Latihan baru** | Tambah entri pada `exercises_data` di `build_ontology.py` (otot primer, sinergis, antagonis harus saling lepas) | Skema; HermiT/Pellet mengklasifikasikannya dan SHACL memeriksa kelengkapan atributnya |
| **Aturan baru atau ubahan** | Sunting `SWRL_RULE_SPECS` di `rules/apply_rules.py` | `casto_rules.swrl` (dibangkitkan otomatis) |

---

## Kontrak Konsumsi untuk Sistem Rekomendasi

Tahap 2 cukup memuat `casto-inferred.ttl` ke `rdflib.Graph` (prototipe) atau *triplestore* seperti Apache Jena Fuseki / GraphDB (produksi). Tidak ada reasoner Java pada saat *runtime*.

| Properti | Makna |
| :--- | :--- |
| `casto:hasRecommendedExercise` | Rekomendasi akhir: memenuhi tujuan, tingkat kemahiran, ruang, kondisi fisiologis, **dan** bebas kontraindikasi cedera |
| `casto:hasCandidateExercise` | Kandidat mentah *open-world* sebelum penyaringan cedera; berguna untuk fitur penjelasan |
| `casto:hasContraindicatedExercise` | Latihan yang disaring keluar, bersama `hasCandidateExercise` memungkinkan penjelasan "mengapa gerakan X tidak direkomendasikan" |
| `casto:hasContextualSubstitute` | Pengganti dengan pola gerak dan otot primer sama saat latihan favorit tidak cocok dengan ruang |
| `casto:recommendsAdaptation` | Modifikasi FITT-VP otomatis (volume, batas RPE, istirahat, tempo) sesuai konteks aktif |

Seluruh data lolos 100% *shapes* SHACL (batas RPE, durasi sesi, istirahat ≥ 120 detik pada puasa kering, durasi tahan isometrik), sehingga konsumen dapat memercayai integritasnya.

---

## Keterbatasan dan Disclaimer

Transparansi tentang apa yang **belum** dicakup:

- **ABox bersifat kurasi.** 30 latihan dan 4 persona praktisi merupakan data referensi untuk menguji ontologi, bukan basis data latihan yang lengkap.
- **Dua konsep *gold standard* belum tercakup** (Recall 0,9167): peran otot *stabilizer* dan periodisasi jangka panjang. Keduanya sengaja berada di luar lingkup Tahap 1 dan dicatat untuk tinjauan pakar.
- **Validasi pakar dan pengguna belum dilakukan.** Evaluasi saat ini otomatis dan berbasis proksi. Protokol pakar (Cohen's κ) dan pengguna (SUS) direncanakan untuk Tahap 2–3.
- **Dua artefak, dua reasoner.** HermiT tidak mendukung atom `swrlb:*`, sehingga inti OWL 2 DL dan versi ber-SWRL dipisah. Penalaran Pellet memerlukan puluhan detik dan hanya dibutuhkan saat *build*, bukan saat konsumsi.
- **Parameter adaptasi Ramadan** (mis. batas RPE ≤ 7, istirahat 120–180 detik, pengurangan volume) bersumber dari literatur dan dimodelkan sebagai pengetahuan terstruktur.

> [!CAUTION]
> CASTO adalah artefak riset dan pendidikan. Keluarannya **bukan nasihat medis atau kepelatihan profesional**. Orang dengan cedera, kondisi medis, atau yang berpuasa sebaiknya berkonsultasi dengan tenaga kesehatan atau pelatih bersertifikat sebelum menerapkan program latihan.

---

## Roadmap

- [x] **Tahap 1.** Ontologi latihan kekuatan (OWL 2 DL + SWRL + SHACL), terverifikasi dan tervalidasi.
- [ ] **Tahap 2.** Sistem rekomendasi berbasis ontologi di atas `casto-inferred.ttl`, termasuk penjelasan rekomendasi.
- [ ] **Tahap 3.** Aplikasi bernilai yang memanfaatkan sistem rekomendasi.
- [ ] Evaluasi pakar domain (Cohen's κ) dan studi pengguna (SUS).
- [ ] Perluasan cakupan: peran otot *stabilizer* dan periodisasi jangka panjang.

---

## Metodologi dan Rujukan

**Metodologi.** Noy, N. F. & McGuinness, D. L. (2001). *Ontology Development 101: A Guide to Creating Your First Ontology.* Stanford KSL TR KSL-01-05. Dokumentasi kebutuhan mengikuti templat **ORSD** dari [LOT (OEG-UPM)](https://github.com/oeg-upm/LOT-resources/tree/master/templates%20for%20ORSD).

**Ontologi rujukan** (artefak asli di [`docs/04-references/`](docs/04-references/)):

| Ontologi | Rujukan |
| :--- | :--- |
| **LiFT**, *Linked Fitness Training* | Coladangelo (2022) |
| **OPE**, *Ontology of Physical Exercises* | Foust (2013) |
| **PACO**, *Physical Activity Ontology* | Kim, Mentzer & Taira (2019) |
| **EXMO**, *Exercise Medicine Ontology* | Liu, Shen dkk. (2024) |

**Standar dan kakas.** OWL 2 DL · SWRL · SPARQL 1.1 · SHACL · SKOS · Dublin Core · Schema.org · [Owlready2](https://owlready2.readthedocs.io/) · [RDFLib](https://rdflib.readthedocs.io/) · [pySHACL](https://github.com/RDFLib/pySHACL) · HermiT · Pellet · OOPS! · FOOPS!

---

## Lisensi dan Sitasi

Repositori ini memakai skema dua lisensi:

| Bagian | Lisensi | Berkas |
| :--- | :--- | :--- |
| **Ontologi dan dokumentasi**: `src/ontology/artifacts/`, aturan `.swrl`, kontrak SHACL, kueri SPARQL, `docs/` (kecuali `04-references/`), `assets/` | [**CC BY 4.0**](https://creativecommons.org/licenses/by/4.0/) | [`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0) |
| **Kode sumber**: `src/**/*.py`, `requirements.txt` | [**MIT**](https://opensource.org/license/mit) | [`LICENSE`](LICENSE) |
| **Rujukan pihak ketiga**: [`docs/04-references/`](docs/04-references/) (LiFT, OPE, PACO, EXMO) | Tetap tunduk pada lisensi pemilik aslinya | — |

Dengan CC BY 4.0, Anda bebas memakai dan memodifikasi ontologi, termasuk untuk keperluan komersial, selama mencantumkan atribusi dan menyebutkan perubahan yang dibuat.

Jika Anda memakai CASTO, silakan kutip:

```bibtex
@software{casto2026,
  title   = {{CASTO}: Context-Aware Strength Training Ontology},
  author  = {{Tim Pengembang Ontologi KRR --- CASTO}},
  year    = {2026},
  version = {1.0.0},
  url     = {https://github.com/wibotron/CASTO},
  license = {CC-BY-4.0}
}
```

<div align="center">
<sub>Dikembangkan sebagai Tugas Besar Knowledge Representation &amp; Reasoning · Pemelihara: <a href="https://github.com/wibotron">@wibotron</a></sub>
</div>