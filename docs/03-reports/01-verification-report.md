# Laporan Verifikasi Ontologi CASTO (*Ontology Verification Report*)

- **Tanggal Eksekusi:** 2026-12-14 09:48:37
- **Ontologi Target:** Context-Aware Strength Training Ontology (CASTO) (`casto:`, versi `1.0.0`)
- **Status Verifikasi Keseluruhan:** **LULUS (PASS)**

---

## 1. Sintaks, *Well-Formedness*, dan Uji *Round-Trip* (KNF-05 & T-01)

| Artefak | RDF/XML (`.owl`) | Turtle (`.ttl`) | `rdf:nodeID` Numerik Ilegal | Tripel OWL / TTL | Ground & BNode Setara | Status |
| :--- | :--- | :--- | ---: | :---: | :---: | :---: |
| `core` | `src/ontology/artifacts/casto.owl` | `src/ontology/artifacts/casto.ttl` | 0 | 4184 / 4184 | Ya | **PASS** |
| `with_rules` | `src/ontology/artifacts/casto-with-rules.owl` | `src/ontology/artifacts/casto-with-rules.ttl` | 0 | 5226 / 5226 | Ya | **PASS** |
| `inferred` | `src/ontology/artifacts/casto-inferred.owl` | `src/ontology/artifacts/casto-inferred.ttl` | 0 | 7323 / 7323 | Ya | **PASS** |

## 2. Kesesuaian Profil OWL 2 DL dan *Soft Reuse* (KNF-02 & KNF-03)

- **Profil Target:** `OWL 2 DL (SROIQ(D))`
- **Pelanggaran Konstruktor Profil:** `0` (**PASS**)
- **Jumlah `owl:imports` (*Soft Reuse*):** `0` (bebas *import bloat*)
- **Properti Non-Sederhana (*Property Chains*):** `hasContraindicatedExercise, sessionContainsExerciseType, targetsBodyRegion` (tidak dipakai pada restriksi fungsional/kardinalitas)

---

## 3. Ringkasan Metrik Struktural Ontologi

| Metrik Struktural | Nilai |
| :--- | ---: |
| Total Kelas (*OWL Classes*) | 59 (38 primitif, 21 terdefinisi) |
| Kedalaman Taksonomi (Maks / Rata-Rata) | 4 / 2.42 |
| *Branching Factor* Rata-Rata | 3.25 |
| Properti Objek | 56 (10 pasang *inverse*, 3 rantai properti) |
| Properti Data | 26 |
| Individu Bernama (ABox) | 146 |
| Aksioma `owl:AllDisjointClasses` / `owl:AllDisjointProperties` | 7 / 1 |
| Aksioma `owl:AllDifferent` | 22 (cakupan penuh seluruh kelompok individu) |
| Aturan *DL-Safe* SWRL + Pascapenalaran CWA | 14 aturan konseptual (22 klausa SWRL) + 2 CWA SPARQL |
| Pemetaan SKOS (`exactMatch` / `closeMatch` / `broadMatch`) | 84 (22 / 59 / 3) |
| *Relationship Richness* / *Attribute Richness* / *Inheritance Richness* | 0.519 / 0.441 / 0.881 |
| *Annotation Richness* (anotasi per entitas skema) | 6.0 |
| Tripel RDF Dasar (`casto.ttl`) | 4184 |
| Tripel RDF + Aturan (`casto-with-rules.ttl`) | 5226 |
| Tripel RDF Termaterialisasi (`casto-inferred.ttl`) | 7323 (**+2097 tripel baru**) |

---

## 4. Konsistensi, *Satisfiability*, dan Klasifikasi OWL 2 DL — HermiT

- **Artefak Diuji:** `src/ontology/artifacts/casto.owl`
- **Konsistensi Global:** **KONSISTEN (PASS)**
- **Kelas *Unsatisfiable* ($\equiv \bot$):** `0`
- **Waktu Penalaran HermiT:** `3.672 detik`

