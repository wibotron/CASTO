# Panduan Arah Pengerjaan, Pemahaman, dan Eksekusi (*Running Guide*) — Tahap 1 Ontologi CASTO

Dokumen ini disusun sebagai panduan terstruktur dan mudah dipahami (*readable & understandable*) agar pengembang, dosen penguji, maupun pembaca dapat memahami **arsitektur konseptual CASTO**, **arah pengerjaan Tahap 1 dari awal hingga evaluasi**, **cara menjalankan seluruh skrip (*running guide*)**, **cara memeriksa ontologi pada Protégé Desktop**, serta **cara mengonsumsi graf hasil materialisasi pada Sistem Rekomendasi Tahap 2**.

---

## 1. Memahami CASTO dalam 5 Menit (*Conceptual Overview*)

### 1.1 Apa yang Dibangun pada Tahap 1?

Pada Tahap 1 kita membangun **CASTO — *Context-Aware Strength Training Ontology*** (`https://purl.org/casto/ontology#`, prefiks `casto:`, versi `1.0.0`), yakni ontologi formal berprofil **OWL 2 DL** ($\mathcal{SROIQ}^{(D)}$) yang diperkaya **14 aturan konseptual (22 klausa *DL-safe* SWRL)** dan **2 aturan pascapenalaran *Closed-World* (SPARQL `CONSTRUCT`)** untuk domain **latihan kekuatan (*strength training*)**.

| Komponen Formal | Makna Keilmuan (*Ontology Engineering*) | Wujud Nyata pada CASTO |
| :--- | :--- | :--- |
| **TBox** (*Terminological Box*) | Skema konsep, taksonomi `rdfs:subClassOf`, kelas terdefinisi `owl:equivalentClass`, serta aksioma saling lepas `owl:AllDisjointClasses`. | 7 modul ortogonal (59 kelas: 38 primitif dan 21 terdefinisi), mis. `StrengthExercise`, `EquipmentAssistedStrengthExercise`, `CompactSpaceExercise`, `FastingFriendlyExercise`, `MultiConstraintSafeExercise`, `ConstrainedIndoorEnvironment`, `DryFastingDaytimeContext`. |
| **RBox** (*Role Box*) | Hierarki properti, domain & range, karakteristik relasi (*functional*, *inverse*, `owl:AllDisjointProperties`), dan rantai properti (`owl:propertyChainAxiom`). | 56 properti objek (10 pasang *inverse*, 3 rantai properti, dan 1 `AllDisjointProperties` peran otot) serta 26 properti data fungsional (luas $\text{m}^2$, plafon $\text{m}$, RPE, durasi puasa, durasi tahan isometrik, dsb.). |
| **ABox** (*Assertional Box*) | Fakta konkret individu bernama beserta aksioma pembedaan individu (`owl:AllDifferent`) untuk mengatasi ketiadaan *Unique Name Assumption* (No-UNA). | 146 individu bernama (seluruh 22 kelompok tercakup `owl:AllDifferent`): 30 latihan, 18 otot, 7 sendi, 3 regio, 12 peralatan, 35 kosakata terkendali, 6 lingkungan fisik, 5 kondisi fisiologis, 5 konteks gabungan, 6 strategi adaptasi, 4 cedera, 4 praktisi, 2 program, 2 sesi, dan 7 preskripsi FITT-VP. |
| **Rule Base** (*DL-Safe* SWRL + CWA SPARQL) | Aturan implikasi perbandingan numerik (*Open-World*) dipadukan penyaringan negasi-sebagai-kegagalan (*Closed-World*). | 22 klausa *DL-safe* SWRL (`R1`–`R14`, termasuk `R6a`–`R6d` dan `R10a`–`R10f`) pada Pellet + 2 aturan `CONSTRUCT` SPARQL (`P1` ketidaktersediaan alat & substitusi; `P2` penyaringan cedera ke `isRecommendedExerciseFor`). |

### 1.2 Prinsip Pemisahan Perhatian (*Separation of Concerns*, SoC)

