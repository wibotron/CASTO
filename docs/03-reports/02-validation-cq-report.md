# Laporan Pengujian CQ, SHACL, dan Validasi Empiris CASTO

- **Tanggal Eksekusi:** 2026-12-14 09:48:44
- **Ontologi Target:** `casto:` versi `1.0.0`
- **Pemenuhan *Competency Questions* (SPARQL 1.1):** **17/17 LULUS (100%)** *(termasuk 10/10 Gap CQs; rata-rata latensi kueri `110.94 ms`)*
- **Ketergantungan pada Penalaran OWL 2 DL + SWRL + CWA:** **15/17 CQs** memperoleh hasil baru dari graf termaterialisasi.
- **Kueri Pelanggaran Anomali (`verify_no_anomalies.rq`):** **`0` pelanggaran (PASS)**
- **Konformansi SHACL (*Closed-World* + T-08 SHACL-SPARQL):** **CONFORMS (PASS — 0 Pelanggaran)**
- **Cakupan *Gold Standard* Domain (24 Konsep):** **Precision `1.0`, Recall `0.9167`, F1 `0.9565`**
- **Evaluasi Proksi Berbasis Tugas (4 Persona):** **Tingkat Pelanggaran Keselamatan `0.0%` (PASS)**

---

## 1. Rekapitulasi 17 *Competency Questions* (SPARQL 1.1)

| ID | KF | Gap? | Deskripsi Singkat | Tanpa Reasoning | Setelah Pellet+CWA | Latensi (ms) | Status |
| :--- | :---: | :---: | :--- | ---: | ---: | ---: | :---: |
| **CQ-01** | KF-01 | Normal | Otot agonis, sinergis, dan antagonis pada sebuah latihan beserta pola geraknya | 0 | **30** | 528.8 | **PASS** |
| **CQ-02** | KF-01 | Normal | Regio tubuh yang ditargetkan sebuah latihan, dihitung dari otot primernya (Property Chain 1) | 0 | **31** | 71.2 | **PASS** |
| **CQ-03** | KF-01 | Normal | Latihan berkontraksi isometrik (IsometricStrengthExercise) beserta pola gerak dan alat | 0 | **3** | 27.71 | **PASS** |
| **CQ-04** | KF-02 | Normal | Sesi dalam program dan preskripsi FITT-VP tiap latihan (set, rep, RPE, istirahat, tempo, durasi tahan) | 7 | **7** | 47.07 | **PASS** |
| **CQ-05** | KF-02 | Normal | Kesesuaian latihan terhadap tingkat pengalaman praktisi (SWRL R12: Pemula vs Menengah) | 0 | **4** | 73.78 | **PASS** |
| **CQ-06** | KF-02 | Normal | Kontraindikasi latihan akibat cedera sendi praktisi (Property Chain 2 + SWRL R13) | 0 | **13** | 67.67 | **PASS** |
| **CQ-07** | KF-02 | Normal | Sendi terdampak cedera (Rina: lutut) dan latihan rekomendasi aman yang tidak membebani sendi tersebut | 0 | **14** | 183.12 | **PASS** |
| **CQ-08** | KF-03 | **YA** | [GAP] Latihan yang memenuhi dimensi spasial (luas lantai & plafon) kamar kos 3x3m (SWRL R1) | 0 | **20** | 33.26 | **PASS** |
| **CQ-09** | KF-03 | **YA** | [GAP] Latihan tidak kompatibel secara spasial dengan kamar kos & batas yang dilampaui (R6a-R6d + CWA alat) | 0 | **11** | 75.32 | **PASS** |
| **CQ-10** | KF-03 | **YA** | [GAP] Latihan memenuhi batas kebisingan, benturan lantai, dan ketersediaan alat pada dua varian kamar kos | 0 | **28** | 269.98 | **PASS** |
| **CQ-11** | KF-03 | **YA** | [GAP] Pengganti otomatis latihan tak cocok ruang dengan pola gerak & otot primer sama (SWRL R11) | 0 | **23** | 208.04 | **PASS** |
| **CQ-12** | KF-04 | **YA** | [GAP] Latihan dikontraindikasikan secara fisiologis pada puasa kering siang Ramadan (SWRL R8) | 0 | **11** | 35.51 | **PASS** |
| **CQ-13** | KF-04 | **YA** | [GAP] Latihan kompatibel secara fisiologis pada puasa kering tengah hari (FastingFriendly + SWRL R7) | 0 | **17** | 44.5 | **PASS** |
| **CQ-14** | KF-04 | **YA** | [GAP] Strategi adaptasi FITT-VP otomatis pada puasa kering: tengah hari (>3j) vs pra-berbuka (<=1.5j) | 0 | **10** | 20.82 | **PASS** |
| **CQ-15** | KF-04 | **YA** | [GAP] Perubahan batas RPE, risiko dehidrasi, durasi sesi, & jumlah latihan kompatibel (tengah hari vs pra- vs pasca-berbuka) | 3 | **3** | 45.96 | **PASS** |
| **CQ-16** | KF-05 | **YA** | [GAP] Latihan layak sekaligus untuk ruang sempit dan puasa kering tengah hari (MultiConstraintSafe + R9) | 0 | **17** | 48.23 | **PASS** |
| **CQ-17** | KF-05 | **YA** | [GAP] Latihan rekomendasi akhir bagi Andi (kamar kos + siang Ramadan + cedera lumbal) siap konsumsi Tahap 2 | 0 | **16** | 104.96 | **PASS** |