| Kelas Terdefinisi (`owl:equivalentClass`) | Jumlah Individu | Contoh Individu |
| :--- | ---: | :--- |
| `casto:StrengthExercise` | 30 | Ex_BarbellBackSquat, Ex_BarbellBenchPress, Ex_BarbellBentOverRow, Ex_BodyweightSquat ... |
| `casto:BodyweightStrengthExercise` | 10 | Ex_BodyweightSquat, Ex_DeadBugCoreHold, Ex_ForearmPlank, Ex_GluteBridge ... |
| `casto:EquipmentAssistedStrengthExercise` | 20 | Ex_BarbellBackSquat, Ex_BarbellBenchPress, Ex_BarbellBentOverRow, Ex_BulgarianSplitSquat ... |
| `casto:CompoundStrengthExercise` | 28 | Ex_BarbellBackSquat, Ex_BarbellBenchPress, Ex_BarbellBentOverRow, Ex_BodyweightSquat ... |
| `casto:IsolationStrengthExercise` | 2 | Ex_DumbbellHammerCurl, Ex_ResistanceBandBicepsCurl |
| `casto:IsotonicStrengthExercise` | 27 | Ex_BarbellBackSquat, Ex_BarbellBenchPress, Ex_BarbellBentOverRow, Ex_BodyweightSquat ... |
| `casto:IsometricStrengthExercise` | 3 | Ex_DeadBugCoreHold, Ex_ForearmPlank, Ex_IsometricWallSit |
| `casto:CompactSpaceExercise` | 19 | Ex_BodyweightSquat, Ex_BulgarianSplitSquat, Ex_DeadBugCoreHold, Ex_DumbbellFloorPress ... |
| `casto:HighImpactOrNoisyExercise` | 4 | Ex_ConventionalBarbellDeadlift, Ex_HighIntensityBurpee, Ex_JumpSquat, Ex_PlyometricBoxJump |
| `casto:FastingFriendlyExercise` | 19 | Ex_BodyweightSquat, Ex_DeadBugCoreHold, Ex_DumbbellFloorPress, Ex_DumbbellGobletSquat ... |
| `casto:HighHydrationRiskExercise` | 6 | Ex_BarbellBackSquat, Ex_BarbellBentOverRow, Ex_ConventionalBarbellDeadlift, Ex_HighIntensityBurpee ... |
| `casto:MultiConstraintSafeExercise` | 18 | Ex_BodyweightSquat, Ex_DeadBugCoreHold, Ex_DumbbellFloorPress, Ex_DumbbellGobletSquat ... |
| `casto:ConstrainedIndoorEnvironment` | 3 | Env_BoardingRoom_BodyweightOnly, Env_BoardingRoom_Minimal, Env_HotelRoom_Travel |
| `casto:SpaciousIndoorEnvironment` | 2 | Env_CommercialGym, Env_HomeGymGarage |
| `casto:FedPhysiologicalContext` | 2 | Phys_NormalFedHydrated, Phys_RamadanPostIftar_Evening |
| `casto:FastingPhysiologicalContext` | 3 | Phys_IntermittentFastingHydrated, Phys_RamadanDaytime_Midday, Phys_RamadanDaytime_PreIftar |
| `casto:DryFastingDaytimeContext` | 2 | Phys_RamadanDaytime_Midday, Phys_RamadanDaytime_PreIftar |
| `casto:HydratedFastingContext` | 1 | Phys_IntermittentFastingHydrated |
| `casto:HighSpatialConstraintContext` | 4 | Ctx_BoardingRoomBodyweight_RamadanPreIftar, Ctx_BoardingRoom_NormalFed, Ctx_BoardingRoom_RamadanMidday, Ctx_BoardingRoom_RamadanPostIftar |
| `casto:HighPhysiologicalConstraintContext` | 2 | Ctx_BoardingRoomBodyweight_RamadanPreIftar, Ctx_BoardingRoom_RamadanMidday |
| `casto:DualConstraintTrainingContext` | 2 | Ctx_BoardingRoomBodyweight_RamadanPreIftar, Ctx_BoardingRoom_RamadanMidday |

