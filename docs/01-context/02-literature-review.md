# Tinjauan Literatur dan Analisis Kesenjangan (*Literature Review & Gap Analysis*)

Dokumen ini menyajikan tinjauan pustaka komprehensif yang menjadi landasan teoretis, metodologis, dan domain keilmuan dalam pengembangan **Strength Training Context-Aware Ontology (STCO)**. Seluruh angka kuantitatif dan struktur formal dari empat ontologi referensi (*LiFT*, *OPE*, *PACO*, dan *EXMO*) diperoleh melalui inspeksi langsung terhadap artefak rujukan pada direktori [`docs/04-references/`](../04-references/).

---

## 1. Referensi

### 1.1 Ontologi-Ontologi yang Dirujuk
- **Linked Fitness Training (LiFT):** Coladangelo, L. P. (2022). *Initial Development of a Linked Data Infrastructure for Strength Training Information: Linked Fitness Training (LiFT) Ontology* [Slide presentasi NKOS Workshop @ DCMI 2022, 7 Oktober 2022]. College of Communication and Information, Kent State University / Dublin Core Metadata Initiative. Tersedia pada: https://nkos.dublincore.org/2022NKOSworkshop/Coladangelo-Linked%20Fitness%20Training%20(LiFT)%20Ontology-PPT.pdf (Artefak lokal: [LiFT.pdf](../04-references/LiFT.pdf)).
- **Ontology of Physical Exercises (OPE):** Foust, J.-C. (2013). *Ontology of Physical Exercises (OPE)* (Versi 0.0.1). NCBO BioPortal Ontology Repository. Tersedia pada: https://bioportal.bioontology.org/ontologies/OPE (Artefak lokal: [OPE.owl](../04-references/OPE.owl)).
- **Physical Activity Ontology (PACO):** Kim, H., Mentzer, J., & Taira, R. (2019). Developing a Physical Activity Ontology to Support the Interoperability of Physical Activity Data. *Journal of Medical Internet Research (JMIR)*, 21(4), e13129. DOI: https://doi.org/10.2196/13129. Repositori BioPortal: https://bioportal.bioontology.org/ontologies/PACO (Artefak lokal: [PACO.owl](../04-references/PACO.owl)).
- **Exercise Medicine Ontology (EXMO):** Liu, X., Yang, Y., Zong, H., Zhang, K., Jiang, M., Yu, C., Chen, Y., Bao, T., Li, D., Wang, J., Tang, T., Ren, S., Ruso, J. M., & Shen, B. (2024). Core reference ontology for individualized exercise prescription. *Scientific Data*, 11, 1384. DOI: https://doi.org/10.1038/s41597-024-04217-9. Repositori BioPortal: https://bioportal.bioontology.org/ontologies/EXMO (Artefak lokal versi rilis 2025-06-05: [exmo.owl](../04-references/exmo.owl)).

### 1.2 Metodologi Rekayasa Ontologi dan Representasi Pengetahuan
- Noy, N. F., & McGuinness, D. L. (2001). *Ontology Development 101: A Guide to Creating Your First Ontology* (Stanford Knowledge Systems Laboratory Technical Report KSL-01-05 & Stanford Medical Informatics Technical Report SMI-2001-0880). Stanford University.
- Poveda-Villalón, M., Fernández-Izquierdo, A., Fernández-López, M., & García-Castro, R. (2022). LOT: An industrial oriented ontology engineering framework. *Engineering Applications of Artificial Intelligence*, 111, 104755. DOI: https://doi.org/10.1016/j.engappai.2022.104755.
- Poveda-Villalón, M., Gómez-Pérez, A., & Suárez-Figueroa, M. C. (2014). OOPS! (OntOlogy Pitfall Scanner!): An On-line Tool for Ontology Evaluation. *International Journal on Semantic Web and Information Systems (IJSWIS)*, 10(2), 7–34. DOI: https://doi.org/10.4018/ijswis.2014040102.
- W3C OWL Working Group. (2012). *OWL 2 Web Ontology Language Document Overview (Second Edition)*. W3C Recommendation. Tersedia pada: https://www.w3.org/TR/owl2-overview/.
- Horrocks, I., Patel-Schneider, P. F., Boley, H., Tabet, S., Grosof, B., & Dean, M. (2004). *SWRL: A Semantic Web Rule Language Combining OWL and RuleML*. W3C Member Submission. Tersedia pada: https://www.w3.org/Submission/SWRL/.
- Motik, B., Sattler, U., & Studer, R. (2005). Query Answering for OWL-DL with Rules. *Journal of Web Semantics*, 3(1), 41–60. (Landasan teoretis *DL-Safe SWRL Rules*).
- De Jong, B. *Ontology Engineering for Beginners — Part 1*. Medium. Tersedia pada: https://medium.com/@brucedej/ontology-engineering-for-beginners-part-1-69a01df66caa.
- Wiharja, K. R. S., Wulandari, G. S., & Nugroho, N. E. W. (2026, September). *Representasi Pengetahuan*. Penerbit KBM.