Ketentuan proyek mewajibkan CASTO menangani **kamar indekos** dan **siang hari bulan Ramadan** tanpa mengubah inti ontologi menjadi spesifik konteks. Solusi arsitektural CASTO memisahkan pengetahuan menjadi empat lapisan:

![Arsitektur Konseptual Berlapis Ontologi CASTO](../assets/casto-architecture.png)

- **Lapisan Inti (Modul A–D, F, G):** Hanya menyimpan fakta biomekanis dan fisik intrinsik gerakan (`targetsPrimaryMuscle`, `requiredFloorAreaSqm`, `requiredCeilingClearanceM`, `defaultRPE`, `hasNoiseLevel`, `hasImpactLevel`, `hasHydrationRisk`, `placesHighStressOnJoint`). Kueri `knf01_neutrality.rq` membuktikan `0` istilah konteks spesifik di dalam TBox/RBox inti.
- **Lapisan Konteks Umum (Modul E):** `SpatialEnvironmentContext` dan `PhysiologicalTemporalContext` memodelkan konteks apa pun melalui atribut kuantitatif universal. Kamar indekos (`Env_BoardingRoom_Minimal`) dan puasa siang Ramadan (`Phys_RamadanDaytime_Midday`) adalah individu ABox biasa, sejajar dengan kamar hotel (`Env_HotelRoom_Travel`), taman terbuka (`Env_OutdoorCalisthenicsPark`), dan puasa intermiten 16:8 (`Phys_IntermittentFastingHydrated`).
- **Lapisan Penalaran Hibrida (OWA → CWA):** Hubungan kelayakan, kontraindikasi, substitusi, dan adaptasi diturunkan otomatis oleh *reasoner* tanpa *hardcode* manual.

### 1.3 Mengapa Ada 3 Pasang Artefak Ontologi (`casto`, `casto-with-rules`, `casto-inferred`)?

1. **`casto.owl` & `casto.ttl` (Ontologi Dasar OWL 2 DL — 4.184 tripel):** Tidak memuat atom *built-in* `swrlb:*` sehingga **100% kompatibel dengan HermiT** (HermiT tidak mendukung `swrlb:*`). Sudah mengeksekusi klasifikasi otomatis seluruh 21 kelas terdefinisi dan 3 rantai properti.
2. **`casto-with-rules.owl` & `casto-with-rules.ttl` (OWL 2 DL + 22 Klausa SWRL — 5.226 tripel):** Menyisipkan seluruh aturan perbandingan numerik dan pola gabungan dari sumber tunggal `SWRL_RULE_SPECS` (yang juga menghasilkan `rules/casto_rules.swrl`). Dievaluasi penuh oleh **Pellet 2.3.1**.
3. **`casto-inferred.owl` & `casto-inferred.ttl` (Graf Termaterialisasi Penuh — 7.323 tripel, `+2.097` baru):** Berisi seluruh fakta asal, deduksi Pellet, penutupan hierarki RDFS, dan hasil pascapenalaran CWA (`isSpatiallyIncompatibleWith` akibat alat tak tersedia dan `isRecommendedExerciseFor` bebas kontraindikasi cedera). Seluruh *blank node* telah disanitasi menjadi NCName valid (T-01), sehingga kedua format lulus uji *round-trip* 100% dan langsung dapat dikueri dalam milidetik oleh Tahap 2 tanpa memanggil *Java reasoner* saat *runtime*.

---

## 2. Arah Pengerjaan End-to-End Tahap 1 (*Development Roadmap*)

![Alur Pipeline Rekayasa, Penalaran, dan Evaluasi Ontologi CASTO](../assets/casto-reasoning-pipeline.png)

Alur pengerjaan mengikuti **Ontology Development 101 (OD101)** yang dipadukan dengan templat **LOT ORSD (OEG-UPM)** serta urutan evaluasi pada `docs/01-context/01-requirements.md`:

| Tahap | Kegiatan Utama | Berkas Input / Skrip | Keluaran Utama |
| :---: | :--- | :--- | :--- |
| **1** | Studi literatur & inspeksi 4 ontologi rujukan (LiFT, OPE, PACO, EXMO) | `docs/04-references/*` | [`docs/01-context/02-literature-review.md`](./01-context/02-literature-review.md) |
| **2** | Spesifikasi kebutuhan ORSD (KF-01–KF-05, KNF-01–KNF-07, 17 CQs) | `docs/01-context/01-requirements.md` | [`docs/02-abstractions/01a-orsd.md`](./02-abstractions/01a-orsd.md), [`ORSD-CASTO.tex`](./03-reports/ORSD-CASTO.tex) |
| **3** | Pembangunan TBox, RBox, 21 kelas terdefinisi, ABox, & SKOS *soft reuse* | `src/ontology/config.py`, `src/ontology/build_ontology.py` | `src/ontology/artifacts/casto.{owl,ttl}` |
| **4** | Injeksi 22 klausa SWRL, penalaran Pellet, sanitasi BNode, & pascapenalaran CWA | `src/ontology/rules/apply_rules.py` | `casto_rules.swrl`, `casto-with-rules.{owl,ttl}`, `casto-inferred.{owl,ttl}` |
| **5** | Verifikasi (Round-Trip, Profil OWL 2 DL, HermiT, Pellet, 6 Uji Negatif, KNF-01/07, OOPS!, Metrik, FAIR) | `src/ontology/evaluation/verify_ontology.py` | [`01-verification-report.md`](./03-reports/01-verification-report.md), `verification_results.json` |
| **6** | Pengujian 17 CQ SPARQL, kueri anomali, pySHACL (+ 4 SHACL-SPARQL T-08), *Gold Standard*, & proksi tugas | `src/ontology/evaluation/validate_ontology.py`, `shapes/casto_shapes.shacl.ttl`, `sparql/*.rq` | [`02-validation-cq-report.md`](./03-reports/02-validation-cq-report.md), `validation_results.json` |
| **7** | Dokumentasi lengkap, diagram arsitektur, & generasi PDF resmi | `docs/02-abstractions/01-ontology.md`, `src/ontology/generate_reports.py` | `assets/casto-*.{svg,png}`, `ORSD-CASTO.pdf`, `Laporan-Utama-Tahap1-Ontologi-CASTO.pdf` |

---

## 3. Struktur Direktori Proyek