### Kueri Verifikasi KNF dan Anomali (Gaya `robot verify`)

| Pemeriksaan | Berkas Kueri | Hasil | Status |
| :--- | :--- | :--- | :---: |
| Bebas Anomali Keselamatan & Logika | `src/ontology/evaluation/sparql/verify_no_anomalies.rq` | 0 pelanggaran | **PASS** |
| Kelengkapan Label Dwibahasa (KNF-04) | `src/ontology/evaluation/sparql/knf04_bilingual_labels.rq` | 0 entitas belum lengkap | **PASS** |
| Penyelarasan SKOS Eksternal (KNF-03) | `src/ontology/evaluation/sparql/knf03_skos_alignment.rq` | 84 pemetaan (22 exact, 59 close, 3 broad) | **PASS** |

---

## 2. Cuplikan Bukti Keluaran SPARQL (`casto-inferred.ttl`)

### CQ-01 (KF-01) — Otot agonis, sinergis, dan antagonis pada sebuah latihan beserta pola geraknya
- Berkas: `src/ontology/evaluation/sparql/cq01.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`30`** (`528.8 ms`) | Status: **PASS**

| exerciseLabel | patternLabel | agonists | synergists | antagonists |
| --- | --- | --- | --- | --- |
| 45-Degree Leg Press | Squat / Knee-Dominant | Quadriceps Femoris | Gastrocnemius & Soleus, Gluteus Maximus | Hamstrings |
| Barbell Back Squat | Squat / Knee-Dominant | Gluteus Maximus, Quadriceps Femoris | Erector Spinae, Hamstrings | Rectus Abdominis |
| Barbell Bench Press | Horizontal Push | Pectoralis Major | Anterior Deltoid, Triceps Brachii | Latissimus Dorsi, Rhomboids |
| Barbell Bent-Over Row | Horizontal Pull | Latissimus Dorsi, Rhomboids | Biceps Brachii, Erector Spinae | Pectoralis Major |
| Bodyweight Glute Bridge | Hip Hinge | Gluteus Maximus, Hamstrings | Erector Spinae | Quadriceps Femoris |

*... menampilkan 5 dari 30 total baris.*

### CQ-02 (KF-01) — Regio tubuh yang ditargetkan sebuah latihan, dihitung dari otot primernya (Property Chain 1)
- Berkas: `src/ontology/evaluation/sparql/cq02.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`31`** (`71.2 ms`) | Status: **PASS**

| regionLabel | exerciseLabel | equipLabel |
| --- | --- | --- |
| Core / Trunk Region | Dead Bug Isometric Hold | No External Equipment (Bodyweight Only) |
| Core / Trunk Region | Forearm Plank | No External Equipment (Bodyweight Only) |
| Lower Body Region | 45-Degree Leg Press | Leg Press Machine |
| Lower Body Region | Barbell Back Squat | Barbell & Squat Rack |
| Lower Body Region | Bodyweight Glute Bridge | No External Equipment (Bodyweight Only) |