---

## 5. Penalaran OWL 2 DL + 22 Klausa SWRL + CWA — Pellet & SPARQL `CONSTRUCT`

- **Artefak Diuji:** `src/ontology/artifacts/casto-with-rules.owl`
- **Konsistensi Global (OWL 2 DL + 22 Klausa SWRL):** **KONSISTEN (PASS)**
- **Kelas *Unsatisfiable*:** `0`
- **Waktu Penalaran Pellet:** `34.169 detik`
- **Tripel Baru Termaterialisasi:** `+2097 tripel`

| Properti Deduktif / Materialisasi | Sumber Inferensi | Pasangan Terinferensi |
| :--- | :--- | ---: |
| `casto:targetsBodyRegion` | OWL 2 DL Property Chain 1 | 31 |
| `casto:sessionContainsExerciseType` | OWL 2 DL Property Chain 3 | 7 |
| `casto:satisfiesSpatialDimensionsOf` | SWRL R1 (Luas & Plafon) | 149 |
| `casto:satisfiesEquipmentOf` | SWRL R2 & R3 (Tanpa Alat / Alat Tersedia) | 116 |
| `casto:satisfiesAcousticImpactOf` | SWRL R4 (Kebisingan & Benturan) | 149 |
| `casto:isSpatiallyCompatibleWith` | SWRL R5 (Kompatibilitas Spasial Penuh) | 107 |
| `casto:isSpatiallyIncompatibleWith` | SWRL R6a–R6d + CWA Ketidaktersediaan Alat (T-02) | 73 |
| `casto:isPhysiologicallyCompatibleWith` | SWRL R7 (Batas RPE & Risiko Dehidrasi) | 120 |
| `casto:isPhysiologicallyContraindicatedIn` | SWRL R8 (Kontraindikasi Puasa Kering) | 22 |
| `casto:isSuitableForContext` | SWRL R9 (Kelayakan Konteks Gabungan) | 94 |
| `casto:recommendsAdaptation` | SWRL R10a–R10f (Adaptasi FITT-VP Otomatis) | 12 |
| `casto:hasContextualSubstitute` | SWRL R11 + Propagasi CWA (Substitusi Kontekstual) | 26 |
| `casto:isSkillAppropriateFor` | SWRL R12 (Kesesuaian Tingkat Kemahiran) | 94 |
| `casto:isContraindicatedForPractitioner` | Property Chain 2 + SWRL R13 (Kontraindikasi Cedera) | 13 |
| `casto:isCandidateExerciseFor` | SWRL R14 (Kandidat Mentah OWA) | 62 |
| `casto:isRecommendedExerciseFor` | CWA SPARQL CONSTRUCT P2 (Rekomendasi Aman Tersaring T-03) | 59 |

---

## 6. Uji Kontradiksi Negatif (*Negative Consistency Unit Tests*)

| ID Uji | Skenario Pelanggaran | Hasil Diharapkan | Status | Keterangan Reasoner |
| :--- | :--- | :---: | :---: | :--- |
| **NEG-01** | Pelanggaran Aksioma Disjoin Kelas Utama (ExerciseType ⊓ MuscleGroup) | INCONSISTENT / UNSATISFIABLE | **PASS** | HermiT raised OwlReadyInconsistentOntologyError as expected. |
| **NEG-02** | Pelanggaran Disjoin Lingkungan (IndoorEnvironment ⊓ OutdoorEnvironment) | INCONSISTENT / UNSATISFIABLE | **PASS** | HermiT raised OwlReadyInconsistentOntologyError as expected. |
| **NEG-03** | Pelanggaran Batasan Datatype Facet (CompactSpaceExercise dengan Luas 6.5 m2) | INCONSISTENT / UNSATISFIABLE | **PASS** | HermiT raised OwlReadyInconsistentOntologyError as expected. |
| **NEG-04** | Pelanggaran FunctionalProperty + AllDifferent pada MovementPattern | INCONSISTENT / UNSATISFIABLE | **PASS** | HermiT raised OwlReadyInconsistentOntologyError as expected. |
| **NEG-05** | Pelanggaran Aksioma Puasa Kering (DryFastingDaytimeContext dengan allowsFluidIntake = true) | INCONSISTENT / UNSATISFIABLE | **PASS** | HermiT raised OwlReadyInconsistentOntologyError as expected. |
| **NEG-06** | Pelanggaran DisjointObjectProperties Peran Otot (Synergist ⊓ Antagonist) [T-07] | INCONSISTENT / UNSATISFIABLE | **PASS** | HermiT raised OwlReadyInconsistentOntologyError as expected. |