### 1.3 Kebutuhan Dokumentasi dan Standar Interoperabilitas
- Ontology Engineering Group (OEG-UPM). *LOT-resources (Linked Open Terms Guidelines & Resources — Templates for ORSD)*. GitHub Repository. Tersedia pada: https://github.com/oeg-upm/LOT-resources (Templat ORSD: `templates for ORSD/orsd-template.tex` dan `orsd-template.docx`, oleh Idafen Santana & María Poveda).
- Miles, A., & Bechhofer, S. (2009). *SKOS Simple Knowledge Organization System Reference*. W3C Recommendation. Tersedia pada: https://www.w3.org/TR/skos-reference/.
- Knublauch, H., & Kontokostas, D. (2017). *Shapes Constraint Language (SHACL)*. W3C Recommendation. Tersedia pada: https://www.w3.org/TR/shacl/.

### 1.4 Literatur Domain Ilmu Latihan Kekuatan dan Fisiologi Puasa Ramadan
- American College of Sports Medicine (ACSM). (2009). Progression Models in Resistance Training for Healthy Adults. *Medicine & Science in Sports & Exercise*, 41(3), 687–708. DOI: https://doi.org/10.1249/MSS.0b013e3181915670.
- Haff, G. G., & Triplett, N. T. (Eds.). (2016). *Essentials of Strength Training and Conditioning* (4th ed.). National Strength and Conditioning Association (NSCA) / Human Kinetics.
- Schoenfeld, B. J. (2010). The Mechanisms of Muscle Hypertrophy and Their Application to Resistance Training. *Journal of Strength and Conditioning Research*, 24(10), 2857–2872.
- Abaïdia, A. E., Daab, W., & Bouzid, M. A. (2020). Effects of Ramadan Fasting on Physical Performance: A Systematic Review with Meta-analysis. *Sports Medicine*, 50(5), 1009–1026. DOI: https://doi.org/10.1007/s40279-020-01257-0.
- Trabelsi, K., Stannard, S. R., Maughan, R. J., Jammoussi, K., Zeghal, K., & Hakim, A. (2012). Effect of resistance training during Ramadan on body composition and markers of renal function, metabolism, inflammation, and immunity in recreational bodybuilders. *International Journal of Sport Nutrition and Exercise Metabolism*, 22(4), 267–275. DOI: https://doi.org/10.1123/ijsnem.22.4.267.
- Trabelsi, K., Stannard, S. R., Ghlissi, Z., Maughan, R. J., Kallel, C., Jamoussi, K., Zeghal, K. M., & Hakim, A. (2013). Effect of fed- versus fasted state resistance training during Ramadan on body composition and selected metabolic parameters in bodybuilders. *Journal of the International Society of Sports Nutrition*, 10(1), 23. DOI: https://doi.org/10.1186/1550-2783-10-23.
- Trabelsi, K., et al. (2024). Ramadan intermittent fasting and its association with health-related indices and exercise test performance in athletes and physically active individuals: an overview of systematic reviews. *British Journal of Sports Medicine (BJSM)*. DOI: https://doi.org/10.1136/bjsports-2023-106826.
- Aloui, A., Chtourou, H., Hammouda, O., Souissi, H., Chaouachi, A., Chamari, K., & Souissi, N. (2013). Effects of Ramadan on the diurnal variations of physical performance and perceived exertion in adolescent soccer players. *Biological Rhythm Research*, 44(6), 865–875. DOI: https://doi.org/10.1080/09291016.2013.780697.
- Chtourou, H., Hammouda, O., Aloui, A., Souissi, N., & Chaouachi, A. (2014). The optimal time of day for training during Ramadan: a review study. *Journal of Nutrition and Fasting Health*, 2(1), 46–52.

### 1.5 Bantuan
- Studi literatur, sintesis terminologi, dan verifikasi terstruktur terhadap artefak OWL/PDF rujukan dibantu melalui dialog dengan model bahasa besar (*Large Language Model*) serta inspeksi programatik langsung terhadap berkas ontologi pada [`docs/04-references/`](../04-references/).

---

## 2. Rangkuman atas Ontologi-Ontologi yang Dirujuk

Bagian ini merangkum arsitektur konseptual, metrik struktural, kekuatan pemodelan, dan keterbatasan spesifik dari empat ontologi rujukan yang dianalisis secara langsung.