*... menampilkan 5 dari 31 total baris.*

### CQ-03 (KF-01) — Latihan berkontraksi isometrik (IsometricStrengthExercise) beserta pola gerak dan alat
- Berkas: `src/ontology/evaluation/sparql/cq03.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`3`** (`27.71 ms`) | Status: **PASS**

| exerciseLabel | patternLabel | equipLabel | floorArea | rpe |
| --- | --- | --- | --- | --- |
| Dead Bug Isometric Hold | Core Stability | No External Equipment (Bodyweight Only) | 1.8 | 5.0 |
| Forearm Plank | Core Stability | No External Equipment (Bodyweight Only) | 1.8 | 6.0 |
| Isometric Wall Sit | Squat / Knee-Dominant | No External Equipment (Bodyweight Only) | 1.2 | 6.0 |

### CQ-04 (KF-02) — Sesi dalam program dan preskripsi FITT-VP tiap latihan (set, rep, RPE, istirahat, tempo, durasi tahan)
- Berkas: `src/ontology/evaluation/sparql/cq04.rq` | Tanpa penalaran: `7` → Termaterialisasi: **`7`** (`47.07 ms`) | Status: **PASS**

| programLabel | freq | sessionLabel | durationMin | exerciseLabel | sets | repsMin | repsMax | rpe | restSec | tempo | holdSec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Constrained-Space Ramadan Maintenance Program | 3 | Boarding Room Ramadan Midday Maintenance Session | 30 | Bodyweight Glute Bridge | 2 | 12 | 15 | 5.5 | 120 | 3-1-1-1 |  |
| Constrained-Space Ramadan Maintenance Program | 3 | Boarding Room Ramadan Midday Maintenance Session | 30 | Dead Bug Isometric Hold | 2 | 1 | 1 | 5.0 | 120 | isometric | 30 |
| Constrained-Space Ramadan Maintenance Program | 3 | Boarding Room Ramadan Midday Maintenance Session | 30 | Dumbbell Floor Press | 2 | 8 | 10 | 6.5 | 120 | 3-1-1-0 |  |
| Constrained-Space Ramadan Maintenance Program | 3 | Boarding Room Ramadan Midday Maintenance Session | 30 | Resistance Band Seated Row | 2 | 10 | 12 | 6.0 | 120 | 3-1-1-1 |  |
| General Full-Body Strength Program (Normal Fed) | 3 | Normal Gym Session — Day A (Compound Focus) | 60 | Barbell Back Squat | 4 | 6 | 8 | 8.0 | 150 | 2-0-1-0 |  |

*... menampilkan 5 dari 7 total baris.*

### CQ-05 (KF-02) — Kesesuaian latihan terhadap tingkat pengalaman praktisi (SWRL R12: Pemula vs Menengah)
- Berkas: `src/ontology/evaluation/sparql/cq05.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`4`** (`73.78 ms`) | Status: **PASS**

| practitionerLabel | expLabel | appropriateExerciseCount |
| --- | --- | --- |
| Andi (Student in 3x3m Boarding Room, Ramadan Midday, Lumbar Strain) | Beginner | 18 |
| Budi (Intermediate Gym Practitioner, Normal State) | Intermediate | 29 |
| Fajar (Intermediate Student, Bodyweight Kos, Ramadan Pre-Iftar) | Intermediate | 29 |
| Rina (Beginner Gym Practitioner with Knee Pain) | Beginner | 18 |