```text
TUBES_KRR_ONTOLOGY-DEVELOPMENT/
├── README.md                                          # Ringkasan eksekutif & quick-start
├── assets/
│   ├── casto-architecture.{svg,png}                   # Diagram arsitektur berlapis CASTO
│   └── casto-reasoning-pipeline.{svg,png}             # Diagram pipeline rekayasa & evaluasi
├── docs/
│   ├── GUIDE-TAHAP-1.md                               # Panduan arah pengerjaan & running guide (dokumen ini)
│   ├── 01-context/
│   │   ├── 00-concept-understanding.md                # Landasan formal KRR & ontologi
│   │   ├── 01-requirements.md                         # Spesifikasi tugas besar & kerangka evaluasi
│   │   └── 02-literature-review.md                    # Tinjauan pustaka & gap analysis 4 rujukan
│   ├── 02-abstractions/
│   │   ├── 01-ontology.md                             # Dokumentasi lengkap CASTO (OD101, SWRL, Evaluasi, Tech Stack)
│   │   └── 01a-orsd.md                                # ORSD resmi format LOT (Markdown)
│   ├── 03-reports/
│   │   ├── 01-verification-report.md                  # Laporan verifikasi otomatis
│   │   ├── 02-validation-cq-report.md                 # Laporan pengujian 17 CQ, SHACL, & validasi empiris
│   │   ├── verification_results.json                  # Bukti mesin (JSON) verifikasi
│   │   ├── validation_results.json                    # Bukti mesin (JSON) CQ/SHACL/validasi
│   │   ├── ORSD-CASTO.tex / ORSD-CASTO.pdf            # Artefak resmi ORSD (LaTeX & PDF)
│   │   └── Laporan-Utama-Tahap1-Ontologi-CASTO.pdf    # Laporan Utama terstruktur Tahap 1 (PDF)
│   └── 04-references/                                 # Artefak asli 4 ontologi rujukan (LiFT, OPE, PACO, EXMO)
└── src/
    └── ontology/
        ├── config.py                                  # Sumber kebenaran tunggal IRI, prefiks, metadata, & path CASTO
        ├── requirements.txt                           # Dependensi Python (rdflib, owlready2, pyshacl, markdown)
        ├── build_ontology.py                          # Pembangun ontologi dasar OWL 2 DL (casto.owl & casto.ttl)
        ├── run_all.py                                 # Orkestrator 1-perintah seluruh pipeline Tahap 1
        ├── generate_reports.py                        # Generator PDF ORSD & Laporan Utama (Headless Chrome/Edge)
        ├── artifacts/
        │   ├── casto.owl / casto.ttl                  # Ontologi dasar OWL 2 DL (HermiT-compatible)
        │   ├── casto-with-rules.owl / .ttl            # Ontologi dasar + 22 klausa SWRL (Pellet-compatible)
        │   └── casto-inferred.owl / .ttl              # Graf termaterialisasi Pellet + CWA (siap Tahap 2)
        ├── rules/
        │   ├── apply_rules.py                         # Sumber tunggal SWRL_RULE_SPECS + Pellet + CWA CONSTRUCT
        │   └── casto_rules.swrl                       # Spesifikasi 22 klausa SWRL (auto-generated)
        └── evaluation/
            ├── verify_ontology.py                     # Suite verifikasi (Round-Trip, Profile, HermiT, Pellet, 6 Neg, KNF-01/07, OOPS!, FAIR)
            ├── validate_ontology.py                   # Suite CQ, SHACL (+2 Neg), Gold-Standard, & Task Proxy
            ├── shapes/casto_shapes.shacl.ttl          # Kontrak SHACL + 4 SHACL-SPARQL lintas entitas (T-08)
            └── sparql/
                ├── cq01.rq ... cq17.rq                # 17 kueri Competency Questions (selaras 1-ke-1 dengan 01-ontology.md)
                ├── knf01_neutrality.rq                # Audit netralitas konteks inti (0 pelanggaran)
                ├── knf03_skos_alignment.rq            # Audit 84 pemetaan SKOS (exact/close/broad)
                ├── knf04_bilingual_labels.rq          # Audit kelengkapan anotasi dwibahasa (0 pelanggaran)
                └── verify_no_anomalies.rq             # Kueri pelanggaran keselamatan & logika gaya robot verify (0 pelanggaran)
```

---

## 4. Panduan Eksekusi (*Running Guide* — Windows PowerShell)

### 4.1 Prasyarat Sistem

1. **Python 3.10+** (terverifikasi pada Python `3.14.3`).
2. **Java Runtime Environment (JRE/JDK 11+)** tersedia pada `PATH` — pastikan `java -version` berjalan (diperlukan oleh Owlready2 untuk HermiT dan Pellet).
3. **Google Chrome atau Microsoft Edge** (hanya diperlukan bila menjalankan `--with-pdfs` untuk regenerasi PDF).

### 4.2 Persiapan Lingkungan Virtual

Buka PowerShell pada akar repositori (`D:\TUBES_KRR_ONTOLOGY-DEVELOPMENT`):

```powershell
# 1. Cek ketersediaan Python dan Java
python --version
java -version

# 2. Buat virtual environment (lewati bila folder .venv sudah ada)
python -m venv .venv

# 3. Instal pustaka Web Semantik
.\.venv\Scripts\pip.exe install -r src\ontology\requirements.txt
```

### 4.3 Menjalankan Seluruh Pipeline dalam Satu Perintah (*Recommended*)

Perintah berikut menjalankan tahap 1 hingga 5 secara berurutan (estimasi durasi total ~2–3 menit karena Pellet dijalankan untuk materialisasi, verifikasi penuh, dan eksperimen modularitas KNF-07):

```powershell
# Menjalankan Build -> SWRL/Pellet+CWA -> Verifikasi -> Validasi -> Generasi PDF
.\.venv\Scripts\python.exe src\ontology\run_all.py --with-pdfs
```