### 2.1 Linked Fitness Training (LiFT) Ontology — Coladangelo (2022)
- **Sumber & Status Artefak:** Presentasi NKOS Workshop @ DCMI 2022 ([LiFT.pdf](../04-references/LiFT.pdf)); namespace rencana `https://purl.archive.org/domain/lift/`. Belum dipublikasikan sebagai berkas `.owl` terbuka dalam repositori proyek, sehingga rujukan dilakukan secara konseptual (*knowledge-pattern inspiration*).
- **Metodologi & Metrik Struktural:** Dikembangkan menggunakan *Instrumental Domain Analysis*, *Facet Analysis*, *Literary Warrant*, serta **Ontology Development 101 (OD101)** pada perangkat lunak Protégé. Terdiri dari **40 kelas utama (*main classes*)**, **356 subkelas** (**total 396 kelas**), dan **52 *object properties***. Menggunakan anotasi `skos:prefLabel`, `skos:altLabel`, `schema:description`, dan `skos:exactMatch` (ke kosakata eksternal seperti NCIt dan GALEN).
- **Arsitektur Konseptual Inti:**
  1. **`ExerciseType` vs. `Exercise`:** Membedakan secara tegas antara *tipe gerakan generik* (`ExerciseType`, misalnya `DumbbellHammerCurl`) dan *kemunculan latihan yang diresepkan dalam program* (`Exercise` dengan `hasExerciseType`, `hasSet`, `hasNumber`, `hasOutput`).
  2. **Biomekanika & Anatomi Granular (`MuscleOrMuscleGroup`):** Memodelkan peran otot secara eksplisit melalui subproperti `muscleWorked` — yaitu `agonist`, `synergist`, dan `antagonist` — serta relasi ke `Tendon` (`tendonWorked`), `BodyPart` (`isPartOfBodyPart`), `MovementPattern` (`isPartOfMovementPattern`), `ExerciseMovement` (`Isolation` vs. `Compound`), `MuscleAction` (`Isotonic`, dll.), `JointAction` (`FlexionAction`, dll.), `Modality`, `Difficulty`, `Equipment` (`equipmentNeeded`), `Position`, `Stance`, dan `Grip`.
  3. **Hierarki Periodisasi Program (`Program`):** Pemodelan struktural berjenjang melalui relasi mereologis `hasPart`: `Program → Block → Week → (Split) → Day → Session → Routine → Exercise → Set → Repetition`, lengkap dengan atribut `SetType`, `Intensity`, `Weight`, `NumberOfReps`, `ActionInterval`, dan `RestInterval`.
  4. **Reifikasi Latihan Alternatif (`alternativeFor`):** Menyediakan relasi `alternativeFor` antara dua `ExerciseType` disertai metadata kontekstual (*reification-ready*): `alternativeAssertedBy` (`Agent`), `alternativeAssertedAt` (`Place`), `alternativeAssertedFor` (`Reason`), dan `alternativeAssertedIn` (`Program/Set`).
  5. **Agregasi Sumber Daya Web (`Resource`):** Menghubungkan sumber daya eksternal (`DCMI`, `Schema.org`) via `describes`, `demonstrates`, `resourceAbout`.
- **Kekuatan untuk STCO:** Merupakan rujukan **paling kaya dan paling sesuai secara domain latihan kekuatan**—khususnya pola pemisahan `ExerciseType` vs. `ExercisePrescription`, pemodelan peran otot (`agonist`/`synergist`/`antagonist`), hierarki program/sesi/set, dan mekanisme `alternativeFor`.
- **Keterbatasan terhadap Tantangan Proyek:**
  - Kelas `Place` bersifat simbolis tanpa atribut geometris kuantitatif (tidak ada luas lantai dalam $\text{m}^2$, tinggi langit-langit dalam meter, batas kebisingan, maupun batas benturan lantai untuk kamar kos).
  - Tidak memodelkan kondisi fisiologis-temporal praktisi seperti status puasa, larangan asupan cairan (*dry fasting*), risiko dehidrasi, atau aturan adaptasi volume/RPE/istirahat.
  - Mekanisme `alternativeFor` masih berupa asersi manual (*user-generated assertion*), bukan inferensi otomatis berbasis aturan (*rule-based contextual substitution*) yang mempertimbangkan kompatibilitas ruang dan fisiologi.

### 2.2 Ontology of Physical Exercises (OPE) — Foust (2013)
- **Sumber & Format:** BioPortal ([OPE.owl](../04-references/OPE.owl)), serialisasi **OWL/XML**, IRI `http://www.semanticweb.org/ontologies/2013/2/OPE.owl`, versi `0.0.1`.
- **Metrik Struktural (Hasil Inspeksi Langsung):** **633 kelas** (banyak mengimpor/menggunakan IRI dari *NCI Thesaurus / NCIt*), **18 *object properties***, **9 *datatype properties***, dan **0 *named individuals*** (murni TBox tanpa ABox).
- **Arsitektur Konseptual Inti:**
  1. **Taksonomi Latihan (`Exercise`):** Mengelompokkan latihan berdasarkan tipe kontraksi (`Isotonic_Exercise`, `Isometric_Exercise`, `Isokinetic_Exercise`), metabolisme (`Aerobic_Exercise`), dan tingkat beban kasar (`Very_Light_Exercise`, `Light_Exercise`, `Moderate_Exercise`, `Strenuous_Exercise`).
  2. **Anatomi Muskuloskeletal Luas (`Musculoskeletal_System_Part`):** Mencakup `Muscle` (~100+ otot dari NCIt), `Ligament`, dan `Skeletal_System_Part` (`Bone`, `Cartilage`, dll.) dengan relasi biomekanis `contracts`, `engages`, `extends`, `flexes`, `rotates`, dan `stretches`.
  3. **Peralatan & Perangkat Monitoring (`Equipment`):** Memisahkan `ConsumerEquipment`, `PersonalGearEquipment` (`WearablePersonalGearEquipment`, `WieldedPersonalGearEquipment`), `StationaryMachineEquipment`, `RegulatedEquipment`, dan `MonitorEquipment` (`canMonitor`, `isMonitoredWith`, `utilizesEquipment`).
  4. **Klinis & Keselamatan (`HealthOutcome`, `Ailment`, `ClinicalMeasurement`):** Memodelkan `FitnessHealthOutcome` (termasuk `StrengthFitnessHealthOutcome`, `BalanceFitnessHealthOutcome`, `FlexibilityFitnessHealthOutcome`, `StaminaFitnessHealthOutcome`, `SpeedFitnessHealthOutcome`), `Ailment` (`Diseases_and_Disorders`, `Injury`), relasi `isPreventativeFor` / `isTreatmentFor`, serta *data properties* boolean/kualitatif seperti `hasRisk`, `hasLearningDifficulty`, `requiresEquipment`, `requiresAssistance`, `isStationary`.