### CQ-06 (KF-02) — Kontraindikasi latihan akibat cedera sendi praktisi (Property Chain 2 + SWRL R13)
- Berkas: `src/ontology/evaluation/sparql/cq06.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`13`** (`67.67 ms`) | Status: **PASS**

| practitionerLabel | injuryLabel | jointLabel | exerciseLabel |
| --- | --- | --- | --- |
| Andi (Student in 3x3m Boarding Room, Ramadan Midday, Lumbar Strain) | Lumbar Lower Back Strain | Lumbar Spine | Barbell Back Squat |
| Andi (Student in 3x3m Boarding Room, Ramadan Midday, Lumbar Strain) | Lumbar Lower Back Strain | Lumbar Spine | Barbell Bent-Over Row |
| Andi (Student in 3x3m Boarding Room, Ramadan Midday, Lumbar Strain) | Lumbar Lower Back Strain | Lumbar Spine | Conventional Barbell Deadlift |
| Andi (Student in 3x3m Boarding Room, Ramadan Midday, Lumbar Strain) | Lumbar Lower Back Strain | Lumbar Spine | Standing Barbell Overhead Press |
| Rina (Beginner Gym Practitioner with Knee Pain) | Patellofemoral Knee Pain | Knee Joint (Tibiofemoral/Patellofemoral) | 45-Degree Leg Press |

*... menampilkan 5 dari 13 total baris.*

### CQ-07 (KF-02) — Sendi terdampak cedera (Rina: lutut) dan latihan rekomendasi aman yang tidak membebani sendi tersebut
- Berkas: `src/ontology/evaluation/sparql/cq07.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`14`** (`183.12 ms`) | Status: **PASS**

| injuryLabel | jointLabel | exerciseLabel | patternLabel | equipLabel | rpe |
| --- | --- | --- | --- | --- | --- |
| Patellofemoral Knee Pain | Knee Joint (Tibiofemoral/Patellofemoral) | Resistance Band Biceps Curl | Arm Isolation | Resistance Band | 5.5 |
| Patellofemoral Knee Pain | Knee Joint (Tibiofemoral/Patellofemoral) | Standing Dumbbell Hammer Curl | Arm Isolation | Adjustable Dumbbell | 5.5 |
| Patellofemoral Knee Pain | Knee Joint (Tibiofemoral/Patellofemoral) | Dead Bug Isometric Hold | Core Stability | No External Equipment (Bodyweight Only) | 5.0 |
| Patellofemoral Knee Pain | Knee Joint (Tibiofemoral/Patellofemoral) | Forearm Plank | Core Stability | No External Equipment (Bodyweight Only) | 6.0 |
| Patellofemoral Knee Pain | Knee Joint (Tibiofemoral/Patellofemoral) | Bodyweight Glute Bridge | Hip Hinge | No External Equipment (Bodyweight Only) | 5.5 |

*... menampilkan 5 dari 14 total baris.*

### CQ-08 (KF-03) — [GAP] Latihan yang memenuhi dimensi spasial (luas lantai & plafon) kamar kos 3x3m (SWRL R1)
- Berkas: `src/ontology/evaluation/sparql/cq08.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`20`** (`33.26 ms`) | Status: **PASS**

| exerciseLabel | floorArea | ceilingM | isCompactClass |
| --- | --- | --- | --- |
| Isometric Wall Sit | 1.2 | 2.0 | true |
| Resistance Band Biceps Curl | 1.2 | 2.0 | true |
| Standing Dumbbell Hammer Curl | 1.2 | 2.1 | true |
| Doorframe Pull-Up | 1.5 | 2.3 | false |
| Tempo Bodyweight Squat | 1.5 | 2.1 | true |

*... menampilkan 5 dari 20 total baris.*

### CQ-09 (KF-03) — [GAP] Latihan tidak kompatibel secara spasial dengan kamar kos & batas yang dilampaui (R6a-R6d + CWA alat)
- Berkas: `src/ontology/evaluation/sparql/cq09.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`11`** (`75.32 ms`) | Status: **PASS**

| exerciseLabel | floorArea | ceilingM | noiseRank | impactRank | violatedBounds |
| --- | --- | --- | --- | --- | --- |
| Barbell Back Squat | 6.5 | 2.4 | 2 | 2 | FloorArea; Noise; Impact; MissingEquipment |
| Conventional Barbell Deadlift | 6.0 | 2.2 | 3 | 3 | FloorArea; Noise; Impact; MissingEquipment |
| Barbell Bench Press | 5.5 | 2.2 | 2 | 1 | FloorArea; Noise; MissingEquipment |
| 45-Degree Leg Press | 5.0 | 2.2 | 2 | 1 | FloorArea; Noise; MissingEquipment |
| Barbell Bent-Over Row | 5.0 | 2.2 | 2 | 1 | FloorArea; Noise; MissingEquipment |

