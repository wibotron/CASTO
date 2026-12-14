# Ontology Requirements Specification Document (ORSD) — CASTO

> **Templat Acuan Resmi:** Diadaptasi penuh dari templat ORSD resmi *Ontology Engineering Group (OEG-UPM)* — [`oeg-upm/LOT-resources/templates for ORSD`](https://github.com/oeg-upm/LOT-resources/tree/master/templates%20for%20ORSD) (Santana & Poveda; Poveda-Villalón dkk., 2022).

| Metadata Dokumen | Keterangan |
| :--- | :--- |
| **Nama Ontologi** | *Context-Aware Strength Training Ontology* (**CASTO**) — Ontologi Latihan Kekuatan Peka Konteks |
| **IRI & Prefix** | `https://purl.org/casto/ontology#` (`casto:`) — Versi `1.0.0` (`https://purl.org/casto/ontology/1.0.0`) |
| **Author(s)** | Tim Pengembang Ontologi KRR — CASTO |
| **Creation Date** | 2026-12-07 |
| **Modification Date** | 2026-12-14 |
| **Project(s) Related** | Tugas Besar *Knowledge Representation & Reasoning (KRR)* — Tahap 1: Pengembangan Ontologi Latihan Kekuatan (Fondasi Sistem Rekomendasi Tahap 2 & Aplikasi Tahap 3) |

---

## 1. Purpose (*Tujuan*)

Tujuan utama pengembangan **Context-Aware Strength Training Ontology (CASTO)** adalah membangun model pengetahuan formal berbasis logika deskripsi (*Description Logic*, OWL 2 DL $\mathcal{SROIQ}^{(D)}$) dan aturan inferensi (*DL-safe* SWRL serta pascapenalaran CWA) untuk merepresentasikan domain **latihan kekuatan (*strength training*) secara umum**, dilengkapi lapisan konteks modular yang memodelkan **lingkungan spasial-akustik-peralatan** serta **kondisi fisiologis-temporal praktisi**.

Ontologi ini dirancang secara khusus untuk:
1. Menyediakan kosakata terstandar dan *machine-interpretable* bagi biomekanika latihan kekuatan (pola gerak, peran otot *agonist/synergist/antagonist* yang saling lepas, regio tubuh, sendi, tipe kontraksi, modalitas, peralatan, dan peresepan FITT-VP).
2. Memungkinkan **penalaran deduktif otomatis** mengenai kelayakan latihan, deteksi ketidakcocokan spasial dan kontraindikasi cedera/fisiologis, substitusi gerakan berbasis kesamaan pola gerak dan otot primer, serta strategi adaptasi FITT-VP—termasuk pada dua skenario uji utama: **(a) ruang hunian terbatas seperti kamar indekos** dan **(b) puasa kering siang hari bulan Ramadan**—tanpa membiasakan inti ontologi terhadap kedua skenario tersebut.
3. Menjadi basis pengetahuan (*Knowledge Base*) yang konsisten, terverifikasi SHACL, dan langsung dapat dikonsumsi (*consumable*) melalui SPARQL 1.1 oleh **Sistem Rekomendasi Berbasis Ontologi (Tahap 2)** dan **Aplikasi Akhir (Tahap 3)**.

---

## 2. Scope (*Ruang Lingkup*)

### 2.1 Cakupan Domain (*Domain Coverage*)
- **Dalam cakupan (*In-Scope*):**
  - Entitas inti latihan kekuatan: `ExerciseType`, `StrengthExercise` beserta 11 subkelas terdefinisi (`BodyweightStrengthExercise`, `EquipmentAssistedStrengthExercise`, `CompoundStrengthExercise`, `IsolationStrengthExercise`, `IsotonicStrengthExercise`, `IsometricStrengthExercise`, `CompactSpaceExercise`, `HighImpactOrNoisyExercise`, `FastingFriendlyExercise`, `HighHydrationRiskExercise`, `MultiConstraintSafeExercise`).
  - Anatomi muskuloskeletal relevan: `BodyRegion` (3 regio), `MuscleGroup` (18 kelompok otot), dan `AnatomicalJoint` (7 sendi utama).
  - Taksonomi peralatan berdasarkan portabilitas: `NoEquipment`, `PortableEquipment` (`BodyweightSupportGear`, `ElasticResistanceEquipment`, `CompactFreeWeight`), dan `HeavyOrStationaryEquipment` (`BarbellSystemEquipment` termasuk `Equip_BenchPressStation`, `StationaryMachineEquipment`).
  - Atribut biomekanika & kualitatif: `MovementPattern` (10 pola), `MuscleActionType`, `MovementComplexity`, `ExerciseModality`, `DifficultyLevel`, `SeverityOrIntensityLevel` (kebisingan, benturan, beban metabolik, risiko dehidrasi), `TrainingGoal`, dan `StrengthTrainingOutcome`.
  - Lapisan konteks umum (Modul E): `SpatialEnvironmentContext`, `PhysiologicalTemporalContext`, `TrainingContext` gabungan, dan `AdaptationStrategy` FITT-VP.
  - Praktisi, keselamatan cedera, dan pemrograman FITT-VP: `Practitioner`, `InjuryCondition`, `TrainingProgram`, `TrainingSession`, dan `ExercisePrescription` (termasuk `prescribedHoldDurationSec` untuk latihan isometrik).
- **Di luar cakupan (*Out-of-Scope*):**
  - Latihan aerobik murni, olahraga permainan, dan aktivitas harian non-kekuatan.
  - Anatomi rinci di luar kelompok otot dan sendi utama (tendon, ligamen, tulang).
  - Spesifikasi merek alat, denah geometri ruang rinci, periodisasi jangka panjang (blok/minggu/progresi), diagnosis klinis, nutrisi/suplementasi, serta hukum fikih puasa.
  - Algoritma pemeringkatan (*ranking*) dan antarmuka aplikasi pengguna akhir (cakupan Tahap 2 dan Tahap 3).

### 2.2 Tingkat Granularitas (*Granularity*)
- **Tingkat TBox dan RBox:** 59 kelas (38 primitif, 21 terdefinisi) pada 7 modul puncak saling lepas, 56 properti objek (10 pasang *inverse*, 3 rantai properti, 1 `AllDisjointProperties`), dan 26 properti data fungsional.
- **Tingkat ABox:** 146 individu bernama (seluruh 22 kelompok tercakup `owl:AllDifferent`), meliputi 30 tipe latihan, 18 otot, 7 sendi, 3 regio, 12 peralatan, 35 kosakata terkendali, 6 lingkungan spasial, 5 kondisi fisiologis-temporal, 5 konteks gabungan, 6 strategi adaptasi, 4 cedera, 4 persona praktisi, serta 2 program, 2 sesi, dan 7 preskripsi FITT-VP.

---

## 3. Implementation Language (*Bahasa Implementasi*)

- **Bahasa Formal Inti:** **OWL 2 DL** ($\mathcal{SROIQ}^{(D)}$) pada `casto.owl` dan `casto.ttl` (100% kompatibel dengan HermiT dan Pellet).
- **Bahasa Aturan Deduktif:** **14 aturan konseptual (22 klausa *DL-safe* SWRL)** dengan atom *built-in* `swrlb:*` pada `casto-with-rules.{owl,ttl}` dan `casto_rules.swrl` (dievaluasi oleh Pellet 2.3.1), dilengkapi **2 aturan pascapenalaran *Closed-World*** berbasis SPARQL `CONSTRUCT` untuk ketidaktersediaan alat dan penyaringan rekomendasi bebas cedera (`casto-inferred.{owl,ttl}`).
- **Format Serialisasi Wajib:** **RDF/XML** (`.owl`, format utama) dan **Turtle** (`.ttl`, pendamping setara secara graf).
- **Bahasa Kueri & Validasi Data:** **SPARQL 1.1** untuk pengujian 17 CQ dan kueri verifikasi, serta **SHACL & SHACL-SPARQL** (`casto_shapes.shacl.ttl`) untuk validasi kontrak data tertutup.

---

## 4. Intended End-Users (*Pengguna Akhir yang Dituju*)

- **User 1 — Pengembang Sistem Rekomendasi (Tahap 2) & Aplikasi (Tahap 3):** Mengueri latihan rekomendasi aman (`hasRecommendedExercise`), substitusi kontekstual (`hasContextualSubstitute`), dan adaptasi FITT-VP (`recommendsAdaptation`) melalui SPARQL 1.1.
- **User 2 — Praktisi Latihan Kekuatan Umum & Kontekstual (termasuk mahasiswa di kamar indekos dan praktisi saat puasa Ramadan):** Memperoleh panduan gerakan yang layak ruang dan fisiologi beserta penggantinya.
- **User 3 — Pelatih Kebugaran & Praktisi Kedokteran Olahraga:** Menelusuri alasan deduktif kontraindikasi cedera/fisiologis dan strategi adaptasi FITT-VP.
- **User 4 — Peneliti & Pemelihara Representasi Pengetahuan:** Memakai ulang skema CASTO beserta 84 pemetaan SKOS-nya serta memelihara basis pengetahuan secara berkala.

---

## 5. Intended Uses (*Kegunaan yang Dituju*)

- **Use 1 — Klasifikasi Otomatis Gerakan & Konteks:** Realisasi otomatis 21 kelas terdefinisi (`StrengthExercise`, `CompactSpaceExercise`, `FastingFriendlyExercise`, `MultiConstraintSafeExercise`, `ConstrainedIndoorEnvironment`, `DryFastingDaytimeContext`, `DualConstraintTrainingContext`, dsb.) melalui *reasoner* OWL 2 DL.
- **Use 2 — Penilaian Kelayakan Multi-Konteks & Kontraindikasi:** Penalaran kompatibilitas dimensi ruang, akustik/benturan, ketersediaan alat, batas RPE dan risiko dehidrasi puasa kering, kesesuaian tingkat pengalaman, serta kontraindikasi cedera sendi.
- **Use 3 — Substitusi Latihan & Adaptasi FITT-VP Otomatis:** Inferensi pengganti kontekstual yang menjaga kesamaan pola gerak dan otot primer, serta strategi adaptasi FITT-VP peka sisa waktu menuju rehidrasi.
- **Use 4 — Basis Pengetahuan Tervalidasi bagi Tahap 2:** Penyediaan graf termaterialisasi `casto-inferred.{owl,ttl}` yang konforman 100% terhadap SHACL.
- **Use 5 — Interoperabilitas Semantik Terkendali (*Soft Reuse*):** Penyelarasan semantik (`skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch`) ke LiFT, OPE, PACO, EXMO, NCIt, UBERON, dan GO tanpa `owl:imports`.

---

## 6. Ontology Requirements (*Kebutuhan Ontologi*)

### 6a. Non-Functional Requirements (*Kebutuhan Nonfungsional*)

| ID | Kebutuhan Nonfungsional | Kriteria Pemenuhan dan Cara Verifikasi |
| :--- | :--- | :--- |
| **KNF-01** | **Kemampuan generalisasi dan netralitas konteks** | Tidak ada kelas atau properti inti TBox/RBox yang terikat nama konteks spesifik (kamar indekos, Ramadan, hotel); konteks dimodelkan sebagai individu di Modul E. Diverifikasi via kueri `knf01_neutrality.rq` (0 pelanggaran). |
| **KNF-02** | **Konsistensi logis dan kepatuhan profil OWL 2 DL** | `casto.owl` patuh profil OWL 2 DL, konsisten, dan 0 kelas *unsatisfiable* di HermiT; `casto-with-rules.owl` tetap konsisten dan *decidable* di Pellet; 6/6 uji kontradiksi negatif (`NEG-01`–`NEG-06`) tertangkap. |
| **KNF-03** | **Pemakaian ulang terkendali dan interoperabilitas** | *Soft reuse* (0 `owl:imports`) dengan pemetaan SKOS eksplisit (`exactMatch`, `closeMatch`, `broadMatch`) ke LiFT, OPE, PACO, EXMO, NCIt, UBERON, dan GO (`knf03_skos_alignment.rq`). |
| **KNF-04** | **Kualitas struktural dan anotasi dwibahasa** | 100% kelas dan properti memiliki `rdfs:label` (`@en` & `@id`), `skos:prefLabel`, dan `schema:description`; 0 temuan *pitfall* OOPS! pada P04, P06, P08, P11, P22, dan P36 (`knf04_bilingual_labels.rq` = 0). |
| **KNF-05** | **Serialisasi ganda setara** | RDF/XML (`.owl`) sebagai format utama dan Turtle (`.ttl`) sebagai pendamping, keduanya lolos uji *round-trip* tanpa `rdf:nodeID` numerik ilegal dan setara 100% secara graf. |
| **KNF-06** | **Kontrak integritas data (SHACL)** | Graf termaterialisasi memenuhi 100% *shapes* SHACL dan 4 aturan SHACL-SPARQL lintas entitas pada `casto_shapes.shacl.ttl` (`Conforms: True`, 0 pelanggaran) serta lolos 2 uji negatif SHACL. |
| **KNF-07** | **Modularitas dan keterpeliharaan** | Penambahan konteks uji baru di Modul E menghasilkan `0` perubahan aksioma TBox/RBox inti (`diff = 0`), tetap konsisten di Pellet, dan langsung memicu klasifikasi serta adaptasi otomatis. |

### 6b. Functional Requirements: Competency Questions (CQ-01 sampai CQ-17)

Kebutuhan fungsional dikelompokkan ke dalam **5 Kebutuhan Fungsional (KF-01 sampai KF-05)** yang dijabarkan menjadi **17 *Competency Questions* (CQ-01 sampai CQ-17)**—terdiri atas **7 pertanyaan dasar (CQ-01 sampai CQ-07)** dan **10 pertanyaan kesenjangan bertanda `[GAP]` (CQ-08 sampai CQ-17)** yang tidak dapat dijawab oleh keempat ontologi rujukan.

#### KF-01 — Representasi Biomekanika dan Anatomi (*Kondisi Normal*)
- **CQ-01:** Otot apa saja yang menjadi agonis, sinergis, dan antagonis pada sebuah latihan?
- **CQ-02:** Regio tubuh mana yang ditargetkan sebuah latihan, dihitung dari otot primernya?
- **CQ-03:** Latihan apa saja yang berkontraksi isometrik, beserta pola gerak dan peralatan yang dibutuhkan?

#### KF-02 — Perancangan Program Latihan dan Keselamatan terhadap Cedera (*Kondisi Normal*)
- **CQ-04:** Sesi apa saja yang dimiliki sebuah program, dan apa preskripsi tiap latihan (set, repetisi, RPE, istirahat, tempo, serta durasi tahan isometrik)?
- **CQ-05:** Latihan mana yang sesuai dengan tingkat pengalaman seorang praktisi?
- **CQ-06:** Latihan mana yang dikontraindikasikan bagi praktisi dengan cedera pada sendi tertentu?
- **CQ-07:** Sendi apa yang terdampak oleh sebuah cedera, dan latihan mana yang tidak membebani sendi tersebut?

#### KF-03 — Penalaran Konteks Spasial dan Substitusi Otomatis (**GAP CQs**)
- **CQ-08 `[GAP]`:** Latihan mana yang memenuhi dimensi spasial (luas lantai dan tinggi plafon) sebuah ruang?
- **CQ-09 `[GAP]`:** Latihan mana yang tidak kompatibel secara spasial dengan sebuah ruang, dan melampaui batas apa (luas lantai, plafon, kebisingan, benturan, atau ketidaktersediaan alat)?
- **CQ-10 `[GAP]`:** Latihan mana yang memenuhi batas kebisingan dan benturan lantai serta ketersediaan alat sebuah ruang?
- **CQ-11 `[GAP]`:** Apa pengganti sebuah latihan yang tidak cocok dengan ruang, dengan pola gerak dan otot primer yang sama?

#### KF-04 — Penalaran Konteks Fisiologis Puasa Kering (**GAP CQs**)
- **CQ-12 `[GAP]`:** Latihan mana yang dikontraindikasikan secara fisiologis pada puasa kering?
- **CQ-13 `[GAP]`:** Latihan mana yang kompatibel secara fisiologis dengan sebuah kondisi puasa (RPE dan risiko dehidrasi dalam ambang)?
- **CQ-14 `[GAP]`:** Strategi adaptasi FITT-VP apa yang berlaku pada kondisi puasa kering, dan bagaimana bedanya antara tengah hari (`> 3,0` jam menuju berbuka) dan menjelang berbuka (`≤ 1,5` jam)?
- **CQ-15 `[GAP]`:** Bagaimana batas RPE, risiko dehidrasi, dan durasi sesi berubah antara tengah hari puasa, menjelang berbuka, dan sesudah berbuka?

#### KF-05 — Integrasi Multikonteks dan Keterpakaian Sistem Rekomendasi (**GAP CQs**)
- **CQ-16 `[GAP]`:** Latihan mana yang layak sekaligus untuk ruang sempit dan puasa kering tengah hari?
- **CQ-17 `[GAP]`:** Latihan mana yang menjadi kandidat/rekomendasi bagi seorang praktisi (sesuai tujuan, kemahiran, dan konteks aktif) setelah kontraindikasi cedera disaring?

---

## 7. Pre-Glossary of Terms (*Pra-Glosarium Istilah*)

### 7a. Terms from Competency Questions + Frequency

| Istilah (*Term*) | Frekuensi | Istilah (*Term*) | Frekuensi |
| :--- | :---: | :--- | :---: |
| Latihan / Latihan kekuatan (*Strength Exercise*) | 16 | Otot agonis / sinergis / antagonis | 4 |
| Konteks / Ruang / Puasa kering (*Context*) | 12 | Pola gerak (*Movement Pattern*) | 4 |
| Kompatibel / Layak / Memenuhi (*Suitable*) | 7 | Peralatan (*Equipment*) | 4 |
| Kontraindikasi (*Contraindicated*) | 5 | Cedera / Sendi (*Injury / Joint*) | 4 |
| RPE / Risiko dehidrasi / Durasi sesi | 5 | Praktisi / Tingkat pengalaman | 4 |
| Luas lantai / Tinggi plafon (*Dimensions*) | 4 | Program / Sesi / Preskripsi FITT-VP | 3 |
| Kebisingan / Benturan (*Noise / Impact*) | 3 | Strategi adaptasi (*AdaptationStrategy*) | 2 |
| Pengganti / Substitusi (*Substitute*) | 2 | Regio tubuh / Kontraksi isometrik | 2 |

### 7b. Terms from Expected Answers + Frequency

| Istilah Jawaban (*Answer Term*) | Frekuensi | Istilah Jawaban (*Answer Term*) | Frekuensi |
| :--- | :---: | :--- | :---: |
| *Bodyweight / Resistance Band / Dumbbell* | 10 | *Low Noise / Low Impact / Low Hydration Risk* | 8 |
| *Push / Pull / Squat / Hip Hinge / Core* | 8 | *Compound / Isolation / Isometric / Isotonic* | 6 |
| *Pectoralis / Quadriceps / Gluteus / Latissimus* | 6 | *Upper Body / Lower Body / Core Region* | 4 |
| *Lumbar Spine / Knee / Shoulder / Wrist* | 4 | *Reduce Volume 30% / Cap RPE ≤ 7 / Rest 120s* | 4 |
| *Sets / Reps / RestSec / Tempo / HoldSec* | 3 | *Recommended vs Raw Candidate Exercise* | 3 |

### 7c. Objects (*Objek / Individu Kunci*)

`Ex_BarbellBackSquat`, `Ex_ConventionalBarbellDeadlift`, `Ex_BarbellBenchPress`, `Ex_StandardPushUp`, `Ex_InclinePushUp`, `Ex_PikePushUp`, `Ex_BodyweightSquat`, `Ex_IsometricWallSit`, `Ex_GluteBridge`, `Ex_ForearmPlank`, `Ex_DeadBugCoreHold`, `Ex_DoorframePullUp`, `Ex_ResistanceBandSeatedRow`, `Ex_ResistanceBandChestPress`, `Ex_ResistanceBandRomanianDeadlift`, `Ex_DumbbellGobletSquat`, `Ex_DumbbellFloorPress`, `Ex_DumbbellHammerCurl`, `Ex_HighIntensityBurpee`, `Ex_JumpSquat`, `Equip_BenchPressStation`, `Env_CommercialGym`, `Env_HomeGymGarage`, `Env_BoardingRoom_Minimal`, `Env_BoardingRoom_BodyweightOnly`, `Env_HotelRoom_Travel`, `Env_OutdoorCalisthenicsPark`, `Phys_NormalFedHydrated`, `Phys_RamadanDaytime_Midday`, `Phys_RamadanDaytime_PreIftar`, `Phys_RamadanPostIftar_Evening`, `Phys_IntermittentFastingHydrated`, `Ctx_BoardingRoom_RamadanMidday`, `Ctx_BoardingRoomBodyweight_RamadanPreIftar`, `Practitioner_Budi_GymNormal`, `Practitioner_Rina_GymKneeInjury`, `Practitioner_Andi_KosRamadanMidday`, `Practitioner_Fajar_KosRamadanPreIftar`, `Injury_LowerBackLumbarStrain`, `Injury_KneePatellofemoralPain`, `Adapt_ReduceVolume30Pct`, `Adapt_CapRPEAt7`, `Adapt_ExtendRestInterval120s`, `Adapt_AvoidHighSweatMiddayWindow`, `Adapt_PreIftarModerateWindow`, `Adapt_ControlledTempoLowNoise`.