- **Kekuatan untuk STCO:** Sangat kuat dalam memodelkan tipe kontraksi otot (`Isotonic`/`Isometric`/`Isokinetic`), taksonomi peralatan berbasis portabilitas/stasioneritas (`StationaryMachineEquipment` vs. `PersonalGearEquipment`), serta orientasi klinis terhadap cedera/risiko (`Injury`, `StrengthFitnessHealthOutcome`, `hasRisk`).
- **Keterbatasan terhadap Tantangan Proyek:**
  - Tidak memiliki instansiasi (*ABox = 0*) dan tidak memiliki katalog gerakan latihan kekuatan spesifik (*push-up*, *squat*, *row*, *plank*, dsb.).
  - Tidak memodelkan variabel peresepan latihan kekuatan (set, repetisi, RPE, RIR, %1RM, interval istirahat, periodisasi).
  - Tidak memiliki konsep lingkungan spasial (dimensi ruangan, batas kebisingan/benturan) maupun konteks fisiologis puasa/hidrasi.
  - Tidak memiliki aturan inferensi (*SWRL rules*) maupun *defined classes* kontekstual.

### 2.3 Physical Activity Ontology (PACO) — Kim, Mentzer, & Taira (2019)
- **Sumber & Format:** BioPortal ([PACO.owl](../04-references/PACO.owl)), serialisasi **RDF/XML**, IRI `http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17`.
- **Metrik Struktural (Hasil Inspeksi Langsung):** **224 kelas** (termasuk **9 *defined classes*** berbasis `owl:equivalentClass`), **20 *object properties*** (10 pasang relasi *inverse* simetris seperti `hasIntensity`/`isIntensityOf`, `hasActivityLocation`/`isLocationOf`), **1 *datatype property*** (`hasTotalAmountMin`), **4 *annotation properties***, dan **59 *named individuals***.
- **Arsitektur Konseptual Inti:**
  1. **Pola *Defined Class* OWL 2 DL:** PACO mendefinisikan `Strength_exercise` secara formal sebagai kelas terdefinisi (*necessary and sufficient conditions*):
     $$\text{Strength\_exercise} \equiv \text{Activity} \sqcap (\exists\text{hasActivityEffect}.\text{Increased\_muscle\_strength} \sqcup \exists\text{hasActivityEffect}.\text{Increased\_bone\_strength})$$
     Selain itu, `Sufficient_activity` dan `Insufficient_activity` menggunakan pembatasan *datatype facet* XSD (`xsd:float[>= 150.0]` untuk intensitas `Moderate` atau `xsd:float[>= 75.0]` untuk intensitas `Vigorous`), mendemonstrasikan klasifikasi otomatis berbasis *DL reasoner*!
  2. **Pola *Modifier*:** Menyediakan kelas `Modifier` berisi `Intensity` (`Low`, `Moderate`, `Vigorous`), `Amount` (`By_distance`, `By_duration`, `By_repetition`), `Frequency` (`Per_week`, `Per_month`), `Regularity`, `Speed`, `Location` (`Indoor`, `Outdoor`), `Required_condition` (`Ground`, `Ice`, `Snow`, `Water`), dan `Unit_of_measure`.
  3. **Aktivitas & Peralatan Umum:** `Exercise_leisure_activity` mencakup berbagai olahraga umum, namun gerakan latihan kekuatan sangat dangkal: hanya `Weightlifting` dan `Calisthenic` (`Crunch`, `Pull_up`, `Push_up`, `Sit_up`); peralatan hanya 7 kelas (`Elastic_band`, `Free_weights`, `Weight_machine`, `Treadmill`, `Stationary_cycle`, `Stair_climber`, `Nordic_track`).