*... menampilkan 5 dari 11 total baris.*

### CQ-10 (KF-03) — [GAP] Latihan memenuhi batas kebisingan, benturan lantai, dan ketersediaan alat pada dua varian kamar kos
- Berkas: `src/ontology/evaluation/sparql/cq10.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`28`** (`269.98 ms`) | Status: **PASS**

| envLabel | exerciseLabel | equipLabel | floorArea | noiseLabel | impactLabel |
| --- | --- | --- | --- | --- | --- |
| Constrained Boarding Room (3x3m, Minimal Portable Gear) | Bodyweight Glute Bridge | No External Equipment (Bodyweight Only) | 1.8 | Low Level | Low Level |
| Constrained Boarding Room (3x3m, Minimal Portable Gear) | Bulgarian Split Squat | Sturdy Chair or Elevated Surface | 2.2 | Low Level | Low Level |
| Constrained Boarding Room (3x3m, Minimal Portable Gear) | Dead Bug Isometric Hold | No External Equipment (Bodyweight Only) | 1.8 | Low Level | Low Level |
| Constrained Boarding Room (3x3m, Minimal Portable Gear) | Dumbbell Floor Press | Adjustable Dumbbell | 2.0 | Low Level | Low Level |
| Constrained Boarding Room (3x3m, Minimal Portable Gear) | Dumbbell Goblet Squat | Adjustable Dumbbell | 1.8 | Low Level | Low Level |

*... menampilkan 5 dari 28 total baris.*

### CQ-11 (KF-03) — [GAP] Pengganti otomatis latihan tak cocok ruang dengan pola gerak & otot primer sama (SWRL R11)
- Berkas: `src/ontology/evaluation/sparql/cq11.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`23`** (`208.04 ms`) | Status: **PASS**

| incompatibleLabel | patternLabel | primaryMuscleLabel | substituteLabel | subEquipLabel |
| --- | --- | --- | --- | --- |
| 45-Degree Leg Press | Squat / Knee-Dominant | Quadriceps Femoris | Dumbbell Goblet Squat | Adjustable Dumbbell |
| 45-Degree Leg Press | Squat / Knee-Dominant | Quadriceps Femoris | Isometric Wall Sit | No External Equipment (Bodyweight Only) |
| 45-Degree Leg Press | Squat / Knee-Dominant | Quadriceps Femoris | Tempo Bodyweight Squat | No External Equipment (Bodyweight Only) |
| Barbell Back Squat | Squat / Knee-Dominant | Gluteus Maximus | Dumbbell Goblet Squat | Adjustable Dumbbell |
| Barbell Back Squat | Squat / Knee-Dominant | Quadriceps Femoris | Dumbbell Goblet Squat | Adjustable Dumbbell |

*... menampilkan 5 dari 23 total baris.*

### CQ-12 (KF-04) — [GAP] Latihan dikontraindikasikan secara fisiologis pada puasa kering siang Ramadan (SWRL R8)
- Berkas: `src/ontology/evaluation/sparql/cq12.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`11`** (`35.51 ms`) | Status: **PASS**

| exerciseLabel | rpe | hydLabel | metabLabel |
| --- | --- | --- | --- |
| High-Intensity Burpee | 9.0 | High Level | High Level |
| Barbell Back Squat | 8.5 | High Level | High Level |
| Bodyweight Jump Squat | 8.5 | High Level | High Level |
| Conventional Barbell Deadlift | 8.5 | High Level | High Level |
| Plyometric Box Jump | 8.5 | High Level | High Level |

*... menampilkan 5 dari 11 total baris.*

### CQ-13 (KF-04) — [GAP] Latihan kompatibel secara fisiologis pada puasa kering tengah hari (FastingFriendly + SWRL R7)
- Berkas: `src/ontology/evaluation/sparql/cq13.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`17`** (`44.5 ms`) | Status: **PASS**