*(Hilangkan `--with-pdfs` bila hanya ingin membangun artefak ontologi dan menjalankan seluruh pengujian tanpa mencetak ulang berkas PDF.)*

### 4.4 Menjalankan Secara Modular (Per Tahap)

Berguna saat mengembangkan atau men-*debug* komponen tertentu:

```powershell
# Tahap 1: Bangun ontologi dasar OWL 2 DL -> artifacts/casto.{owl,ttl}
.\.venv\Scripts\python.exe src\ontology\build_ontology.py

# Tahap 2: Hasilkan casto_rules.swrl, suntikkan 22 klausa SWRL, jalankan Pellet + CWA
#          -> artifacts/casto-with-rules.{owl,ttl} & artifacts/casto-inferred.{owl,ttl}
.\.venv\Scripts\python.exe src\ontology\rules\apply_rules.py

# Tahap 3: Jalankan Suite Verifikasi (Round-Trip, Profil, HermiT, Pellet, 6 Neg, KNF-01/07, OOPS!, FAIR)
.\.venv\Scripts\python.exe src\ontology\evaluation\verify_ontology.py

# Tahap 4: Jalankan Suite CQ, SHACL (+2 Neg), Gold-Standard, & Proksi Tugas
.\.venv\Scripts\python.exe src\ontology\evaluation\validate_ontology.py

# Tahap 5: Regenerasi ORSD-CASTO.pdf dan Laporan-Utama-Tahap1-Ontologi-CASTO.pdf
.\.venv\Scripts\python.exe src\ontology\generate_reports.py
```

### 4.5 Memahami Tanda Keberhasilan Eksekusi

Eksekusi dinyatakan berhasil penuh apabila muncul keluaran berikut:
- `ALL CASTO STAGE 1 PIPELINE STEPS COMPLETED SUCCESSFULLY!` (exit code `0`).
- Pada `verify_ontology.py`: Round-Trip `PASS` (0 `rdf:nodeID` ilegal pada ketiga pasang `.owl`/`.ttl`), Profile `PASS`, HermiT `Consistent=True` (`0` unsatisfiable), Pellet `Consistent=True`, `NEG-01` s.d. `NEG-06` `PASS`, `KNF-01=PASS`, `KNF-07=PASS (TBox diff=0)`, semua pitfall OOPS! `PASS`, dan `FAIR Readiness: 100.0%`.
- Pada `validate_ontology.py`: `17/17` CQ `PASS`, `Anomalies=0 (PASS)`, `BilingualMissing=0 (PASS)`, `SKOS=84 (PASS)`, `SHACL Conforms=True` + `SHACL-NEG-01/02 PASS`, `Safety Violations=0`.

---

## 5. Panduan Inspeksi Interaktif pada Protégé Desktop

Untuk pemeriksaan visual, penelusuran hierarki, maupun pengujian *DL Query* pada **Protégé 5.6+**:

1. **Inspeksi Ontologi Dasar dengan HermiT (`casto.owl`):**
   - Buka `File → Open...` → pilih `src/ontology/artifacts/casto.owl`.
   - Aktifkan `Reasoner → HermiT` → klik `Reasoner → Start reasoner`.
   - Buka tab **Entities → Classes (Inferred)**: pastikan **0 kelas berwarna merah (*unsatisfiable*)** dan seluruh 21 kelas terdefinisi (`StrengthExercise`, `EquipmentAssistedStrengthExercise`, `CompactSpaceExercise`, `FastingFriendlyExercise`, `MultiConstraintSafeExercise`, `ConstrainedIndoorEnvironment`, `DryFastingDaytimeContext`, `DualConstraintTrainingContext`, dsb.) berisi individu terrealisasi (latar kuning).
   - Buka tab **DL Query** → ketik `CompactSpaceExercise and FastingFriendlyExercise` (centang *Instances*) → akan menampilkan 18 latihan aman kendala ganda.