- **Kekuatan untuk STCO:** Menjadi inspirasi langsung bagi **pola pemodelan OWL 2 DL *Defined Classes* dengan *XSD datatype facets*** (untuk mengklasifikasikan `StrengthExercise`, `CompactSpaceExercise`, `FastingFriendlyExercise` secara otomatis lewat HermiT/Pellet) serta penggunaan pasangan *inverse object properties*.
- **Keterbatasan terhadap Tantangan Proyek:**
  - Dirancang untuk *interoperabilitas data kuesioner aktivitas fisik klinis* secara umum, bukan rekayasa program latihan kekuatan; tidak memodelkan anatomi otot, pola gerak (*push/pull/hinge/squat*), sendi, RPE/RIR, maupun struktur set-repetisi.
  - Konsep lokasi (`Location`) hanya biner (`Indoor` vs. `Outdoor`) tanpa dimensi spasial, tinggi plafon, atau batasan akustik/benturan.
  - Tidak memodelkan puasa, status hidrasi, kontraindikasi cedera, maupun substitusi latihan kontekstual.

### 2.4 Exercise Medicine Ontology (EXMO) — Liu, Shen, et al. (2024; Rilis 2025-06-05)
- **Sumber & Format:** BioPortal / OBO Foundry style ([exmo.owl](../04-references/exmo.owl)), serialisasi **RDF/XML**, IRI `http://purl.obolibrary.org/obo/exmo.owl`, versi `2025-06-05`.
- **Metrik Struktural (Hasil Inspeksi Langsung):** **449 kelas** (**220 kelas asli `EXMO_*`** + 229 kelas terimpor dari ontologi OBO/biomedis seperti BFO, NCIt, UBERON, GO, OCCO), **657 *object properties*** (sebagian besar diimpor dari *Relation Ontology / RO* dan *BFO*), **1 *datatype property***, **199 *annotation properties***, **35 *named individuals***, dan **6 *equivalent classes***.
- **Arsitektur Konseptual Inti:**
  1. **Berbasis *Upper Ontology* BFO (*Basic Formal Ontology*):** Memisahkan entitas secara ketat ke dalam `continuant` (objek fisik, kualitas, peran, disposisi) dan `occurrent` (proses, regio temporal).
  2. **Paradigma Resep Latihan Klinis FITT-VP (`EXMO_0000015: exercise prescription`):** Memodelkan dimensi peresepan latihan klinis: `type of exercise`, `exercise frequence`, `exercise time`, `Exercise Intensity` (`NCIT_C172473`), `exercise volume` (`EXMO_0000094`), `exercise progression` (`EXMO_0000095`), serta `risk stratification` (`EXMO_0000099`) dan `safety and risk management` (`EXMO_0000382`).
  3. **Cakupan Latihan Kekuatan & Peralatan:** Mencakup konsep seperti `Resistance Training` (`NCIT_C154219`), `muscle-strengthening activity` (`EXMO_0000396`), `bodyweight exercise` (`EXMO_0000207`), `home exercise` (`EXMO_0000091`), `lower limb strength training` (`EXMO_0000123`), `core training` (`EXMO_0000124`), `isometric strength` (`EXMO_0000153`), `muscle hypertrophy` (`GO_0014896`), serta 15 peralatan latihan kekuatan spesifik (`barbell`, `bench`, `dumbbell`, `kettlebell`, `pull-up bar`, `resistance band`, `TRX suspension trainer`, `weight machine`, dsb.).
- **Kekuatan untuk STCO:** Menyediakan kerangka kuat untuk **FITT-VP *exercise prescription***, **manajemen risiko klinis (*risk stratification*)**, katalog alat latihan kekuatan yang relevan (`resistance band`, `dumbbell`, `bodyweight exercise`, `home exercise`), serta standar interoperabilitas IRI biomedis (`EXMO_*`, `NCIT_*`, `UBERON_*`, `GO_*`).
- **Keterbatasan terhadap Tantangan Proyek:**
  - Meski memiliki `EXMO_0000091 (home exercise)`, konsep tersebut hanya berupa label kelas tanpa spesifikasi parameter spasial (luas lantai efektif, tinggi langit-langit, tingkat kebisingan, toleransi benturan lantai) sehingga tidak mampu membedakan *home gym* luas dari kamar kos sempit $2{,}5\text{ m}^2$.
  - Meski memiliki `EXMO_0000303 (fasting plasma glucose)` sebagai pengukuran laboratorium klinis, EXMO **sama sekali tidak memodelkan konteks puasa intermiten/puasa kering (*dry fasting*) sebagai batasan operasional latihan** (tidak ada status akses cairan, risiko dehidrasi akibat keringat, pembatasan RPE, maupun adaptasi volume/istirahat saat puasa).
  - Tidak memiliki aturan inferensi (SWRL) untuk mencocokkan atribut kuantitatif gerakan dengan kendala lingkungan atau profil praktisi, dan tidak memodelkan pemetaan rinci otot *agonist/synergist/antagonist* per gerakan latihan kekuatan.

---

## 3. Analisis Komparatif dan Kesenjangan Pengetahuan (*Gap Analysis*)

Tabel berikut menyintesis kapabilitas keempat ontologi rujukan dibandingkan target kapabilitas **STCO** untuk membuktikan secara objektif kesenjangan yang melatarbelakangi perumusan *Gap Competency Questions* (CQ8–CQ17):