| exerciseLabel | rpe | metabLabel | hydLabel |
| --- | --- | --- | --- |
| Dead Bug Isometric Hold | 5.0 | Low Level | Low Level |
| Bodyweight Glute Bridge | 5.5 | Low Level | Low Level |
| Incline Push-Up (Elevated Surface) | 5.5 | Low Level | Low Level |
| Resistance Band Biceps Curl | 5.5 | Low Level | Low Level |
| Standing Dumbbell Hammer Curl | 5.5 | Low Level | Low Level |

*... menampilkan 5 dari 17 total baris.*

### CQ-14 (KF-04) — [GAP] Strategi adaptasi FITT-VP otomatis pada puasa kering: tengah hari (>3j) vs pra-berbuka (<=1.5j)
- Berkas: `src/ontology/evaluation/sparql/cq14.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`10`** (`20.82 ms`) | Status: **PASS**

| contextLabel | hoursUntilRehyd | adaptLabel |
| --- | --- | --- |
| Boarding Room (Minimal Gear) — Ramadan Midday Dry Fasting | 5.0 | Avoid High-Glycolytic / High-Sweat Work (>3h Before Rehydration) |
| Boarding Room (Minimal Gear) — Ramadan Midday Dry Fasting | 5.0 | Cap Subjective Intensity at RPE <= 7.0 (3-4 RIR) |
| Boarding Room (Minimal Gear) — Ramadan Midday Dry Fasting | 5.0 | Enforce Controlled Eccentric Tempo (3-1-1) & Zero-Drop Acoustic Control |
| Boarding Room (Minimal Gear) — Ramadan Midday Dry Fasting | 5.0 | Extend Inter-Set Rest to 120-180s |
| Boarding Room (Minimal Gear) — Ramadan Midday Dry Fasting | 5.0 | Reduce Total Set Volume by 25-35% |

*... menampilkan 5 dari 10 total baris.*

### CQ-15 (KF-04) — [GAP] Perubahan batas RPE, risiko dehidrasi, durasi sesi, & jumlah latihan kompatibel (tengah hari vs pra- vs pasca-berbuka)
- Berkas: `src/ontology/evaluation/sparql/cq15.rq` | Tanpa penalaran: `3` → Termaterialisasi: **`3`** (`45.96 ms`) | Status: **PASS**

| physLabel | hoursUntilRehyd | maxRPE | maxHydRank | maxDurMin | compatibleExerciseCount |
| --- | --- | --- | --- | --- | --- |
| Ramadan Daytime Dry Fasting (Midday Window) | 5.0 | 6.5 | 1 | 35 | 17 |
| Ramadan Daytime Dry Fasting (Pre-Iftar Window) | 1.0 | 7.0 | 1 | 40 | 19 |
| Ramadan Post-Iftar Evening (Fed & Rehydrated) | 0.0 | 8.5 | 3 | 60 | 29 |

### CQ-16 (KF-05) — [GAP] Latihan layak sekaligus untuk ruang sempit dan puasa kering tengah hari (MultiConstraintSafe + R9)
- Berkas: `src/ontology/evaluation/sparql/cq16.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`17`** (`48.23 ms`) | Status: **PASS**

| exerciseLabel | patternLabel | equipLabel | floorArea | rpe |
| --- | --- | --- | --- | --- |
| Resistance Band Biceps Curl | Arm Isolation | Resistance Band | 1.2 | 5.5 |
| Standing Dumbbell Hammer Curl | Arm Isolation | Adjustable Dumbbell | 1.2 | 5.5 |
| Dead Bug Isometric Hold | Core Stability | No External Equipment (Bodyweight Only) | 1.8 | 5.0 |
| Forearm Plank | Core Stability | No External Equipment (Bodyweight Only) | 1.8 | 6.0 |
| Bodyweight Glute Bridge | Hip Hinge | No External Equipment (Bodyweight Only) | 1.8 | 5.5 |

*... menampilkan 5 dari 17 total baris.*