2. **Inspeksi Aturan SWRL dengan Pellet / SWRLTab (`casto-with-rules.owl`):**
   - Buka `src/ontology/artifacts/casto-with-rules.owl`.
   - Jalankan `Reasoner → Pellet → Start reasoner` (atau buka `Window → Tabs → SWRLTab` untuk melihat seluruh 22 klausa `R1`–`R14`).
   - Pada tab **Individuals**, pilih `Ctx_BoardingRoom_RamadanMidday` untuk melihat properti terinferensi `hasSuitableExercise` dan `recommendsAdaptation`, atau pilih `Ex_BarbellBackSquat` untuk melihat `hasContextualSubstitute`.
3. **Menjalankan Kueri SPARQL pada Graf Termaterialisasi (`casto-inferred.owl` atau `.ttl`):**
   - Buka `src/ontology/artifacts/casto-inferred.owl` (kini 100% sahih secara RDF/XML NCName).
   - Buka tab **SPARQL Query** → salin isi berkas mana pun dari `src/ontology/evaluation/sparql/cq01.rq` hingga `cq17.rq` → klik **Execute**.

---

## 6. Cara Memperluas CASTO Tanpa Mengubah Inti (Panduan Pemeliharaan)

- **Menambah Konteks Lingkungan atau Fisiologis Baru:** Tambahkan individu baru pada seksi `10. CONTEXT INDIVIDUALS` di [`src/ontology/build_ontology.py`](../src/ontology/build_ontology.py) (cukup memakai kelas `IndoorEnvironment` / `OutdoorEnvironment`, `PhysiologicalTemporalContext`, dan `TrainingContext`) beserta grup `AllDifferent`-nya, lalu jalankan `run_all.py`. Tidak perlu mengubah satu pun kelas TBox atau aturan SWRL.
- **Menambah Gerakan Latihan Baru:** Tambahkan entri kamus baru pada `exercises_data` di `build_ontology.py` (pastikan otot primer, sinergis, dan antagonis saling lepas agar patuh `AllDisjointProperties`), lalu jalankan `run_all.py`. HermiT/Pellet otomatis mengklasifikasikannya dan `pySHACL` otomatis memverifikasi kelengkapan seluruh atributnya.
- **Mengubah atau Menambah Aturan SWRL:** Sunting hanya `SWRL_RULE_SPECS` pada [`src/ontology/rules/apply_rules.py`](../src/ontology/rules/apply_rules.py). Saat `apply_rules.py` dijalankan, `casto_rules.swrl` akan diperbarui secara otomatis.

---

## 7. Kontrak Keterpakaian (*Consumability Contract*) untuk Sistem Rekomendasi Tahap 2

Sistem Rekomendasi (Tahap 2) dapat langsung memanfaatkan CASTO melalui kontrak antarmuka berikut:

1. **Berkas Konsumsi Utama:** Muat `src/ontology/artifacts/casto-inferred.ttl` ke `rdflib.Graph` (untuk prototipe lokal) atau *triplestore* terindeks seperti Apache Jena Fuseki / GraphDB (untuk layanan produksi).
2. **Jaminan Integritas Data:** Seluruh entitas telah lolos 100% `casto_shapes.shacl.ttl` (termasuk kepatuhan batas RPE, durasi sesi, istirahat ≥ 120 detik saat puasa kering, dan durasi tahan isometrik).
3. **Properti Kueri Kunci bagi Tahap 2 (lihat `cq11.rq`, `cq14.rq`, dan `cq17.rq`):**
   - `casto:hasRecommendedExercise` — daftar latihan rekomendasi akhir yang sudah memenuhi tujuan, tingkat kemahiran, ruang, kondisi fisiologis, **dan bebas kontraindikasi cedera** (hasil pascapenalaran CWA T-03).
   - `casto:hasCandidateExercise` — kandidat mentah OWA sebelum penyaringan cedera (berguna untuk fitur penjelasan *"mengapa gerakan X disaring keluar"* bersama `casto:hasContraindicatedExercise`).
   - `casto:hasContextualSubstitute` — pengganti otomatis berpola gerak dan otot primer sama apabila latihan favorit pengguna tidak kompatibel dengan ruangnya.
   - `casto:recommendsAdaptation` — daftar modifikasi FITT-VP otomatis (pengurangan volume, batas RPE, perpanjangan istirahat, kontrol tempo) sesuai konteks aktif.