| Dimensi / Kapabilitas Ontologi | LiFT (2022) | OPE (2013) | PACO (2019) | EXMO (2024/2025) | **STCO (Dikembangkan)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Fokus Spesifik Latihan Kekuatan** | Tinggi (inti) | Sedang (umum) | Rendah (umum) | Sedang (klinis) | **Tinggi (inti & kontekstual)** |
| **Granularitas Otot (*Agonist/Synergist/Antagonist*)** | Ya | Parsial (relasi aksi) | Tidak | Tidak | **Ya (lengkap + *property chain* regio)** |
| **Pola Gerak & Kontraksi Biomekanis** | Ya | Ya (kontraksi) | Tidak | Parsial | **Ya (pola gerak + kontraksi + kompleksitas)** |
| **Struktur Program & Peresepan FITT-VP** | Ya (hierarki set) | Tidak | Parsial (durasi/freq) | Ya (FITT-VP klinis) | **Ya (terpadu & *recommender-ready*)** |
| **Taksonomi Peralatan & Portabilitas** | Ya (daftar alat) | Ya (stasioner/gear) | Minimal (7 alat) | Ya (15 alat) | **Ya (kategori + portabilitas + kebutuhan ruang)** |
| **Kontraindikasi Cedera Berbasis Beban Sendi** | Tidak | Parsial (*Ailment*) | Tidak | Parsial (risiko) | **Ya (inferensi otomatis via SWRL & *chain*)** |
| **Atribut Dimensi Spasial Kuantitatif ($\text{m}^2$, plafon $\text{m}$)** | **Tidak** | **Tidak** | **Tidak** | **Tidak** | **Ya (umum untuk semua ruang, mencakup kamar kos)** |
| **Kendala Akustik & Benturan Lantai (*Noise/Impact*)** | **Tidak** | **Tidak** | **Tidak** | **Tidak** | **Ya (peringkat batas kebisingan & benturan)** |
| **Konteks Fisiologis Puasa Kering / Hidrasi (*Dry Fasting*)** | **Tidak** | **Tidak** | **Tidak** | **Tidak** | **Ya (status cairan, RPE max, risiko dehidrasi, *window*)** |
| **Adaptasi FITT-VP Otomatis Berbasis Konteks** | **Tidak** | **Tidak** | **Tidak** | **Tidak** | **Ya (inferensi strategi adaptasi via SWRL)** |
| **Substitusi Latihan Otomatis Berbasis Konteks** | Manual (`alternativeFor`) | **Tidak** | **Tidak** | **Tidak** | **Ya (inferensi substitusi pola gerak & otot sama)** |
| **Ketersediaan ABox & Penalaran OWL 2 DL + SWRL** | Prototipe (slide) | TBox saja (0 indiv.) | OWL DL (tanpa SWRL) | TBox/OBO (tanpa SWRL) | **Ya (OWL 2 DL + 14 SWRL + HermiT/Pellet + SHACL)** |

**Kesimpulan *Gap Analysis*:** Keempat ontologi referensi saling melengkapi pada domain latihan fisik dan biomedis, namun **tidak satu pun** yang memodelkan interaksi antara biomekanika latihan kekuatan dengan **kendala geometris-akustik ruang sempit** (*ConstrainedIndoorEnvironment*, termasuk kamar kos) maupun **kendala fisiologis-temporal puasa kering** (*DryFastingDaytimeContext*, termasuk siang hari bulan Ramadan) secara deduktif. Kesenjangan inilah yang dijawab oleh STCO tanpa mengorbankan generalitas domain latihan kekuatan.

---

## 4. Landasan Keilmuan Domain Latihan Kekuatan dan Konteks Khusus

### 4.1 Prinsip Inti Latihan Kekuatan (*Strength Training*)
Berdasarkan standar NSCA (Haff & Triplett, 2016) dan ACSM (2009), latihan kekuatan adalah bentuk latihan resistensi terstruktur yang dirancang untuk meningkatkan kapasitas neuromuskular dan struktural sistem muskuloskeletal melalui prinsip *progressive overload* dan *specificity*. Dimensi ontologis utamanya meliputi:
1. **Pola Gerak Fundamental (*Movement Patterns*):** *Horizontal Push*, *Vertical Push*, *Horizontal Pull*, *Vertical Pull*, *Squat / Knee-Dominant*, *Hip Hinge*, *Lunge / Unilateral Lower*, *Core Anti-Extension / Stability*, dan *Single-Joint Isolation*.
2. **Mekanika Kontraksi (*Muscle Actions*):** *Isotonic* (konsentrik & eksentrik dengan pergerakan sendi), *Isometric* (ketegangan otot tanpa perubahan panjang otot—sangat hemat ruang, hening, dan rendah benturan), serta *Isokinetic*.
3. **Peran Fungsional Otot:** *Agonist* (penggerak utama), *Synergist* (pembantu gerak), *Antagonist* (penyeimbang berlawanan), dan *Stabilizer* (penjaga postur/sendi).
4. **Variabel Peresepan FITT-VP & Autoregulasi:** Frekuensi (*sessions/week*), Intensitas (*%1RM* atau skala autoregulasi **RPE 1–10** / **RIR — *Repetitions in Reserve***), Waktu (*tempo*, *rest interval*), Tipe (*modality* & *movement*), Volume (*sets × reps*), dan Progresi (*progression*), disesuaikan dengan tujuan adaptasi (*Maximal Strength*, *Hypertrophy*, *Muscular Endurance*, *Power*, *Strength Maintenance*).