### CQ-17 (KF-05) — [GAP] Latihan rekomendasi akhir bagi Andi (kamar kos + siang Ramadan + cedera lumbal) siap konsumsi Tahap 2
- Berkas: `src/ontology/evaluation/sparql/cq17.rq` | Tanpa penalaran: `0` → Termaterialisasi: **`16`** (`104.96 ms`) | Status: **PASS**

| exerciseLabel | regionLabel | patternLabel | equipLabel | floorArea | rpe |
| --- | --- | --- | --- | --- | --- |
| Dead Bug Isometric Hold | Core / Trunk Region | Core Stability | No External Equipment (Bodyweight Only) | 1.8 | 5.0 |
| Forearm Plank | Core / Trunk Region | Core Stability | No External Equipment (Bodyweight Only) | 1.8 | 6.0 |
| Bodyweight Glute Bridge | Lower Body Region | Hip Hinge | No External Equipment (Bodyweight Only) | 1.8 | 5.5 |
| Resistance Band Romanian Deadlift | Lower Body Region | Hip Hinge | Resistance Band | 1.6 | 6.5 |
| Dumbbell Goblet Squat | Lower Body Region | Squat / Knee-Dominant | Adjustable Dumbbell | 1.8 | 6.5 |

*... menampilkan 5 dari 16 total baris.*

---

## 3. Validasi Integritas Data Tertutup (SHACL — KNF-06 & T-08)

- **Berkas Shapes:** `src/ontology/evaluation/shapes/casto_shapes.shacl.ttl`
- **Graf Target:** `src/ontology/artifacts/casto-inferred.ttl` (waktu validasi: `264.56 ms`)
- **Hasil Konformansi:** **PASS (`Conforms: True`, 0 pelanggaran)**

| Uji Negatif SHACL | Skenario Pelanggaran | Status |
| :--- | :--- | :---: |
| **SHACL-NEG-01** | Menyisipkan Ex_Malformed_Test tanpa atribut wajib dan defaultRPE=15.0 (di luar skala 1-10). | **PASS** |
| **SHACL-NEG-02** | Menyisipkan Rx_RamadanViolation_Test pada sesi Ramadan dengan rest=60 dtk (<120 dtk), RPE=8.5 (>6.5), dan tanpa prescribedHoldDurationSec (T-08). | **PASS** |

```text
Validation Report
Conforms: True
```

---

## 4. Validasi Berbasis *Gold Standard* Referensi (4 Ontologi & Literatur Domain)

- **Cakupan Konsep Inti:** 14/16 (87.5%) | **Cakupan Konsep Kontekstual:** 8/8 (100.0%)
- **Precision:** `1.0` | **Recall:** `0.9167` | **F1-Score:** `0.9565` (22/24 konsep)

| Konsep Belum Tercakup (*Gap*) | Sumber Referensi | Justifikasi |
| :--- | :--- | :--- |
| Stabilizer Muscle Role | NSCA, ACSM | Gap sengaja: di luar 3 peran dasar; dicatat untuk tinjauan pakar (T-07) |
| Long-Term Periodization (Block/Week/Progression) | LiFT, EXMO, NSCA | Di luar ruang lingkup eksplisit Tahap 1 (ORSD bagian 2) |

---

## 5. Evaluasi Proksi Berbasis Tugas (*Task-Based Proxy* — 4 Persona)

| Skenario Praktisi | Baseline Tanpa Penalaran | Kandidat Mentah (OWA) | Kontraindikasi Terdeteksi | Rekomendasi Aman (CWA) | Pelanggaran Keselamatan | Adaptasi FITT-VP |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Budi — Gym Komersial, Normal, Hipertrofi | 0 | 23 | 0 | **23** | **0** | 0 |
| Rina — Gym Komersial, Cedera Lutut, Pemula | 0 | 17 | 9 | **14** | **0** | 0 |
| Andi — Kamar Kos 3x3m, Siang Ramadan, Cedera Lumbal | 0 | 16 | 4 | **16** | **0** | 5 |
| Fajar — Kamar Kos Tanpa Alat, Pra-Berbuka, Hipertrofi | 0 | 6 | 0 | **6** | **0** | 5 |