---

## 7. Bukti Netralitas Konteks (KNF-01) dan Uji Modularitas SoC (KNF-07)

- **KNF-01 (Netralitas TBox/RBox Inti):** `0` pelanggaran (**PASS**).
- **KNF-07 (Eksperimen Konteks Baru `Ctx_Studio_ClinicalDryFast_Test (Env_StudioApartment_Test 2.2 m2 + Phys_DryFast_ClinicalTest 4h to rehydration)`):**
  - Perubahan aksioma TBox/RBox inti (`diff`): **`0` aksioma**
  - Konsistensi Pellet: **`True`**
  - Klasifikasi otomatis konteks baru: `DualConstraintTrainingContext`
  - Latihan layak otomatis terinferensi: **`12` latihan**
  - Strategi adaptasi otomatis terinferensi (5): `Adapt_AvoidHighSweatMiddayWindow, Adapt_CapRPEAt7, Adapt_ControlledTempoLowNoise, Adapt_ExtendRestInterval120s, Adapt_ReduceVolume30Pct`
  - Status KNF-07: **PASS**

---

## 8. Audit *Pitfall* Pemodelan (OOPS!-Aligned) & Kesiapan FAIR (FOOPS!-Aligned)

| Kode | Nama *Pitfall* (OOPS!) | Tingkat | Temuan | Status | Keputusan / Catatan |
| :--- | :--- | :---: | ---: | :---: | :--- |
| **P04** | Creating unconnected ontology elements | Minor | 0 | **PASS** | Nihil — seluruh 59 kelas terhubung dalam 7 modul. |
| **P06** | Including cycles in a class hierarchy | Critical | 0 | **PASS** | Nihil — hierarki subClassOf merupakan DAG asiklik murni. |
| **P08** | Missing annotations (rdfs:label @en/@id, skos:prefLabel, schema:description) | Minor | 0 | **PASS** | Nihil — 100% kelas dan properti beranotasi dwibahasa lengkap. |
| **P11** | Missing domain or range in properties | Important | 0 | **PASS** | Nihil — 100% properti objek dan data memiliki domain dan range eksplisit. |
| **P13** | Inverse relationships not explicitly declared | Minor | 36 | **PASS** | Diterima secara sadar (justified exception): 10 pasang properti navigasi dua arah memiliki owl:inverseOf; properti fungsional satu-arah (atribut biomekanika/konteks dan relasi antara SWRL) sengaja tanpa invers untuk mencegah ledakan tripel redundan. |
| **P22** | Using different naming conventions (UpperCamelCase classes / lowerCamelCase properties) | Minor | 0 | **PASS** | Nihil — seluruh pengenal mengikuti konvensi penamaan seragam. |
| **P36** | URI contains file extension | Minor | 0 | **PASS** | Nihil — IRI memakai skema persisten PURL tanpa ekstensi berkas. |

- **Skor Kesiapan Metadata FAIR (Indikator FOOPS!):** **10/10 (100.0%)** — PURL IRI persisten, `owl:versionIRI`, metadata Dublin Core (`title`, `creator`, `license` CC BY 4.0, `created`), 100% anotasi dwibahasa, serialisasi ganda RDF/XML & Turtle, dan pemetaan SKOS tanpa `owl:imports`.