### 4.2 Kendala Spasial, Akustik, dan Peralatan pada Ruang Terbatas (*Constrained Indoor Space*)
Dalam konteks ruang domestik terbatas seperti kamar kos mahasiswa (umumnya $2{,}5 \times 3\text{ m}$ hingga $3 \times 4\text{ m}$ dengan furnitur tetap sehingga **luas lantai bebas efektif hanya sekitar $1{,}8\text{–}3{,}0\text{ m}^2$** dan **tinggi langit-langit $2{,}4\text{–}2{,}8\text{ m}$**), kelayakan biomekanis sebuah gerakan ditentukan oleh empat parameter objektif yang berlaku **general** untuk segala lingkungan latihan:
1. **Kebutuhan Luas Lantai Efektif (`requiredFloorAreaSqm`):** Mencakup *footprint* tubuh serta proyeksi lintas gerak ekstremitas dan alat (misalnya *Barbell Back Squat* membutuhkan $\ge 6{,}0\text{ m}^2$ termasuk ruang *rack* dan panjang batang $2{,}2\text{ m}$, sedangkan *Push-Up*, *Bulgarian Split Squat*, atau *Plank* hanya memerlukan $1{,}5\text{–}2{,}0\text{ m}^2$).
2. **Kebutuhan Ruang Vertikal (`requiredCeilingClearanceM`):** Gerakan *overhead* berdiri (*Standing Barbell Overhead Press*, *Pull-Up* berayun, *Jump Squat*) membutuhkan ruang vertikal $> 2{,}3\text{–}2{,}6\text{ m}$, sedangkan variasi duduk/berlutut (*Half-Kneeling Band Overhead Press*, *Pike Push-Up*) membutuhkan $\le 2{,}0\text{ m}$.
3. **Tingkat Benturan Lantai & Kebisingan (`ImpactLevel`, `NoiseLevel`):** Hunian bertingkat/bersebelahan membatasi gerakan pliometrik (*Box Jump*, *Burpee*, *Jump Squat*) atau pelepasan beban berat (*Deadlift* konvensional) demi keamanan struktural lantai dan kenyamanan penghuni sekitar.
4. **Ketersediaan & Portabilitas Alat:** Kamar kos umumnya hanya menampung *Bodyweight* (tanpa alat), peralatan portabel berjejak kecil (*Resistance Band*, *Adjustable Dumbbell*, *Yoga/Exercise Mat*, *Doorframe Pull-Up Bar*, atau pemanfaatan furnitur kokoh seperti tepi kasur/kursi untuk *Elevated Push-Up* / *Split Squat*).

### 4.3 Fisiologi Latihan Kekuatan pada Puasa Kering Siang Hari Ramadan
Sintesis meta-analisis dan studi eksperimental latihan resistensi selama *Ramadan Intermittent Fasting (RIF)* (Trabelsi et al., 2012, 2013, 2024; Abaïdia et al., 2020; Aloui et al., 2013; Chtourou et al., 2014) menetapkan prinsip fisiologis berikut:
1. **Abstinensi Cairan Total (*Dry Fasting*) & Risiko Hipohidrasi:** Tidak adanya asupan air sejak fajar hingga terbenam matahari menyebabkan defisit cairan progresif. Latihan dengan kebutuhan metabolik glikolitik tinggi, *density* tinggi (seperti *HIIT/Circuit* berintensitas tinggi atau *high-rep heavy barbell compounds*), dan laju keringat tinggi mempercepat dehidrasi (>1–2% massa tubuh) yang menurunkan volume plasma, kapasitas termoregulasi, koordinasi neuromuskular, dan meningkatkan *Rating of Perceived Exertion (RPE)*.
2. **Ketersediaan Glikogen & Pemulihan Anabolik:** Selama siang hari puasa, resintesis glikogen dan *Muscle Protein Synthesis (MPS)* tertahan hingga waktu berbuka (*Iftar*). Oleh karena itu, latihan di siang hari harus menargetkan **pemeliharaan kekuatan dan massa otot (*strength & muscle maintenance*)** dengan kerusakan otot (*muscle damage*) yang terkendali.
3. **Modulasi Parameter FITT-VP Berbasis Bukti:**
   - **Pembatasan Intensitas Subjektif (RPE):** Direkomendasikan menjaga RPE pada kisaran **$\le 6{,}5\text{–}7{,}0$** (menyisakan **3–4 RIR**, menghindari *muscular failure*) untuk meminimalkan kelelahan sistem saraf pusat (*CNS fatigue*) dan beban kardiotermal.
   - **Pengurangan Volume Total:** Mengurangi total set per sesi sebesar **25–35%** dibandingkan fase normal (*fed state*) terbukti cukup mempertahankan kekuatan (1RM) dan massa otot tanpa memicu katabolisme berlebih.
   - **Perpanjangan Interval Istirahat:** Memperpanjang jeda antarset menjadi **120–180 detik** untuk menjaga denyut jantung, laju keringat, dan pemulihan fosfokreatin (*ATP-PCr*) tanpa mengakumulasi panas tubuh.
   - **Sensitivitas Jendela Temporal (*Hours Until Rehydration*):**
     - **Siang / Tengah Hari (`hoursUntilRehydration > 3.0 jam`):** Risiko dehidrasi kumulatif paling tinggi karena jeda menuju berbuka masih panjang; wajib memilih gerakan berbeban termal/metabolik rendah–sedang (isometrik, tempo terkendali, isolasi/compound ringan) dengan batas RPE ketat ($\le 6{,}5$).
     - **Sore Menjelang Berbuka / *Pre-Iftar* (`hoursUntilRehydration <= 1.5 jam`):** Meskipun kelelahan harian meningkat, rehidrasi dan asupan nutrisi segera tersedia saat berbuka; latihan intensitas moderat ($\text{RPE} \le 7{,}0$) lebih dapat ditoleransi.
     - **Pasca-Berbuka / *Post-Iftar* (`allowsFluidIntake = true`, *Fed State*):** Jendela optimal untuk latihan kekuatan intensitas penuh ($\text{RPE } 7{,}5\text{–}9{,}0$).

---

## 5. Landasan Rekayasa Ontologi (*Ontology Engineering*)

Pengembangan STCO menerapkan standar rekayasa ontologi Ilmu Komputer berikut:
1. **Metodologi *Ontology Development 101* (OD101 — Noy & McGuinness, 2001):** Proses iteratif 7 tahap mulai dari penetapan domain, ruang lingkup, dan *Competency Questions* (CQs), pertimbangan *ontology reuse*, enumerasi istilah, perancangan taksonomi kelas (*TBox*), pendefinisian properti (*RBox*), pembatasan faset (*facets & axioms*), hingga instansiasi (*ABox*).
2. **Spesifikasi Kebutuhan LOT ORSD (Poveda-Villalón et al., 2022):** Dokumentasi kebutuhan fungsional dan nonfungsional secara formal mengikuti templat resmi OEG-UPM (`LOT-resources`).
3. **Formalisme OWL 2 DL ($\mathcal{SROIQ}^{(D)}$) & *Open-World Assumption (OWA)*:** Seluruh skema dikodekan dalam profil **OWL 2 DL** yang *decidable*, dengan pemisahan ketat antara *primitive classes* (`rdfs:subClassOf`) dan *defined classes* (`owl:equivalentClass`), deklarasi disjoin eksplisit (`owl:AllDisjointClasses`), serta `owl:AllDifferent` untuk mengatasi ketiadaan *Unique Name Assumption (UNA)* pada web semantik.
4. **Aturan Inferensi *DL-Safe SWRL*:** Karena perbandingan numerik antar dua variabel individu (seperti `requiredFloorAreaSqm(?e, ?a) <= usableFloorAreaSqm(?env, ?b)`) tidak dapat diekspresikan dengan OWL 2 DL murni tanpa melanggar *decidability*, STCO memformulasikan aturan *DL-Safe SWRL* dengan atom *built-in* (`swrlb:*`) yang dievaluasi oleh *reasoner* **Pellet**, sembari tetap mempertahankan kompatibilitas penuh ontologi inti pada *reasoner* **HermiT**.
5. **Strategi *Soft Reuse* dan Interoperabilitas Semantik:** Alih-alih mengimpor seluruh berkas OWL rujukan secara monolitik (yang berisiko memicu konflik *upper ontology* seperti BFO di EXMO vs. non-BFO di PACO/OPE/LiFT serta membengkakkan TBox dengan ratusan konsep irisan tak relevan seperti olahraga air/salju), STCO menerapkan *soft reuse* (inspirasi pola konseptual + penyelarasan semantik via `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch`, dan `rdfs:seeAlso`).
6. **Evaluasi Dua Pilar — Verifikasi vs. Validasi:**
   - **Verifikasi (*Verification — "Building the ontology right"*):** Uji konsistensi logis (*global consistency*), satisfiabilitas kelas (*TBox satisfiability*), klasifikasi & realisasi otomatis dengan **HermiT** dan **Pellet**, pengujian kontradiksi negatif (*negative contradiction tests*), serta audit kualitas struktural berbasis taksonomi *pitfall* **OOPS!** (Poveda-Villalón et al., 2014).
   - **Validasi (*Validation — "Building the right ontology"*):** Eksekusi kueri **SPARQL 1.1** otomatis untuk memvalidasi pemenuhan seluruh *Competency Questions* (CQs) pada graf hasil inferensi, serta validasi integritas data tertutup (*Closed-World Assumption*) menggunakan **SHACL** untuk menjamin keterpakaian (*consumability*) pada sistem rekomendasi Tahap 2.
