# Tentang CASTO

## 1. Metadata Ontologi

| Atribut | Nilai | Keterangan |
|---|---|---|
| Judul (ID) | Ontologi Latihan Kekuatan Peka Konteks | Judul dalam bahasa Indonesia |
| Judul (EN) | *Context-Aware Strength Training Ontology* | Judul dalam bahasa Inggris |
| Akronim | CASTO | Hasil pemendekan judul bahasa Inggris, dibentuk dari huruf awal tiap kata, dan dipakai untuk menyebut ontologi ini pada bagian selanjutnya |
| Prefiks ontologi | `casto:` | Singkatan lokal untuk *namespace*, mis. `casto:StrengthExercise` |
| *Namespace* | `https://purl.org/casto/ontology#` | Awalan IRI yang dipakai semua istilah di dalam ontologi |
| IRI ontologi | `https://purl.org/casto/ontology` | Pengenal unik ontologi sebagai satu kesatuan (berkas) |
| Bahasa ontologi | OWL 2 DL | Bahasa standar W3C untuk menuliskan ontologi. Menyediakan sintaks konkret (mis. RDF/XML, Turtle) dan membatasi konstruk yang boleh dipakai agar penalaran tetap *decidable* (pasti berhenti) |
| Ekspresivitas logika | $\mathcal{SROIQ}^{(D)}$ | Logika deskripsi yang menjadi landasan formal OWL 2 DL. Menetapkan makna (semantik) tiap konstruk dan fitur logika apa yang tersedia |
| Aturan tambahan | 14 aturan konseptual (22 klausa *DL-safe SWRL*) + 2 aturan pascapenalaran CWA | Aturan di luar kemampuan ekspresi OWL 2 DL, misalnya perbandingan nilai antarproperti numerik (*DL-safe* SWRL pada Pellet) serta negasi sebagai kegagalan (*negation as failure*) pada tahap pascapenalaran SPARQL `CONSTRUCT` |

## 2. Pendahuluan

### 2.1 Ringkasan Eksekutif

CASTO adalah ontologi OWL 2 DL yang menyimpan pengetahuan domain latihan kekuatan (*strength training*) dalam tiga lapisan yang saling terpisah.

- Inti latihan kekuatan: tipe latihan beserta otot agonis, sinergis, dan antagonis; pola gerak; tipe kontraksi; kompleksitas sendi; sendi yang terbebani; modalitas; peralatan; struktur program, sesi, dan preskripsi FITT-VP; serta profil praktisi (tingkat pengalaman, tujuan, dan cedera).
- Lapisan konteks umum: lingkungan spasial (luas lantai efektif, tinggi plafon, batas kebisingan dan benturan, alat yang tersedia) dan kondisi fisiologis-temporal (status puasa, akses cairan, sisa waktu menuju rehidrasi, batas RPE, dan batas risiko dehidrasi).
- Lapisan penalaran: kelas terdefinisi OWL 2 DL, tiga rantai properti, 22 klausa *DL-safe SWRL* (14 aturan konseptual) yang membandingkan atribut kuantitatif latihan dengan atribut konteks, serta dua aturan pascapenalaran *closed-world* (SPARQL `CONSTRUCT`) untuk ketidaktersediaan alat dan penyaringan rekomendasi bebas cedera.

Dari ketiga lapisan tersebut, *reasoner* dapat menyimpulkan secara otomatis: kecocokan atau ketidakcocokan spasial suatu latihan, kontraindikasi fisiologis pada puasa kering, kontraindikasi akibat cedera sendi, latihan pengganti yang mempertahankan pola gerak dan otot primer, strategi adaptasi FITT-VP, serta latihan kandidat bagi praktisi tertentu pada konteks tertentu.

Dua tantangan nyata, yaitu ruang hunian terbatas (kamar indekos) dan latihan siang hari saat puasa kering Ramadan, diperlakukan sebagai kasus uji, bukan sebagai bagian dari definisi inti. Keduanya hadir sebagai individu dari kelas konteks umum, sehingga ontologi tetap merupakan model latihan kekuatan yang berlaku umum. Hasil penalaran dimaterialisasi ke dalam graf statis agar dapat dikueri melalui SPARQL oleh sistem rekomendasi pada tahap berikutnya.

Istilah struktural yang dipakai dokumen ini (lapisan, modul, kelas, properti, dan seterusnya) dibakukan pada bagian 2.6.

### 2.2 Latar Belakang

#### 2.2.1 Gambaran Umum

Latihan kekuatan berperan penting dalam meningkatkan kekuatan otot, ukuran otot (hipertrofi), stabilitas inti, dan kepadatan tulang (ACSM, 2009; Haff & Triplett, 2016).

#### 2.2.2 Permasalahan Nyata

##### Kendala Lingkungan Spasial

- Ruang sempit
- Plafon rendah
- Batasan akustik dan benturan
- Peralatan terbatas

##### Kendala Fisiologis dan Temporal

- Latihan kekuatan pada siang hari saat berpuasa Ramadan (tanpa asupan cairan dan kalori selama 12–14 jam)
- Dampak: meningkatnya risiko hipohidrasi dan kelelahan
- Penyesuaian: intensitas subjektif dibatasi (*Rating of Perceived Exertion*, RPE, tidak melebihi ambang tertentu), volume set dikurangi, dan jeda istirahat antarset diperpanjang

#### 2.2.3 Penelitian Terkait

- Bidang: kebugaran jasmani, kesehatan olahraga, dan kedokteran olahraga.
- Empat ontologi dikaji: LiFT (Coladangelo, 2022), OPE (Foust, 2013), PACO (Kim dkk., 2019), dan EXMO (Liu dkk., 2024).
- Selengkapnya: [`02-literature-review.md`](../01-context/02-literature-review.md)

#### 2.2.4 Kesenjangan

Berdasarkan hasil inspeksi, tidak satu pun dari keempat ontologi yang mampu menjadi basis penalaran deduktif untuk interaksi antara biomekanika latihan kekuatan dan kendala kontekstual.

#### 2.2.5 Solusi yang Diusulkan

Ontologi Latihan Kekuatan Peka Konteks (*Context-Aware Strength Training Ontology*, CASTO) dirancang dengan prinsip pemisahan perhatian (*separation of concerns*, SoC):

- Inti ontologi dimodelkan secara umum
- Konteks dimodelkan pada modul tersendiri (Modul E) dengan dua kelas umum: `SpatialEnvironmentContext` dan `PhysiologicalTemporalContext`
- Aturan deduktif *DL-safe* SWRL

#### 2.2.6 Kontribusi

- Model ontologi latihan kekuatan yang bersifat umum namun mampu mengakomodasi berbagai konteks melalui pendekatan modular dan dukungan penalaran.
- Rancangan ontologi yang mengupayakan keandalan (*reliability*), keterpeliharaan (*maintainability*), dan keterbacaan (*readability*), yang kualitasnya diuji pada tahap evaluasi.

#### 2.2.7 Manfaat

Basis penalaran (*reasoning backbone*) bagi pengembangan sistem rekomendasi latihan kekuatan yang adaptif terhadap konteks di masa mendatang.

### 2.3 Ketentuan

- Fokus pada pengembangan ontologi untuk latihan kekuatan.
- Ontologi wajib dapat memodelkan aktivitas latihan kekuatan dalam konteks ruang hunian terbatas, seperti kamar indekos.
- Ontologi wajib dapat memodelkan aktivitas latihan kekuatan dalam konteks melaksanakan puasa kering pada siang hari di bulan Ramadan.
- Sekumpulan pertanyaan kompetensi wajib mengandung pertanyaan yang tidak atau belum mampu dijawab oleh keempat ontologi rujukan.
- Eksistensi tantangan berimplikasi pada munculnya konteks, tetapi ontologi tetap wajib dikembangkan ke arah yang cenderung bersifat umum sebagai model latihan kekuatan tanpa terlalu terbiaskan oleh konteks—sehingga konteks tetap terakomodasi tanpa mengubah esensi ontologi sebagai model latihan kekuatan.
- Memperhatikan aspek keterpakaian ontologi pada sistem rekomendasi ke depannya.
- Mempelajari dan mengadaptasi keempat ontologi rujukan pada ontologi yang akan dibuat.

### 2.4 Kebutuhan

#### 2.4.1 Kebutuhan Fungsional

| ID | Kebutuhan | Uraian | CQ terkait |
|---|---|---|---|
| KF-01 | Representasi biomekanika dan anatomi | Memodelkan tipe latihan; peran otot (agonis, sinergis, antagonis); regio tubuh (melalui rantai properti, *property chain*); sendi yang terdampak; pola gerak; tipe kontraksi (isotonik, isometrik, isokinetik); jumlah sendi yang terlibat (*compound* atau *isolation*); modalitas; dan peralatan | CQ-01, CQ-02, dan CQ-03 |
| KF-02 | Perancangan program latihan dan keselamatan terhadap cedera | Memodelkan struktur program, sesi, preskripsi FITT-VP, dan kesesuaian dengan tingkat pengalaman; serta menginferensi kontraindikasi secara otomatis akibat cedera atau nyeri pada sendi atau regio tubuh | CQ-04, CQ-05, CQ-06, dan CQ-07 |
| KF-03 | Penalaran konteks spasial dan substitusi otomatis | Menalar kecocokan luas lantai, tinggi plafon, batas kebisingan dan benturan, serta ketersediaan alat pada ruang terbatas; mendeteksi ketidakcocokan spasial; dan menginferensi latihan pengganti yang mempertahankan pola gerak dan otot primer yang sama | CQ-08, CQ-09, CQ-10, dan CQ-11 |
| KF-04 | Penalaran konteks fisiologis puasa kering | Menalar batas RPE dan risiko dehidrasi pada puasa tanpa asupan cairan; menandai latihan yang dikontraindikasikan; dan menyusun strategi adaptasi FITT-VP yang peka terhadap sisa waktu menuju berbuka (rehidrasi), yaitu lebih dari 3 jam (tengah hari) dan 1,5 jam atau kurang (menjelang berbuka), dengan keadaan sesudah berbuka sebagai pembanding | CQ-12, CQ-13, CQ-14, dan CQ-15 |
| KF-05 | Integrasi multikonteks dan keterpakaian | Menginferensi latihan yang aman dan sesuai untuk berbagai kombinasi kendala (kelas `MultiConstraintSafeExercise`; properti `isSuitableForContext`, `isCandidateExerciseFor`, dan rekomendasi tersaring `isRecommendedExerciseFor`) sehingga hasilnya dapat diakses melalui kueri SPARQL | CQ-16 dan CQ-17 |

#### 2.4.2 Kebutuhan Nonfungsional

| ID | Kebutuhan | Uraian | Cara verifikasi |
|---|---|---|---|
| KNF-01 | Kemampuan generalisasi dan netralitas konteks | Konteks spesifik (kamar indekos dan puasa Ramadan) tidak didefinisikan sebagai kelas pada TBox inti. Konteks tersebut direpresentasikan sebagai individu dari kelas konteks umum (`SpatialEnvironmentContext` dan `PhysiologicalTemporalContext`). Kelas terdefinisi seperti `CompactSpaceExercise` dirumuskan lewat sifat umum (luas, tinggi plafon, tingkat kebisingan), bukan lewat nama konteks tertentu, sehingga esensi ontologi sebagai model latihan kekuatan tidak berubah | Tinjauan TBox dan kueri SPARQL pada IRI serta label kelas dan properti inti untuk memastikan tidak ada yang terikat pada satu konteks |
| KNF-02 | Konsistensi logis dan kepatuhan profil OWL 2 DL | Ontologi dasar sesuai profil OWL 2 DL, konsisten, dan tidak memiliki kelas *unsatisfiable*. Ontologi yang diperkaya aturan tetap konsisten saat seluruh aturan *DL-safe* SWRL diaktifkan, sehingga penalaran tetap *decidable* | Pemeriksa profil OWL; *reasoner* (HermiT untuk ontologi dasar, Pellet untuk ontologi dasar beserta aturan); uji konsistensi negatif |
| KNF-03 | Pemakaian ulang terkendali dan interoperabilitas | Pemakaian ulang bersifat lunak (*soft reuse*): ontologi eksternal tidak diimpor dengan `owl:imports`. Sebagai gantinya, entitas CASTO diselaraskan secara eksplisit ke LiFT, OPE, PACO, EXMO, NCIt, UBERON, dan GO melalui `skos:exactMatch` dan `skos:closeMatch` (serta `skos:broadMatch` bila diperlukan) | Kueri SPARQL yang menampilkan seluruh pemetaan beserta ontologi sasarannya; pemeriksaan bahwa tidak ada `owl:imports` ke ontologi tersebut |
| KNF-04 | Kualitas struktural dan anotasi dwibahasa | Setiap kelas dan properti memiliki `rdfs:label` (`@en` dan `@id`), `skos:prefLabel`, dan `schema:description`. Tidak ada temuan *pitfall* OOPS! pada P04 (elemen tak terhubung), P08 (anotasi hilang), P11 (domain atau range kosong), P22 (penamaan tidak konsisten), dan P36 (ekstensi berkas pada URI). Temuan lainnya disertai keputusan (diperbaiki atau diberi alasan pengecualian) | OOPS!; `robot report`; kueri SPARQL yang mencari kelas dan properti tanpa label `@en` atau `@id` |
| KNF-05 | Serialisasi | RDF/XML tersedia sebagai format utama. Format lain (misalnya Turtle) bersifat tambahan dan isinya ekuivalen | Memuat ulang tiap format dan membandingkan graf hasilnya (ROBOT atau rdflib) |
| KNF-06 | Kontrak integritas data | Graf data CASTO (individu contoh dan hasil materialisasi) memenuhi seluruh *shape* SHACL (asumsi dunia tertutup) tanpa satu pun pelanggaran, misalnya setiap latihan wajib memiliki `defaultRPE` dan `requiredFloorAreaSqm` | pySHACL; laporan validasi tanpa pelanggaran |
| KNF-07 | Modularitas dan keterpeliharaan | Modul E (konteks) terpisah dari modul inti. Menambah konteks baru cukup dengan menambah individu atau modul baru, tanpa mengubah aksioma modul inti | Menambahkan satu konteks uji baru, lalu memastikan aksioma modul inti tidak berubah (diff) dan ontologi tetap konsisten |

### 2.5 Ikhtisar Metodologi

#### 2.5.1 Ontology Development 101 (OD101)

CASTO dikembangkan dengan *Ontology Development 101* (Noy & McGuinness, 2001), yaitu proses iteratif tujuh langkah. Kebutuhan fungsional dan nonfungsional pada bagian 2.4 disusun lebih dahulu mengikuti templat ORSD dari LOT (Poveda-Villalón dkk., 2022), sehingga langkah pertama OD101 berangkat dari kebutuhan yang sudah terdokumentasi.

| Langkah OD101 | Kegiatan pada CASTO | Bagian |
|---|---|---|
| 1. Menentukan domain, ruang lingkup, dan *Competency Questions* (CQ) | Domain latihan kekuatan dengan dua konteks uji; 17 CQ, sepuluh di antaranya tidak terjawab oleh keempat ontologi rujukan | 3.1.1 |
| 2. Mempertimbangkan penggunaan ulang | Kajian LiFT, OPE, PACO, dan EXMO; strategi *soft reuse* dengan pemetaan SKOS | 3.1.2 |
| 3. Mengenumerasi istilah penting | Daftar istilah dari CQ dan literatur domain | 3.1.3 |
| 4. Mendefinisikan kelas dan hierarki kelas | Tujuh modul puncak yang saling lepas, dengan pendekatan hibrida (atas-bawah untuk modul, bawah-atas untuk kelas terdefinisi) | 3.1.4 |
| 5. Mendefinisikan properti | Properti objek, properti data, rantai properti, dan properti anotasi | 3.1.5 |
| 6. Mendefinisikan faset properti | Karakteristik properti, domain dan range, faset tipe data, kelas terdefinisi, aksioma saling lepas, dan aturan SWRL | 3.1.6 |
| 7. Membuat instans | Katalog 30 latihan, kosakata terkendali, anatomi, konteks, praktisi, dan contoh program | 3.1.7 |

Proses ini dijalankan secara iteratif. Hasil CQ dan kebutuhan fungsional memengaruhi daftar istilah, lalu kelas dan properti, sedangkan temuan pada tahap instansiasi dapat mengubah faset atau aturan. Seluruh artefak dihasilkan secara programatik dari satu skrip pembangun (Owlready2) sehingga setiap perubahan dapat diulang dan dilacak. Pipeline-nya menghasilkan tiga artefak:

| Artefak | Isi | Reasoner |
|---|---|---|
| Ontologi dasar (`casto.owl`, `casto.ttl`) | TBox, RBox, dan ABox tanpa aturan | HermiT atau Pellet |
| Ontologi dengan aturan (`casto-with-rules.owl`, `casto-with-rules.ttl`) | Ontologi dasar beserta 22 klausa *DL-safe* SWRL | Pellet |
| Graf terinferensi (`casto-inferred.owl`, `casto-inferred.ttl`) | Hasil materialisasi penuh: klasifikasi kelas terdefinisi, rantai properti, asersi 22 klausa SWRL, penutupan hierarki RDFS, dan 2 aturan pascapenalaran CWA | tidak diperlukan (graf statis) |

#### 2.5.2 Penerapan Prinsip *Separation of Concerns* (SoC) untuk Menjaga Kemampuan Generalisasi Ontologi

Ketentuan proyek menuntut ontologi yang tetap berupa model latihan kekuatan umum meskipun lahir dari dua tantangan spesifik. SoC dipakai agar konteks dapat hadir tanpa mengubah inti. Prinsipnya adalah memisahkan tiga hal yang berbeda sifatnya: apa itu latihan kekuatan (inti), dalam keadaan apa latihan dilakukan (konteks), dan bagaimana keduanya dipertemukan (aturan).

| Perhatian | Wujud pada CASTO | Alasan |
|---|---|---|
| Pengetahuan latihan kekuatan | Modul inti: Modul A (`ExerciseType`), B (anatomi), C (peralatan), D (atribut biomekanika), F (praktisi), dan G (program) | Berlaku di konteks apa pun |
| Konteks | Modul E (`TrainingContextEntity`) dengan dua subkelas umum: `SpatialEnvironmentContext` dan `PhysiologicalTemporalContext`, serta `TrainingContext` sebagai penggabung | Konteks dapat berubah tanpa menyentuh inti |
| Penalaran lintas modul | Klausa SWRL pada berkas terpisah dari ontologi dasar | Perbandingan numerik tidak dapat diungkapkan OWL 2 DL murni, dan pemisahan menjaga inti tetap kompatibel dengan HermiT |
| Data konteks spesifik | Individu (ABox), bukan kelas | Menambah konteks cukup dengan menambah individu |

Mekanisme yang menjaga kemampuan generalisasi:

- Konteks spesifik tidak menjadi kelas. Kamar indekos adalah individu dari `IndoorEnvironment`, dan puasa siang Ramadan adalah individu dari `PhysiologicalTemporalContext`.
- Kelas terdefinisi dirumuskan lewat atribut umum. `CompactSpaceExercise` ditentukan oleh luas lantai, tinggi plafon, benturan, dan kebisingan; `DryFastingDaytimeContext` ditentukan oleh status puasa dan akses cairan, bukan oleh kata Ramadan.
- Aturan hanya merujuk properti umum, misalnya `usableFloorAreaSqm` dan `hoursUntilRehydration`, tidak pernah nama konteks tertentu.
- Bukti kemampuan generalisasi disediakan sebagai individu tambahan yang tidak menyentuh TBox: kamar hotel (konteks perjalanan), taman kalistenik terbuka, puasa intermiten terhidrasi 16:8, dan kondisi normal tidak berpuasa.

Bukti dan implikasi penerapan SoC dapat dilihat pada bagian 3.3.1.

### 2.6 Konvensi Istilah

Beberapa istilah struktural mudah tertukar. Tabel berikut menetapkan satu makna tetap untuk tiap istilah, dan dokumen ini tidak memakainya di luar makna tersebut.

| Istilah | Makna tetap dalam dokumen | Contoh |
|---|---|---|
| Lapisan | Pembagian isi ontologi menurut fungsinya: inti latihan kekuatan, konteks umum, dan penalaran (bagian 2.1). Lapisan tidak menambah tingkatan pada struktur modul dan kelas | Lapisan konteks umum diwujudkan oleh Modul E |
| Modul | Bagian tingkat tertinggi hierarki kelas, bertanda Modul A sampai G. Tiap modul diwakili satu kelas puncak, dan ketujuh modul saling lepas | Modul E diwakili `TrainingContextEntity` |
| Inti, modul inti | Modul pengetahuan latihan kekuatan yang bebas dari konteks: Modul A sampai D, F, dan G. Modul E adalah modul konteks. Kata "inti" pada "stabilitas inti" dan `Region_Core` berarti regio tubuh, bukan modul | Modul A (`ExerciseType`) adalah modul inti |
| Ontologi dasar | Berkas `casto.owl` dan `casto.ttl`: seluruh modul (A sampai G) tanpa aturan SWRL | Berbeda dari ontologi dengan aturan dan graf terinferensi (bagian 2.5.1) |
| Kelas | Konsep OWL yang menampung individu, ditulis *UpperCamelCase*. Kelas primitif memakai `rdfs:subClassOf`, kelas terdefinisi memakai `owl:equivalentClass`. Kelas di bawah kelas lain disebut subkelas | `StrengthExercise`, `MuscleGroup` |
| Individu (instans) | Anggota konkret sebuah kelas | `Muscle_Quadriceps`, `Ex_StandardPushUp` |
| Properti | Unsur OWL yang mengaitkan individu. Ada tiga jenis: properti objek (individu ke individu), properti data (individu ke nilai literal), dan properti anotasi (keterangan tentang entitas) | `targetsPrimaryMuscle` (objek), `requiredFloorAreaSqm` (data) |
| Relasi | Tidak dipakai sebagai nama unsur ontologi. Hubungan antara dua individu selalu disebut properti objek | |
| Atribut | Kata umum dalam uraian untuk ciri sebuah entitas, mis. luas lantai atau RPE bawaan. Wujud formalnya adalah properti data atau properti objek yang menunjuk individu tingkat. Pada nama Modul D, "atribut" merujuk kelas yang individunya menjadi nilai ciri tersebut | `requiredFloorAreaSqm`, `hasImpactLevel` |
| Rumpun | Pengelompokan istilah menurut pokok bahasan pada bagian 3.1.3. Rumpun bukan kelas dan bukan modul | Rumpun Latihan, rumpun Peralatan |
| Kelompok otot | Padanan bahasa Indonesia bagi kelas `MuscleGroup`. Kata "kelompok" tidak dipakai di luar istilah ini | `Muscle_Quadriceps` adalah individu kelompok otot |
| Entitas | Sebutan umum untuk kelas, properti, atau individu | |
| Istilah dan pengenal | Istilah adalah kata atau frasa bahasa Indonesia dalam uraian. Pengenal adalah nama pada kode (bahasa Inggris). Pasangannya dicantumkan pada bagian 3.1.3 | tipe latihan dan `ExerciseType` |

Hubungan antaristilah: satu ontologi terdiri atas tujuh modul. Tiap modul memuat satu kelas puncak beserta subkelasnya, dan tiap kelas dapat memiliki individu. Properti mengaitkan individu dengan individu lain (properti objek) atau dengan nilai (properti data).

### 2.7 Arsitektur Ontologi

Desain arsitektur CASTO menerapkan prinsip pemisahan perhatian (*separation of concerns*, SoC) ke dalam empat lapisan konseptual yang saling melengkapi: (1) inti latihan kekuatan yang netral terhadap konteks (Modul A–D, F, dan G), (2) lapisan konteks umum yang modular (Modul E), (3) lapisan penalaran hibrida yang memisahkan deduksi dunia terbuka (*Open-World Assumption*, OWA) dari penyaringan dunia tertutup (*Closed-World Assumption*, CWA), serta (4) lapisan interoperabilitas *soft reuse*, kontrak kualitas SHACL, dan antarmuka konsumsi bagi sistem rekomendasi Tahap 2.

![Arsitektur Konseptual Berlapis Ontologi CASTO](../../assets/casto-architecture.png)

*Gambar 2.1 — Arsitektur konseptual berlapis Ontologi CASTO (sumber vektor tersedia pada [`casto-architecture.svg`](../../assets/casto-architecture.svg)).*

Alur transformasi artefak dari definisi skema hingga graf termaterialisasi yang terverifikasi mengikuti lima tahap berurutan dengan gerbang verifikasi dan validasi otomatis pada bagian hilir:

![Alur Pipeline Rekayasa, Penalaran, dan Evaluasi Ontologi CASTO](../../assets/casto-reasoning-pipeline.png)

*Gambar 2.2 — Alur pipeline rekayasa, penalaran hibrida OWA→CWA, dan evaluasi otomatis CASTO (sumber vektor tersedia pada [`casto-reasoning-pipeline.svg`](../../assets/casto-reasoning-pipeline.svg)).*

## 3. Rekayasa Ontologi

### 3.1 Pengembangan

#### 3.1.1 Pendefinisian Domain dan Ruang Lingkup

##### Domain

Latihan kekuatan (*strength training*) sebagai bentuk latihan resistensi terstruktur untuk meningkatkan kekuatan, hipertrofi, daya tahan otot, daya ledak, dan pemeliharaan kekuatan, dengan prinsip *progressive overload* dan *specificity* (ACSM, 2009; Haff & Triplett, 2016).

##### Ruang Lingkup

| Dalam cakupan | Di luar cakupan |
|---|---|
| Tipe latihan kekuatan beserta atribut biomekanika dan atribut kuantitatifnya (luas lantai, tinggi plafon, RPE bawaan, benturan, kebisingan, beban metabolik, risiko dehidrasi) | Latihan aerobik, olahraga permainan, dan aktivitas harian |
| Anatomi yang relevan: regio tubuh, kelompok otot, dan sendi | Anatomi rinci di luar kelompok otot dan sendi utama (tendon, ligamen, tulang) |
| Peralatan beserta kategori portabilitas | Spesifikasi produk dan merek alat |
| Struktur program, sesi, dan preskripsi FITT-VP | Periodisasi jangka panjang (blok, minggu, dan progresi beban) |
| Praktisi: tingkat pengalaman, tujuan, cedera, dan konteks aktif | Diagnosis klinis dan terapi rehabilitasi |
| Konteks spasial: ruang sempit hingga luas, dalam maupun luar ruangan | Pemodelan geometri ruang secara rinci (denah dan furnitur) |
| Konteks fisiologis-temporal: normal, puasa terhidrasi, dan puasa kering dengan jendela waktu | Hukum dan ketentuan fikih puasa, serta nutrisi dan suplementasi |
| Inferensi kecocokan, kontraindikasi, substitusi, adaptasi, dan kandidat latihan | Algoritma pemeringkatan dan antarmuka sistem rekomendasi (tahap berikutnya) |

##### Pengguna dan Pemelihara

| Aktor | Kebutuhan/Tanggung Jawab |
|---|---|
| Pengembang sistem rekomendasi latihan kekuatan | Mengueri latihan kandidat yang sudah disaring konteks, kemahiran, dan cedera |
| Praktisi umum, termasuk mahasiswa di kamar indekos | Mengetahui latihan yang layak dan penggantinya bila latihan awal tidak cocok dengan ruang |
| Pelatih kebugaran dan praktisi kedokteran olahraga | Menelusuri alasan sebuah latihan dikontraindikasikan dan strategi adaptasi FITT-VP pada kondisi puasa |
| Peneliti representasi pengetahuan | Contoh pemodelan kelas terdefinisi, rantai properti, dan aturan DL-safe pada domain terapan |
| Pengembang dan Pemelihara | Memformalkan taksonomi kelas, rantai properti, serta aturan DL-safe, memvalidasi konsistensi menggunakan reasoner, dan memperbarui basis pengetahuan secara berkala |

##### Pertanyaan Kompetensi (*Competency Questions*, CQ)

- CQ-01 sampai CQ-07 adalah pertanyaan dasar yang sebagian besar sudah dapat dijawab oleh ontologi rujukan.
- CQ-08 sampai CQ-17 adalah pertanyaan kesenjangan (*gap*) yang tidak dapat dijawab oleh keempat ontologi rujukan, sesuai ketentuan pada bagian 2.3.

| ID | Pertanyaan | KF | Terjawab oleh rujukan |
|---|---|---|---|
| CQ-01 | Otot apa saja yang menjadi agonis, sinergis, dan antagonis pada sebuah latihan? | KF-01 | Ya (LiFT) |
| CQ-02 | Regio tubuh mana yang ditargetkan sebuah latihan, dihitung dari otot primernya? | KF-01 | Parsial (LiFT, tanpa inferensi regio) |
| CQ-03 | Latihan apa saja yang berkontraksi isometrik, beserta pola gerak dan peralatan yang dibutuhkan? | KF-01 | Ya (LiFT, OPE) |
| CQ-04 | Sesi apa saja yang dimiliki sebuah program, dan apa preskripsi tiap latihan (set, repetisi, RPE, istirahat, tempo)? | KF-02 | Ya (LiFT, EXMO) |
| CQ-05 | Latihan mana yang sesuai dengan tingkat pengalaman seorang praktisi? | KF-02 | Parsial (tanpa inferensi) |
| CQ-06 | Latihan mana yang dikontraindikasikan bagi praktisi dengan cedera pada sendi tertentu? | KF-02 | Parsial (OPE, EXMO, tanpa inferensi) |
| CQ-07 | Sendi apa yang terdampak oleh sebuah cedera, dan latihan mana yang tidak membebani sendi tersebut? | KF-02 | Parsial |
| CQ-08 | Latihan mana yang memenuhi dimensi spasial (luas lantai dan tinggi plafon) sebuah ruang? | KF-03 | Tidak |
| CQ-09 | Latihan mana yang tidak kompatibel secara spasial dengan sebuah ruang, dan melampaui batas apa? | KF-03 | Tidak |
| CQ-10 | Latihan mana yang memenuhi batas kebisingan dan benturan lantai serta ketersediaan alat sebuah ruang? | KF-03 | Tidak |
| CQ-11 | Apa pengganti sebuah latihan yang tidak cocok dengan ruang, dengan pola gerak dan otot primer yang sama? | KF-03 | Tidak (LiFT hanya `alternativeFor` manual) |
| CQ-12 | Latihan mana yang dikontraindikasikan secara fisiologis pada puasa kering? | KF-04 | Tidak |
| CQ-13 | Latihan mana yang kompatibel secara fisiologis dengan sebuah kondisi puasa (RPE dan risiko dehidrasi dalam ambang)? | KF-04 | Tidak |
| CQ-14 | Strategi adaptasi FITT-VP apa yang berlaku pada kondisi puasa kering, dan bagaimana bedanya antara tengah hari dan menjelang berbuka? | KF-04 | Tidak |
| CQ-15 | Bagaimana batas RPE, risiko dehidrasi, dan durasi sesi berubah antara tengah hari puasa, menjelang berbuka, dan sesudah berbuka? | KF-04 | Tidak |
| CQ-16 | Latihan mana yang layak sekaligus untuk ruang sempit dan puasa kering tengah hari? | KF-05 | Tidak |
| CQ-17 | Latihan mana yang menjadi kandidat bagi seorang praktisi (sesuai tujuan, kemahiran, dan konteks aktif) setelah kontraindikasi cedera disaring? | KF-05 | Tidak |

#### 3.1.2 Pengkajian Penggunaan Kembali Ontologi yang Sudah Ada

##### Strategi Pemakaian Ulang

Empat ontologi rujukan dikaji pada [`02-literature-review.md`](../01-context/02-literature-review.md). Keputusan pemakaian ulang bersifat lunak (*soft reuse*): CASTO mengadopsi pola konseptual dan menautkan entitasnya melalui pemetaan SKOS, tanpa `owl:imports`. Alasannya, mengimpor ontologi rujukan secara utuh berisiko menimbulkan konflik *upper ontology* (EXMO berbasis BFO, sedangkan LiFT, OPE, dan PACO tidak) dan membengkakkan TBox dengan ratusan konsep tak relevan, seperti olahraga air dan salju.

##### Pola yang Diadopsi dari Empat Ontologi Rujukan

| Rujukan | Pola yang diadopsi | Wujud di CASTO |
|---|---|---|
| LiFT | Pemisahan tipe latihan dari kemunculannya dalam program; peran otot agonis, sinergis, dan antagonis; pola gerak, tipe kontraksi, kompleksitas gerakan, modalitas, dan tingkat kesulitan; hierarki program, sesi, dan set; ide latihan alternatif | `ExerciseType` dan `ExercisePrescription`; subproperti `targetsPrimaryMuscle`, `targetsSynergistMuscle`, `targetsAntagonistMuscle`; kelas atribut biomekanika; `TrainingProgram`, `TrainingSession`; `hasContextualSubstitute` sebagai versi inferensial dari `alternativeFor` |
| OPE | Tipe kontraksi isotonik, isometrik, dan isokinetik; taksonomi peralatan berdasarkan portabilitas; luaran kesehatan; kondisi cedera | `MuscleActionType`; `PortableEquipment` dan `HeavyOrStationaryEquipment`; `HealthOutcome` dan `StrengthTrainingOutcome`; `InjuryCondition` |
| PACO | Kelas terdefinisi OWL 2 DL dengan faset tipe data XSD; pasangan properti *inverse*; pola pengubah (intensitas, lokasi) | `StrengthExercise`, `CompactSpaceExercise`, dan `FastingFriendlyExercise` sebagai kelas terdefinisi; pasangan seperti `targetsMuscle` dan `isTargetedByExercise`; `SeverityOrIntensityLevel` |
| EXMO | Kerangka preskripsi FITT-VP; peralatan latihan kekuatan; konsep latihan di rumah dan latihan berat badan; praktik IRI biomedis | Atribut `ExercisePrescription`; katalog peralatan; `Modality_Bodyweight`; pemetaan IRI |

##### Pemetaan ke Ontologi Biomedis Lain

Selain keempat ontologi tersebut, CASTO menautkan entitas anatomi dan luaran ke ontologi biomedis lain.

| Ontologi sasaran | Entitas CASTO yang dipetakan | Properti pemetaan |
|---|---|---|
| NCIt | Kelompok otot (mis. `Muscle_PectoralisMajor` ke `NCIT_C33287`), tiga kepala deltoid (`Muscle_AnteriorDeltoid`, `Muscle_LateralDeltoid`, `Muscle_PosteriorDeltoid` ke `NCIT_C32447`), dan konsep latihan resistensi | `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch` |
| UBERON | Otot lengan bawah (`Muscle_ForearmFlexors`) | `skos:exactMatch` |
| GO | Hipertrofi otot (`Outcome_MuscleHypertrophy` ke `GO_0014896`) | `skos:exactMatch` |

##### Kosakata Anotasi dan Status Rujukan

Kosakata anotasi yang dipakai ulang secara langsung: SKOS (`skos:prefLabel`, `skos:altLabel`, `skos:exactMatch`, `skos:closeMatch`, `skos:broadMatch`), Schema.org (`schema:description`), dan Dublin Core Terms (`dcterms:title`, `dcterms:creator`, `dcterms:license`, `dcterms:created`).

Catatan atas status rujukan: LiFT baru tersedia sebagai berkas salindia, sehingga dirujuk secara konseptual sebagai inspirasi pola pengetahuan. Pemetaan dilakukan dengan hati-hati: memakai `skos:exactMatch` hanya bila maknanya setara satu-ke-satu, `skos:closeMatch` bila hanya mirip, dan `skos:broadMatch` ketika beberapa individu lebih spesifik memetakan ke satu konsep induk yang sama (misalnya ketiga kepala deltoid ke `NCIT_C32447`, agar ketiganya tidak dianggap setara satu sama lain).

#### 3.1.3 Enumerasi Istilah Penting

- Istilah dikumpulkan dari CQ, literatur domain, dan keempat ontologi rujukan.
- Dokumen ini memakai istilah bahasa Indonesia dalam uraiannya.
- Kode sumber (`build_ontology.py`) memakai pengenal berbahasa Inggris.
- Agar pembaca dapat menelusuri uraian ke kode, setiap istilah di bawah dipasangkan dengan pengenalnya.
- Setiap entitas di kode juga memiliki `rdfs:label` berbahasa Inggris (`@en`) dan Indonesia (`@id`), sehingga pengenal, label, dan istilah dokumen merujuk pada hal yang sama.
- Pada tabel rincian, kolom Jenis menunjukkan apakah pengenal itu kelas, properti objek, atau properti data (lihat bagian 2.6).

##### Aturan Penamaan Pengenal

| Jenis | Konvensi | Contoh |
|---|---|---|
| Kelas | *UpperCamelCase* | `StrengthExercise`, `MuscleGroup` |
| Properti objek dan properti data | *lowerCamelCase*, diawali kata penghubung (`has`, `targets`, `requires`, `satisfies`, `is...`) | `hasImpactLevel`, `targetsPrimaryMuscle` |
| Individu | awalan jenis, garis bawah, lalu nama *UpperCamelCase* | `Muscle_Quadriceps`, `Ex_StandardPushUp` |
| Akhiran satuan pada properti data | `Sqm` = meter persegi, `M` = meter, `Min` = menit, `Sec` = detik, `Hours` = jam, `Rank` = peringkat ordinal | `requiredFloorAreaSqm`, `prescribedRestSec` |

##### Awalan Individu

| Awalan | Jenis individu | Kelas asal |
|---|---|---|
| `Ex_` | tipe latihan | `ExerciseType` |
| `Muscle_`, `Joint_`, `Region_` | otot, sendi, regio tubuh | `MuscleGroup`, `AnatomicalJoint`, `BodyRegion` |
| `Pattern_`, `MuscleAction_`, `Complexity_`, `Modality_` | pola gerak, tipe kontraksi, kompleksitas, modalitas | kelas atribut biomekanika |
| `Level_`, `Difficulty_` | skala keparahan atau intensitas, skala kesulitan | `SeverityOrIntensityLevel`, `DifficultyLevel` |
| `Goal_`, `Outcome_` | tujuan latihan, luaran latihan | `TrainingGoal`, `StrengthTrainingOutcome` |
| `Equip_` | peralatan | subkelas `ExerciseEquipment` |
| `Env_`, `Phys_`, `Ctx_`, `Adapt_` | lingkungan spasial, kondisi fisiologis, konteks gabungan, strategi adaptasi | kelas konteks |
| `Injury_`, `Practitioner_` | kondisi cedera, praktisi | `InjuryCondition`, `Practitioner` |
| `Program_`, `Session_`, `Rx_` | program, sesi, preskripsi (*prescription*) | kelas program |

##### Ikhtisar Rumpun Istilah

Istilah ontologi dikelompokkan ke dalam beberapa rumpun pembahasan. Tiap rumpun diperinci pada subbagian yang ditunjukkan kolom terakhir.

| Rumpun | Istilah | Keterangan | Subbagian rincian |
|---|---|---|---|
| Latihan | tipe latihan (*exercise type*), latihan kekuatan, latihan berat badan, latihan kompon (*compound*), latihan isolasi, latihan isotonik, latihan isometrik | Tipe latihan adalah templat gerakan sebelum diresepkan | Istilah Latihan |
| Anatomi | regio tubuh, kelompok otot, sendi, otot agonis (primer), sinergis, antagonis | Otot dikelompokkan ke tiga regio: tubuh atas, tubuh bawah, dan inti | Istilah Anatomi dan Biomekanika |
| Biomekanika | pola gerak, tipe kontraksi, kompleksitas gerak, modalitas, tingkat kesulitan | Pola gerak: dorong dan tarik (horizontal, vertikal), squat, hip hinge, lunge, stabilitas inti, isolasi lengan, pliometrik | Istilah Anatomi dan Biomekanika |
| Atribut kuantitatif latihan | kebutuhan luas lantai (m²), kebutuhan tinggi plafon (m), RPE bawaan, tingkat benturan, tingkat kebisingan, tuntutan metabolik, risiko dehidrasi | Skala ordinal tiga tingkat untuk benturan, kebisingan, metabolik, dan dehidrasi | Istilah Atribut Kuantitatif Latihan |
| Peralatan | tanpa alat, peralatan portabel, perlengkapan bantu berat badan, resistensi elastis, beban bebas kompak, peralatan berat atau stasioner, sistem barbel, mesin stasioner | Dibedakan menurut portabilitas dan kebutuhan ruang | Istilah Peralatan |
| Konteks spasial | lingkungan spasial, lingkungan dalam ruangan, lingkungan dalam ruangan terbatas, lingkungan dalam ruangan luas, lingkungan luar ruangan, luas lantai efektif, tinggi langit-langit, batas peringkat kebisingan, batas peringkat benturan, alat tersedia | Ambang ruang terbatas: luas lantai efektif ≤ 6,0 m² | Istilah Konteks Spasial dan Fisiologis-Temporal |
| Konteks fisiologis-temporal | konteks fisiologis-temporal, puasa, puasa kering, puasa terhidrasi, status berpuasa, akses cairan, durasi puasa berjalan, sisa jam menuju rehidrasi, batas RPE anjuran, batas risiko dehidrasi, durasi sesi anjuran | Puasa kering adalah puasa tanpa akses cairan | Istilah Konteks Spasial dan Fisiologis-Temporal |
| Konteks gabungan | konteks latihan, konteks berkendala spasial tinggi, konteks berkendala fisiologis tinggi, konteks berkendala ganda | Gabungan satu konteks spasial dan satu konteks fisiologis | Istilah Konteks Gabungan, Adaptasi, Praktisi, Tujuan, dan Program |
| Adaptasi | strategi adaptasi FITT-VP | Modifikasi volume, intensitas, istirahat, atau tempo | Istilah Konteks Gabungan, Adaptasi, Praktisi, Tujuan, dan Program |
| Praktisi dan keselamatan | praktisi, tingkat pengalaman, tujuan latihan, kondisi cedera, kontraindikasi | Cedera dikaitkan ke sendi yang terdampak | Istilah Konteks Gabungan, Adaptasi, Praktisi, Tujuan, dan Program |
| Tujuan dan luaran | kekuatan maksimal, hipertrofi otot, daya tahan otot, daya ledak, pemeliharaan kekuatan; peningkatan kekuatan otot, peningkatan kepadatan tulang, peningkatan stabilitas inti | Tujuan adalah sasaran praktisi, luaran adalah efek fisiologis | Istilah Konteks Gabungan, Adaptasi, Praktisi, Tujuan, dan Program |
| Program dan preskripsi | program latihan, sesi latihan, preskripsi latihan, set, repetisi, target RPE, interval istirahat, tempo, durasi sesi, frekuensi mingguan | Komponen FITT-VP | Istilah Konteks Gabungan, Adaptasi, Praktisi, Tujuan, dan Program |
| Hasil inferensi | kompatibel secara spasial, tidak kompatibel secara spasial, kompatibel secara fisiologis, dikontraindikasikan secara fisiologis, layak untuk konteks, substitusi kontekstual, sesuai tingkat kemahiran, dikontraindikasikan bagi praktisi, latihan kandidat | Properti objek yang diturunkan oleh rantai properti dan aturan SWRL | Istilah Hasil Inferensi |

##### Istilah Latihan

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| tipe latihan | `ExerciseType` | Kelas | Templat gerakan sebelum diresepkan; selaras dengan `ExerciseType` pada LiFT |
| latihan kekuatan | `StrengthExercise` | Kelas | Tipe latihan yang bertujuan meningkatkan kekuatan, hipertrofi, atau kepadatan tulang |
| latihan berat badan | `BodyweightStrengthExercise` | Kelas | Tidak memerlukan alat eksternal |
| latihan beralat | `EquipmentAssistedStrengthExercise` | Kelas | Memerlukan alat eksternal, baik beban, pita resistensi, mesin, maupun alat bantu berat badan seperti kursi elevasi |
| latihan kompon | `CompoundStrengthExercise` | Kelas | Melibatkan dua sendi utama atau lebih (*compound*, multi-sendi) |
| latihan isolasi | `IsolationStrengthExercise` | Kelas | Memusatkan kerja pada satu sendi utama (*isolation*, sendi tunggal) |
| latihan isotonik, isometrik | `IsotonicStrengthExercise`, `IsometricStrengthExercise` | Kelas | Kontraksi dinamis dan kontraksi statis |
| latihan layak ruang terbatas | `CompactSpaceExercise` | Kelas | Jejak lantai, plafon, benturan, dan kebisingan kecil |
| latihan berbenturan atau bising tinggi | `HighImpactOrNoisyExercise` | Kelas | Tidak sesuai untuk hunian padat |
| latihan ramah puasa | `FastingFriendlyExercise` | Kelas | RPE, risiko dehidrasi, dan beban metabolik rendah hingga sedang |
| latihan berisiko dehidrasi tinggi | `HighHydrationRiskExercise` | Kelas | Risiko dehidrasi atau beban metabolik tinggi |
| latihan aman multi-kendala | `MultiConstraintSafeExercise` | Kelas | Irisan `CompactSpaceExercise` dan `FastingFriendlyExercise` |

##### Istilah Anatomi dan Biomekanika

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| regio tubuh | `BodyRegion` | Kelas | `Region_UpperBody` (tubuh atas), `Region_LowerBody` (tubuh bawah), `Region_Core` (inti) |
| kelompok otot | `MuscleGroup` | Kelas | 18 individu `Muscle_*`, mis. `Muscle_Quadriceps` (otot paha depan) |
| sendi | `AnatomicalJoint` | Kelas | 7 individu `Joint_*`, mis. `Joint_LumbarSpine` (tulang belakang lumbal) |
| otot agonis (primer) | `targetsPrimaryMuscle` | Properti objek | *Agonist*, penggerak utama |
| otot sinergis | `targetsSynergistMuscle` | Properti objek | *Synergist*, pembantu gerak |
| otot antagonis | `targetsAntagonistMuscle` | Properti objek | *Antagonist*, penyeimbang berlawanan |
| sendi yang terbebani | `placesHighStressOnJoint` | Properti objek | Dasar inferensi kontraindikasi cedera |
| pola gerak | `MovementPattern` | Kelas | `Pattern_HorizontalPush`, `Pattern_VerticalPush`, `Pattern_HorizontalPull`, `Pattern_VerticalPull`, `Pattern_SquatKneeDominant`, `Pattern_HipHinge`, `Pattern_UnilateralLunge`, `Pattern_CoreStability`, `Pattern_ArmIsolation`, `Pattern_ExplosivePlyometric` |
| tipe kontraksi | `MuscleActionType` | Kelas | `MuscleAction_Isotonic`, `MuscleAction_Isometric`, `MuscleAction_Isokinetic` |
| kompleksitas gerak | `MovementComplexity` | Kelas | `Complexity_MultiJoint` (*compound*), `Complexity_SingleJoint` (*isolation*) |
| modalitas | `ExerciseModality` | Kelas | `Modality_Bodyweight`, `Modality_ResistanceBand`, `Modality_FreeWeight`, `Modality_Machine`, `Modality_Plyometric` |
| tingkat kesulitan | `DifficultyLevel` | Kelas | `Difficulty_Beginner` (pemula), `Difficulty_Intermediate` (menengah), `Difficulty_Advanced` (lanjut) |
| skala keparahan atau intensitas | `SeverityOrIntensityLevel` | Kelas | `Level_Low`, `Level_Moderate`, `Level_High`; peringkatnya disimpan pada `hasSeverityRank` (1 sampai 3) |

##### Istilah Atribut Kuantitatif Latihan

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| kebutuhan luas lantai | `requiredFloorAreaSqm` | Properti data | Meter persegi (*square meter*) |
| kebutuhan tinggi plafon | `requiredCeilingClearanceM` | Properti data | Meter; *clearance* berarti ruang bebas vertikal |
| RPE bawaan | `defaultRPE` | Properti data | *Rating of Perceived Exertion*, skala 1 sampai 10 |
| tanpa alat eksternal | `requiresNoExternalEquipment` | Properti data | Bernilai benar bila murni berat badan |
| tingkat benturan | `hasImpactLevel` | Properti objek | Gaya benturan ke lantai |
| tingkat kebisingan | `hasNoiseLevel` | Properti objek | Potensi suara pada hunian |
| tuntutan metabolik | `hasMetabolicDemand` | Properti objek | Kebutuhan energi sistemik |
| risiko dehidrasi | `hasHydrationRisk` | Properti objek | Potensi kehilangan cairan lewat keringat |

##### Istilah Peralatan

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| peralatan latihan | `ExerciseEquipment` | Kelas | Kelas induk peralatan |
| tanpa alat | `NoEquipment` | Kelas | Individu `Equip_None` |
| peralatan portabel | `PortableEquipment` | Kelas | Induk dari tiga kelas berikut |
| perlengkapan bantu berat badan | `BodyweightSupportGear` | Kelas | Matras, permukaan elevasi kokoh, palang kusen pintu |
| resistensi elastis | `ElasticResistanceEquipment` | Kelas | Pita resistensi (*resistance band*) |
| beban bebas kompak | `CompactFreeWeight` | Kelas | *Adjustable dumbbell* dan *kettlebell* |
| peralatan berat atau stasioner | `HeavyOrStationaryEquipment` | Kelas | Induk dari dua kelas berikut |
| sistem barbel | `BarbellSystemEquipment` | Kelas | Barbel dengan rak (`Equip_BarbellAndRack`), stasiun *bench press* (`Equip_BenchPressStation`), dan kotak pliometrik |
| mesin stasioner | `StationaryMachineEquipment` | Kelas | Mesin kabel dan mesin *leg press* |
| alat utama latihan | `requiresPrimaryEquipment` | Properti objek | Satu alat utama per latihan |
| alat yang tersedia | `hasAvailableEquipment` | Properti objek | Daftar alat pada suatu lingkungan |

##### Istilah Konteks Spasial dan Fisiologis-Temporal

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| lingkungan spasial | `SpatialEnvironmentContext` | Kelas | Induk lingkungan dalam dan luar ruangan |
| lingkungan dalam ruangan, luar ruangan | `IndoorEnvironment`, `OutdoorEnvironment` | Kelas | Dibedakan oleh ada atau tidaknya atap |
| dalam ruangan terbatas, luas | `ConstrainedIndoorEnvironment`, `SpaciousIndoorEnvironment` | Kelas | Batas luas lantai efektif 6,0 m² |
| luas lantai efektif, tinggi plafon | `usableFloorAreaSqm`, `ceilingHeightM` | Properti data | Atribut ruang |
| batas peringkat kebisingan, benturan | `maxAllowedNoiseRank`, `maxAllowedImpactRank` | Properti data | Skala 1 sampai 3 |
| konteks fisiologis-temporal | `PhysiologicalTemporalContext` | Kelas | Status puasa, hidrasi, dan jendela waktu |
| tidak berpuasa, berpuasa | `FedPhysiologicalContext`, `FastingPhysiologicalContext` | Kelas | *Fed* berarti sudah makan atau tidak berpuasa |
| puasa kering, puasa terhidrasi | `DryFastingDaytimeContext`, `HydratedFastingContext` | Kelas | Dibedakan oleh akses cairan |
| status berpuasa, akses cairan | `isFastingState`, `allowsFluidIntake` | Properti data | Atribut boolean |
| durasi puasa berjalan | `fastingDurationHours` | Properti data | Jam sejak mulai berpuasa |
| sisa jam menuju rehidrasi | `hoursUntilRehydration` | Properti data | Dasar pembeda tengah hari dan menjelang berbuka |
| batas RPE, batas risiko dehidrasi, durasi sesi anjuran | `recommendedMaxRPE`, `maxAllowedHydrationRiskRank`, `recommendedMaxSessionDurationMin` | Properti data | Ambang yang diterapkan aturan |
| berbuka puasa | *Iftar* | — | Pada pengenal tampil sebagai `PreIftar` (menjelang berbuka) dan `PostIftar` (sesudah berbuka) |

##### Istilah Konteks Gabungan, Adaptasi, Praktisi, Tujuan, dan Program

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| konteks latihan | `TrainingContext` | Kelas | Gabungan satu lingkungan spasial dan satu kondisi fisiologis |
| konteks berkendala spasial, fisiologis, ganda | `HighSpatialConstraintContext`, `HighPhysiologicalConstraintContext`, `DualConstraintTrainingContext` | Kelas | Kelas terdefinisi |
| strategi adaptasi | `AdaptationStrategy` | Kelas | Modifikasi volume, intensitas, istirahat, atau tempo; dihubungkan lewat `recommendsAdaptation` |
| praktisi | `Practitioner` | Kelas | Pengguna latihan |
| tingkat pengalaman | `hasExperienceLevel` | Properti objek | Memakai skala `DifficultyLevel` |
| tujuan latihan | `TrainingGoal` | Kelas | `Goal_MaximalStrength`, `Goal_MuscleHypertrophy`, `Goal_MuscularEndurance`, `Goal_ExplosivePower`, `Goal_StrengthMaintenance` |
| luaran latihan | `StrengthTrainingOutcome` | Kelas | `Outcome_IncreasedMuscleStrength`, `Outcome_MuscleHypertrophy`, `Outcome_IncreasedBoneDensity`, `Outcome_CoreStabilityEnhancement` |
| kondisi cedera | `InjuryCondition` | Kelas | Dikaitkan ke sendi lewat `affectsAnatomicalJoint` |
| program, sesi, preskripsi | `TrainingProgram`, `TrainingSession`, `ExercisePrescription` | Kelas | Hierarki program ke sesi ke preskripsi |
| komponen FITT-VP | `hasWeeklyFrequency` (frekuensi), `prescribedTargetRPE` (intensitas), `prescribedRestSec`, `prescribedTempo`, `prescribedHoldDurationSec`, `hasSessionDurationMin` (waktu), `prescribesExerciseType` (tipe), `prescribedSets`, `prescribedRepsMin`, `prescribedRepsMax` (volume) | Properti data, kecuali `prescribesExerciseType` (properti objek) | Progresi (*progression*) belum dimodelkan |

##### Istilah Hasil Inferensi

| Istilah | Pengenal di kode | Jenis | Keterangan |
|---|---|---|---|
| memenuhi dimensi, alat, akustik dan benturan | `satisfiesSpatialDimensionsOf`, `satisfiesEquipmentOf`, `satisfiesAcousticImpactOf` | Properti objek | Tiga syarat spasial |
| kompatibel, tidak kompatibel secara spasial | `isSpatiallyCompatibleWith`, `isSpatiallyIncompatibleWith` | Properti objek | Latihan terhadap lingkungan |
| kompatibel, dikontraindikasikan secara fisiologis | `isPhysiologicallyCompatibleWith`, `isPhysiologicallyContraindicatedIn` | Properti objek | Latihan terhadap kondisi fisiologis |
| layak untuk konteks | `isSuitableForContext` | Properti objek | Kompatibel spasial dan fisiologis sekaligus |
| substitusi kontekstual | `hasContextualSubstitute` | Properti objek | Pengganti dengan pola gerak dan otot primer sama |
| sesuai tingkat kemahiran | `isSkillAppropriateFor` | Properti objek | Pengalaman praktisi tidak di bawah kesulitan latihan |
| dikontraindikasikan bagi praktisi | `isContraindicatedForPractitioner` | Properti objek | Latihan membebani sendi yang cedera |
| latihan kandidat (mentah) | `isCandidateExerciseFor` | Properti objek | Kandidat positif hasil deduksi OWA (SWRL R14) sebelum penyaringan cedera |
| latihan direkomendasikan (tersaring) | `isRecommendedExerciseFor` | Properti objek | Kandidat yang telah disaring dari kontraindikasi cedera oleh pascapenalaran CWA (`FILTER NOT EXISTS`), siap konsumsi sistem rekomendasi Tahap 2 |

#### 3.1.4 Pendefinisian Kelas dan Hierarki Kelas

Pendekatan yang dipakai bersifat hibrida, yakni:
- Atas-bawah (*top-down*): kategori terluas ditetapkan lebih dahulu, sebelum ada data. Tujuh modul puncak (Modul A sampai G) berasal dari pemisahan perhatian pada bagian 2.5.2 dan diuraikan menjadi subkelas. Kategori seperti ini stabil karena tidak bergantung pada contoh latihan atau konteks tertentu.
- Bawah-atas (*bottom-up*): kelas dirumuskan dari ciri contoh konkret, lalu digeneralisasi menjadi syarat. Ini berlaku bagi kelas terdefinisi di bawah `StrengthExercise` dan kelas konteks. Sebagai contoh, *standard push-up* membutuhkan lantai 2,0 m², plafon 1,5 m, serta benturan dan kebisingan rendah. Ciri-ciri seperti ini disaring menjadi syarat atribut pada `CompactSpaceExercise`. Individu latihan tidak ditempatkan ke kelas tersebut secara manual. Individu hanya dideklarasikan sebagai `ExerciseType` beserta atributnya, lalu *reasoner* yang memasukkannya ke kelas yang syaratnya terpenuhi.
- Hasilnya 59 kelas, yakni 21 kelas terdefinisi (bertanda (D) pada pohon di bawah) dan 38 kelas primitif.

##### Hierarki Kelas

Tanda (D) menandai kelas terdefinisi, sedangkan kelas tanpa tanda adalah kelas primitif. Tujuh kelas puncak di bawah `owl:Thing` masing-masing mewakili satu modul (Modul A sampai G).

```
owl:Thing
├── ExerciseType                          (Modul A: Latihan)
│   └── StrengthExercise (D)
│       ├── BodyweightStrengthExercise (D)
│       ├── EquipmentAssistedStrengthExercise (D)
│       ├── CompoundStrengthExercise (D)
│       ├── IsolationStrengthExercise (D)
│       ├── IsotonicStrengthExercise (D)
│       ├── IsometricStrengthExercise (D)
│       ├── CompactSpaceExercise (D)
│       ├── HighImpactOrNoisyExercise (D)
│       ├── FastingFriendlyExercise (D)
│       ├── HighHydrationRiskExercise (D)
│       └── MultiConstraintSafeExercise (D)
├── AnatomicalStructure                   (Modul B: Anatomi)
│   ├── BodyRegion
│   ├── MuscleGroup
│   └── AnatomicalJoint
├── ExerciseEquipment                     (Modul C: Peralatan)
│   ├── NoEquipment
│   ├── PortableEquipment
│   │   ├── BodyweightSupportGear
│   │   ├── ElasticResistanceEquipment
│   │   └── CompactFreeWeight
│   └── HeavyOrStationaryEquipment
│       ├── BarbellSystemEquipment
│       └── StationaryMachineEquipment
├── BiomechanicalAttribute                (Modul D: Atribut biomekanika dan kualitatif)
│   ├── MovementPattern
│   ├── MuscleActionType
│   ├── MovementComplexity
│   ├── ExerciseModality
│   ├── DifficultyLevel
│   ├── SeverityOrIntensityLevel
│   ├── TrainingGoal
│   └── HealthOutcome
│       └── StrengthTrainingOutcome
├── TrainingContextEntity                 (Modul E: Konteks)
│   ├── SpatialEnvironmentContext
│   │   ├── IndoorEnvironment
│   │   │   ├── ConstrainedIndoorEnvironment (D)
│   │   │   └── SpaciousIndoorEnvironment (D)
│   │   └── OutdoorEnvironment
│   ├── PhysiologicalTemporalContext
│   │   ├── FedPhysiologicalContext (D)
│   │   └── FastingPhysiologicalContext (D)
│   │       ├── DryFastingDaytimeContext (D)
│   │       └── HydratedFastingContext (D)
│   ├── TrainingContext
│   │   ├── HighSpatialConstraintContext (D)
│   │   ├── HighPhysiologicalConstraintContext (D)
│   │   └── DualConstraintTrainingContext (D)
│   └── AdaptationStrategy
├── PractitionerEntity                    (Modul F: Praktisi dan keselamatan)
│   ├── Practitioner
│   └── InjuryCondition
└── TrainingProgramEntity                 (Modul G: Program dan preskripsi)
    ├── TrainingProgram
    ├── TrainingSession
    └── ExercisePrescription
```

##### Kelas Primitif dan Kelas Terdefinisi

| Jenis | Aksioma OWL | Syarat | Dampak pada *reasoner* |
|---|---|---|---|
| Kelas primitif | `rdfs:subClassOf` | Syarat perlu: bila individu anggota kelas, ia memenuhi syarat itu | Keanggotaan harus dinyatakan manual; *reasoner* tidak menyimpulkannya dari atribut |
| Kelas terdefinisi | `owl:equivalentClass` | Syarat perlu dan cukup | Individu yang memenuhi seluruh syarat otomatis menjadi anggota (klasifikasi atau *realization*) |

Ke-21 kelas terdefinisi disajikan di bawah dalam bahasa alami. Bentuk formal dalam notasi logika deskripsi, yang memakai properti dan individu pada bagian 3.1.5 dan 3.1.7, ada pada bagian 3.1.6. Kolom terakhir menunjukkan hasil klasifikasi pada artefak inferensi saat ini.

##### Kelas Terdefinisi pada Modul Latihan (A)

| Kelas | Syarat perlu dan cukup | Anggota hasil inferensi |
|---|---|---|
| `StrengthExercise` | Tipe latihan yang memiliki luaran berupa `StrengthTrainingOutcome` | 30 dari 30 latihan |
| `BodyweightStrengthExercise` | Latihan kekuatan yang tidak memerlukan alat eksternal | 10 |
| `EquipmentAssistedStrengthExercise` | Latihan kekuatan yang memerlukan alat eksternal | 20 |
| `CompoundStrengthExercise` | Latihan kekuatan dengan kompleksitas multi-sendi | 28 |
| `IsolationStrengthExercise` | Latihan kekuatan dengan kompleksitas sendi tunggal | 2 |
| `IsotonicStrengthExercise` | Latihan kekuatan dengan kontraksi isotonik | 27 |
| `IsometricStrengthExercise` | Latihan kekuatan dengan kontraksi isometrik | 3 |
| `CompactSpaceExercise` | Luas lantai ≤ 2,5 m², plafon ≤ 2,2 m, serta benturan dan kebisingan rendah | 19, mis. `Ex_StandardPushUp` |
| `HighImpactOrNoisyExercise` | Benturan tinggi atau kebisingan tinggi | 4, mis. `Ex_JumpSquat` |
| `FastingFriendlyExercise` | Risiko dehidrasi rendah, RPE bawaan ≤ 7,0, dan tuntutan metabolik rendah atau sedang | 19, mis. `Ex_ForearmPlank` |
| `HighHydrationRiskExercise` | Risiko dehidrasi tinggi atau tuntutan metabolik tinggi | 6, mis. `Ex_BarbellBackSquat` |
| `MultiConstraintSafeExercise` | Memenuhi `CompactSpaceExercise` sekaligus `FastingFriendlyExercise` | 18 |

##### Kelas Terdefinisi pada Modul Konteks (E)

| Kelas | Syarat perlu dan cukup | Anggota hasil inferensi |
|---|---|---|
| `ConstrainedIndoorEnvironment` | Lingkungan dalam ruangan dengan luas lantai efektif ≤ 6,0 m² | `Env_BoardingRoom_Minimal`, `Env_BoardingRoom_BodyweightOnly`, `Env_HotelRoom_Travel` |
| `SpaciousIndoorEnvironment` | Lingkungan dalam ruangan dengan luas lantai efektif > 6,0 m² | `Env_CommercialGym`, `Env_HomeGymGarage` |
| `FedPhysiologicalContext` | Status berpuasa bernilai salah | `Phys_NormalFedHydrated`, `Phys_RamadanPostIftar_Evening` |
| `FastingPhysiologicalContext` | Status berpuasa bernilai benar | 3 kondisi, termasuk puasa terhidrasi |
| `DryFastingDaytimeContext` | Berpuasa dan tidak memperbolehkan asupan cairan | `Phys_RamadanDaytime_Midday`, `Phys_RamadanDaytime_PreIftar` |
| `HydratedFastingContext` | Berpuasa tetapi memperbolehkan asupan cairan | `Phys_IntermittentFastingHydrated` |
| `HighSpatialConstraintContext` | Konteks latihan yang lingkungan spasialnya `ConstrainedIndoorEnvironment` | 4 konteks kamar kos |
| `HighPhysiologicalConstraintContext` | Konteks latihan yang kondisi fisiologisnya `DryFastingDaytimeContext` | 2 konteks |
| `DualConstraintTrainingContext` | Memenuhi kedua kelas konteks di atas sekaligus | `Ctx_BoardingRoom_RamadanMidday`, `Ctx_BoardingRoomBodyweight_RamadanPreIftar` |

##### Catatan atas Definisi

Dua catatan pada definisi di atas:

- Kelas terdefinisi merumuskan syarat lewat atribut umum (luas, plafon, status puasa), bukan lewat nama konteks. `DryFastingDaytimeContext` tidak mengandung kata Ramadan, dan `ConstrainedIndoorEnvironment` tidak mengandung kata kamar kos. Inilah yang menjaga kemampuan generalisasi inti ontologi (lihat bagian 2.5.2).
- Karena berlaku asumsi dunia terbuka (OWA), klasifikasi baru terjadi bila atribut yang disyaratkan tercatat. Latihan yang atribut luas lantainya belum diisi tidak akan masuk `CompactSpaceExercise`, tetapi juga tidak dianggap bukan anggota. Kelengkapan atribut itulah yang diperiksa oleh SHACL pada tahap evaluasi.

##### Keputusan Perancangan

Beberapa keputusan perancangan:

- Pembedaan `ExerciseType` dan `StrengthExercise`. `ExerciseType` adalah kelas dasar untuk segala templat gerakan. `StrengthExercise` didefinisikan sebagai `ExerciseType` yang memiliki luaran berupa `StrengthTrainingOutcome` (pola PACO), sehingga keanggotaannya dinalar, bukan ditegaskan.
- Subkelas `StrengthExercise` tidak diisi manual. Individu latihan dideklarasikan hanya sebagai `ExerciseType`, lalu *reasoner* mengklasifikasikannya ke `CompactSpaceExercise`, `FastingFriendlyExercise`, dan seterusnya berdasarkan atribut kuantitatifnya.
- Skala ordinal (rendah, sedang, tinggi) dan tingkat kesulitan dimodelkan sebagai kelas dengan individu bernilai peringkat (`SeverityOrIntensityLevel`, `DifficultyLevel`), bukan sebagai subkelas, agar dapat dibandingkan secara numerik oleh aturan SWRL.
- Konteks spesifik tidak memiliki kelas sendiri (lihat bagian 2.5.2).
- Peralatan dibagi menurut portabilitas, bukan menurut ruangan, agar netral terhadap konteks. `Equip_BenchPressStation` memodelkan satu kesatuan stasiun *bench press* (bangku datar, barbel, dan rak penyangga) agar ketersediaan alat pada lingkungan tanpa barbel tidak keliru dianggap memenuhi syarat `Ex_BarbellBenchPress`. `Equip_PlyometricBox` dikelompokkan pada `BarbellSystemEquipment`, kelas yang mencakup peralatan berjejak besar dan kokoh.

Ketujuh modul puncak (A sampai G) dideklarasikan saling lepas melalui `owl:AllDisjointClasses`. Aksioma saling lepas lainnya dirinci pada bagian 3.1.6.

#### 3.1.5 Pendefinisian Properti

Seluruhnya terdapat 56 properti objek dan 26 properti data. Rincian domain dan range berikut menjadi dasar pembatasan pada bagian 3.1.6.

##### Properti Objek: Biomekanika dan Anatomi

| Properti | Domain | Range | Inverse atau catatan |
|---|---|---|---|
| `targetsMuscle` | `ExerciseType` | `MuscleGroup` | Superproperti tiga peran otot; inverse: `isTargetedByExercise` |
| `targetsPrimaryMuscle` | `ExerciseType` | `MuscleGroup` | Subproperti `targetsMuscle` (agonis) |
| `targetsSynergistMuscle` | `ExerciseType` | `MuscleGroup` | Subproperti `targetsMuscle` |
| `targetsAntagonistMuscle` | `ExerciseType` | `MuscleGroup` | Subproperti `targetsMuscle` |
| `isPartOfBodyRegion` | `MuscleGroup` | `BodyRegion` | Fungsional; inverse: `hasMuscleMember` |
| `targetsBodyRegion` | `ExerciseType` | `BodyRegion` | Diturunkan lewat rantai properti 1 |
| `placesHighStressOnJoint` | `ExerciseType` | `AnatomicalJoint` | Inverse: `isStressedByExercise` |
| `hasMovementPattern` | `ExerciseType` | `MovementPattern` | Fungsional |
| `hasMuscleAction` | `ExerciseType` | `MuscleActionType` | Fungsional |
| `hasMovementComplexity` | `ExerciseType` | `MovementComplexity` | Fungsional |
| `hasModality` | `ExerciseType` | `ExerciseModality` | Fungsional |
| `hasDifficultyLevel` | `ExerciseType` | `DifficultyLevel` | Fungsional |
| `hasImpactLevel` | `ExerciseType` | `SeverityOrIntensityLevel` | Fungsional |
| `hasNoiseLevel` | `ExerciseType` | `SeverityOrIntensityLevel` | Fungsional |
| `hasMetabolicDemand` | `ExerciseType` | `SeverityOrIntensityLevel` | Fungsional |
| `hasHydrationRisk` | `ExerciseType` | `SeverityOrIntensityLevel` | Fungsional |
| `requiresPrimaryEquipment` | `ExerciseType` | `ExerciseEquipment` | Fungsional; inverse: `isPrimaryEquipmentFor` |
| `supportsTrainingGoal` | `ExerciseType` | `TrainingGoal` | |
| `hasIntendedOutcome` | `ExerciseType` | `HealthOutcome` | |

##### Properti Objek: Konteks dan Hasil Inferensi Konteks

| Properti | Domain | Range | Inverse atau catatan |
|---|---|---|---|
| `hasAvailableEquipment` | `SpatialEnvironmentContext` | `ExerciseEquipment` | |
| `hasSpatialContext` | `TrainingContext` | `SpatialEnvironmentContext` | Fungsional |
| `hasPhysiologicalContext` | `TrainingContext` | `PhysiologicalTemporalContext` | Fungsional |
| `recommendsAdaptation` | `TrainingContext` | `AdaptationStrategy` | Diturunkan SWRL R10a sampai R10f |
| `satisfiesSpatialDimensionsOf` | `ExerciseType` | `SpatialEnvironmentContext` | Diturunkan SWRL R1 |
| `satisfiesEquipmentOf` | `ExerciseType` | `SpatialEnvironmentContext` | Diturunkan SWRL R2, R3 |
| `satisfiesAcousticImpactOf` | `ExerciseType` | `SpatialEnvironmentContext` | Diturunkan SWRL R4 |
| `isSpatiallyCompatibleWith` | `ExerciseType` | `SpatialEnvironmentContext` | Diturunkan SWRL R5 |
| `isSpatiallyIncompatibleWith` | `ExerciseType` | `SpatialEnvironmentContext` | Diturunkan SWRL R6a–R6d dan pascapenalaran CWA ketidaktersediaan alat |
| `isPhysiologicallyCompatibleWith` | `ExerciseType` | `PhysiologicalTemporalContext` | Diturunkan SWRL R7 |
| `isPhysiologicallyContraindicatedIn` | `ExerciseType` | `PhysiologicalTemporalContext` | Diturunkan SWRL R8 |
| `isSuitableForContext` | `ExerciseType` | `TrainingContext` | Diturunkan SWRL R9; inverse: `hasSuitableExercise` |
| `hasContextualSubstitute` | `ExerciseType` | `ExerciseType` | Diturunkan SWRL R11; inverse: `isContextualSubstituteFor` |

##### Properti Objek: Praktisi dan Keselamatan

| Properti | Domain | Range | Inverse atau catatan |
|---|---|---|---|
| `hasExperienceLevel` | `Practitioner` | `DifficultyLevel` | Fungsional |
| `hasTrainingGoal` | `Practitioner` | `TrainingGoal` | |
| `hasInjuryCondition` | `Practitioner` | `InjuryCondition` | |
| `affectsAnatomicalJoint` | `InjuryCondition` | `AnatomicalJoint` | |
| `operatesInContext` | `Practitioner` | `TrainingContext` | Fungsional |
| `isSkillAppropriateFor` | `ExerciseType` | `Practitioner` | Diturunkan SWRL R12 |
| `isContraindicatedForPractitioner` | `ExerciseType` | `Practitioner` | Diturunkan SWRL R13 dan rantai properti 2; inverse: `hasContraindicatedExercise` |
| `isCandidateExerciseFor` | `ExerciseType` | `Practitioner` | Diturunkan SWRL R14 (kandidat mentah OWA); inverse: `hasCandidateExercise` |
| `isRecommendedExerciseFor` | `ExerciseType` | `Practitioner` | Dimaterialisasi pascapenalaran CWA SPARQL (`FILTER NOT EXISTS` atas kontraindikasi); inverse: `hasRecommendedExercise` |

##### Properti Objek: Program dan Preskripsi

| Properti | Domain | Range | Inverse atau catatan |
|---|---|---|---|
| `hasTrainingSession` | `TrainingProgram` | `TrainingSession` | Inverse: `isSessionOfProgram` |
| `hasPrescribedExercise` | `TrainingSession` | `ExercisePrescription` | |
| `prescribesExerciseType` | `ExercisePrescription` | `ExerciseType` | Fungsional |
| `designedForContext` | `TrainingSession` | `TrainingContext` | Fungsional |
| `sessionContainsExerciseType` | `TrainingSession` | `ExerciseType` | Diturunkan lewat rantai properti 3 |

##### Rantai Properti (*Property Chain*)

| No. | Rantai | Hasil | Fungsi |
|---|---|---|---|
| 1 | `targetsPrimaryMuscle` ∘ `isPartOfBodyRegion` | `targetsBodyRegion` | Regio tubuh yang ditargetkan latihan (CQ-02) |
| 2 | `hasInjuryCondition` ∘ `affectsAnatomicalJoint` ∘ `isStressedByExercise` | `hasContraindicatedExercise` | Kontraindikasi akibat cedera sendi (CQ-06) |
| 3 | `hasPrescribedExercise` ∘ `prescribesExerciseType` | `sessionContainsExerciseType` | Latihan yang termuat dalam sesi (CQ-04) |

##### Properti Data

Seluruhnya fungsional.

| Properti | Domain | Tipe | Keterangan |
|---|---|---|---|
| `requiredFloorAreaSqm` | `ExerciseType` | `xsd:float` | Luas lantai minimum (m²) |
| `requiredCeilingClearanceM` | `ExerciseType` | `xsd:float` | Tinggi ruang vertikal minimum (m) |
| `defaultRPE` | `ExerciseType` | `xsd:float` | RPE bawaan pada skala 1–10 |
| `requiresNoExternalEquipment` | `ExerciseType` | `xsd:boolean` | Benar bila murni berat badan |
| `usableFloorAreaSqm` | `SpatialEnvironmentContext` | `xsd:float` | Luas lantai efektif (m²) |
| `ceilingHeightM` | `SpatialEnvironmentContext` | `xsd:float` | Tinggi plafon (m) |
| `maxAllowedNoiseRank` | `SpatialEnvironmentContext` | `xsd:int` | Batas peringkat kebisingan (1 sampai 3) |
| `maxAllowedImpactRank` | `SpatialEnvironmentContext` | `xsd:int` | Batas peringkat benturan (1 sampai 3) |
| `isFastingState` | `PhysiologicalTemporalContext` | `xsd:boolean` | Benar bila berpuasa kalori |
| `allowsFluidIntake` | `PhysiologicalTemporalContext` | `xsd:boolean` | Salah pada puasa kering |
| `fastingDurationHours` | `PhysiologicalTemporalContext` | `xsd:float` | Lama puasa berjalan (jam) |
| `hoursUntilRehydration` | `PhysiologicalTemporalContext` | `xsd:float` | Sisa jam menuju rehidrasi |
| `recommendedMaxRPE` | `PhysiologicalTemporalContext` | `xsd:float` | Batas RPE anjuran |
| `maxAllowedHydrationRiskRank` | `PhysiologicalTemporalContext` | `xsd:int` | Batas peringkat risiko dehidrasi |
| `recommendedMaxSessionDurationMin` | `PhysiologicalTemporalContext` | `xsd:int` | Batas durasi sesi (menit) |
| `hasSeverityRank` | `SeverityOrIntensityLevel` | `xsd:int` | Peringkat ordinal 1 sampai 3 |
| `hasLevelRank` | `DifficultyLevel` | `xsd:int` | Peringkat ordinal 1 sampai 3 |
| `prescribedSets` | `ExercisePrescription` | `xsd:int` | Jumlah set |
| `prescribedRepsMin` | `ExercisePrescription` | `xsd:int` | Repetisi minimum per set |
| `prescribedRepsMax` | `ExercisePrescription` | `xsd:int` | Repetisi maksimum per set |
| `prescribedTargetRPE` | `ExercisePrescription` | `xsd:float` | Target RPE |
| `prescribedRestSec` | `ExercisePrescription` | `xsd:int` | Interval istirahat (detik) |
| `prescribedTempo` | `ExercisePrescription` | `xsd:string` | Notasi tempo, mis. `3-1-1-0` atau `isometric` |
| `prescribedHoldDurationSec` | `ExercisePrescription` | `xsd:int` | Durasi tahan isometrik dalam detik (khusus latihan isometrik) |
| `hasSessionDurationMin` | `TrainingSession` | `xsd:int` | Durasi sesi (menit) |
| `hasWeeklyFrequency` | `TrainingProgram` | `xsd:int` | Sesi per minggu |

Peringkat ordinal (`hasSeverityRank` dan `hasLevelRank`) dimodelkan sebagai properti data pada individu tingkat, bukan sebagai urutan kelas, agar perbandingan "tidak melebihi batas" dapat dikerjakan oleh built-in SWRL.

##### Properti Anotasi

Setiap kelas dan properti memiliki `rdfs:label` (`@en` dan `@id`), `skos:prefLabel` (`@en` dan `@id`), `rdfs:comment`, dan `schema:description` (`@id`). Properti pemetaan yang dipakai: `skos:exactMatch`, `skos:closeMatch`, dan `skos:broadMatch`. Metadata ontologi memakai `dcterms:title`, `dcterms:creator`, `dcterms:license` (CC BY 4.0), dan `dcterms:created`, ditambah `owl:versionIRI`.

#### 3.1.6 Pendefinisian Faset Properti

##### Karakteristik Properti

- Fungsional: seluruh 26 properti data, serta 17 properti objek yang bersifat satu nilai per individu (`isPartOfBodyRegion`, `hasMovementPattern`, `hasMuscleAction`, `hasMovementComplexity`, `hasModality`, `hasDifficultyLevel`, `hasImpactLevel`, `hasNoiseLevel`, `hasMetabolicDemand`, `hasHydrationRisk`, `requiresPrimaryEquipment`, `hasSpatialContext`, `hasPhysiologicalContext`, `hasExperienceLevel`, `operatesInContext`, `prescribesExerciseType`, `designedForContext`). Karena OWL tidak menganut *unique name assumption*, kefungsionalan hanya bermakna jika individu dideklarasikan berbeda. Karena itu `owl:AllDifferent` dipasang pada seluruh 22 kelompok individu ABox: latihan, otot, sendi, regio tubuh, pola gerak, tujuan, tingkat keparahan, tingkat kesulitan, tipe kontraksi, kompleksitas, modalitas, alat, cedera, lingkungan, kondisi fisiologis, konteks, praktisi, luaran, strategi adaptasi, program, sesi, dan preskripsi.
- *Inverse*: sepuluh pasang properti objek dua arah, sebagaimana tertera pada tabel bagian 3.1.5.
- Hierarki dan saling lepas properti: `targetsPrimaryMuscle`, `targetsSynergistMuscle`, dan `targetsAntagonistMuscle` adalah subproperti `targetsMuscle` dan dinyatakan saling lepas melalui `owl:AllDisjointProperties`. Kebijakan satu otot satu peran per latihan ini mencegah ambiguitas (seperti otot *hamstring* tercatat sekaligus sinergis dan antagonis pada gerakan *squat* yang sama). Peran penstabil (*stabilizer*) dan pemodelan peran ganda otot biartikular lintas sendi dicatat sebagai batas cakupan Tahap 1 untuk tinjauan pakar pada bagian 3.3.3.
- Rantai properti: tiga rantai pada bagian 3.1.5.

##### Faset Tipe Data

Atribut kuantitatif memakai `xsd:float` (luas, tinggi, dan RPE), `xsd:int` (peringkat, set, repetisi, dan durasi), `xsd:boolean` (status puasa, akses cairan, dan kebutuhan alat), dan `xsd:string` (tempo). Faset pembatasan nilai (`xsd:minInclusive`, `xsd:maxInclusive`, dan `xsd:minExclusive`) dipakai di dalam kelas terdefinisi seperti pada tabel berikut.

##### Aksioma Kelas Terdefinisi (Bentuk Formal)

Penjelasan konsep, definisi dalam bahasa alami, dan contoh anggotanya ada pada bagian 3.1.4; tabel berikut memuat padanan formalnya. Seluruhnya ditulis dengan `owl:equivalentClass` agar diklasifikasikan otomatis oleh HermiT maupun Pellet.

| Kelas | Definisi |
|---|---|
| `StrengthExercise` | `ExerciseType` ⊓ ∃`hasIntendedOutcome`.`StrengthTrainingOutcome` |
| `BodyweightStrengthExercise` | `StrengthExercise` ⊓ `requiresNoExternalEquipment` = true |
| `EquipmentAssistedStrengthExercise` | `StrengthExercise` ⊓ `requiresNoExternalEquipment` = false |
| `CompoundStrengthExercise` | `StrengthExercise` ⊓ `hasMovementComplexity` ∋ `Complexity_MultiJoint` |
| `IsolationStrengthExercise` | `StrengthExercise` ⊓ `hasMovementComplexity` ∋ `Complexity_SingleJoint` |
| `IsotonicStrengthExercise` | `StrengthExercise` ⊓ `hasMuscleAction` ∋ `MuscleAction_Isotonic` |
| `IsometricStrengthExercise` | `StrengthExercise` ⊓ `hasMuscleAction` ∋ `MuscleAction_Isometric` |
| `CompactSpaceExercise` | `StrengthExercise` ⊓ ∃`requiredFloorAreaSqm`.[≤ 2,5] ⊓ ∃`requiredCeilingClearanceM`.[≤ 2,2] ⊓ `hasImpactLevel` ∋ `Level_Low` ⊓ `hasNoiseLevel` ∋ `Level_Low` |
| `HighImpactOrNoisyExercise` | `StrengthExercise` ⊓ (`hasImpactLevel` ∋ `Level_High` ⊔ `hasNoiseLevel` ∋ `Level_High`) |
| `FastingFriendlyExercise` | `StrengthExercise` ⊓ `hasHydrationRisk` ∋ `Level_Low` ⊓ ∃`defaultRPE`.[≤ 7,0] ⊓ (`hasMetabolicDemand` ∋ `Level_Low` ⊔ `hasMetabolicDemand` ∋ `Level_Moderate`) |
| `HighHydrationRiskExercise` | `StrengthExercise` ⊓ (`hasHydrationRisk` ∋ `Level_High` ⊔ `hasMetabolicDemand` ∋ `Level_High`) |
| `MultiConstraintSafeExercise` | `CompactSpaceExercise` ⊓ `FastingFriendlyExercise` |
| `ConstrainedIndoorEnvironment` | `IndoorEnvironment` ⊓ ∃`usableFloorAreaSqm`.[≤ 6,0] |
| `SpaciousIndoorEnvironment` | `IndoorEnvironment` ⊓ ∃`usableFloorAreaSqm`.[> 6,0] |
| `FedPhysiologicalContext` | `PhysiologicalTemporalContext` ⊓ `isFastingState` = false |
| `FastingPhysiologicalContext` | `PhysiologicalTemporalContext` ⊓ `isFastingState` = true |
| `DryFastingDaytimeContext` | `PhysiologicalTemporalContext` ⊓ `isFastingState` = true ⊓ `allowsFluidIntake` = false |
| `HydratedFastingContext` | `PhysiologicalTemporalContext` ⊓ `isFastingState` = true ⊓ `allowsFluidIntake` = true |
| `HighSpatialConstraintContext` | `TrainingContext` ⊓ ∃`hasSpatialContext`.`ConstrainedIndoorEnvironment` |
| `HighPhysiologicalConstraintContext` | `TrainingContext` ⊓ ∃`hasPhysiologicalContext`.`DryFastingDaytimeContext` |
| `DualConstraintTrainingContext` | `HighSpatialConstraintContext` ⊓ `HighPhysiologicalConstraintContext` |

Pada tabel di atas, ∋ berarti `owl:hasValue` (nilai individu tertentu), sedangkan ∃ dengan tanda kurung siku berarti `owl:someValuesFrom` pada faset tipe data XSD. Ambang numerik pada kelas terdefinisi (2,5 m²; 2,2 m; RPE 7,0; 6,0 m²) adalah parameter kalibrasi yang merujuk rentang pada studi literatur (bagian 4.2 dan 4.3), dan dapat ditinjau tanpa mengubah struktur ontologi.

##### Aksioma Saling Lepas (`owl:AllDisjointClasses`)

| Kelas yang dinyatakan saling lepas |
|---|
| Tujuh modul puncak: `ExerciseType`, `AnatomicalStructure`, `ExerciseEquipment`, `BiomechanicalAttribute`, `TrainingContextEntity`, `PractitionerEntity`, `TrainingProgramEntity` |
| `BodyRegion`, `MuscleGroup`, `AnatomicalJoint` |
| `NoEquipment`, `PortableEquipment`, `HeavyOrStationaryEquipment` |
| `BodyweightSupportGear`, `ElasticResistanceEquipment`, `CompactFreeWeight` |
| `BarbellSystemEquipment`, `StationaryMachineEquipment` |
| Delapan kelas atribut biomekanika: `MovementPattern`, `MuscleActionType`, `MovementComplexity`, `ExerciseModality`, `DifficultyLevel`, `SeverityOrIntensityLevel`, `TrainingGoal`, `HealthOutcome` |
| `SpatialEnvironmentContext`, `PhysiologicalTemporalContext`, `TrainingContext`, `AdaptationStrategy` |
| `IndoorEnvironment`, `OutdoorEnvironment`; `ConstrainedIndoorEnvironment`, `SpaciousIndoorEnvironment` |
| `FedPhysiologicalContext`, `FastingPhysiologicalContext`; `DryFastingDaytimeContext`, `HydratedFastingContext` |
| `Practitioner`, `InjuryCondition` |
| `TrainingProgram`, `TrainingSession`, `ExercisePrescription` |
| `BodyweightStrengthExercise`, `EquipmentAssistedStrengthExercise`; `CompoundStrengthExercise`, `IsolationStrengthExercise`; `IsotonicStrengthExercise`, `IsometricStrengthExercise` |

Selain kelas saling lepas, aksioma `owl:AllDisjointProperties` diterapkan pada tiga properti peran otot (`targetsPrimaryMuscle`, `targetsSynergistMuscle`, `targetsAntagonistMuscle`) sehingga *reasoner* menolak setiap pasangan latihan-otot yang diberi lebih dari satu peran.

##### Aturan *DL-safe* SWRL dan Pascapenalaran CWA

Perbandingan numerik antarproperti dan pola gabungan antarindividu tidak dapat dinyatakan oleh OWL 2 DL murni, sehingga ditulis sebagai 14 aturan konseptual (22 klausa *DL-safe* SWRL), dilengkapi 2 aturan pascapenalaran *closed-world* (SPARQL `CONSTRUCT`) untuk logika negasi sebagai kegagalan. Perumusan, daftar, dan contoh penelusurannya dibahas pada bagian 3.2.

#### 3.1.7 Pembuatan Instans

##### Ringkasan Jumlah Individu

Individu dibuat untuk dua tujuan: menyediakan kosakata terkendali dan katalog latihan bagi sistem rekomendasi, serta menyediakan data uji untuk CQ dan SHACL. Ringkasan jumlahnya sebagai berikut.

| Jenis individu | Jumlah | Isi |
|---|---|---|
| Kosakata terkendali | 35 | 3 tingkat keparahan, 3 tingkat kesulitan, 3 tipe kontraksi, 2 kompleksitas, 5 modalitas, 10 pola gerak, 5 tujuan, 4 luaran |
| Anatomi | 28 | 3 regio, 18 kelompok otot, 7 sendi |
| Peralatan | 12 | Tanpa alat dan 11 jenis alat |
| Latihan | 30 | Katalog `ExerciseType` |
| Lingkungan spasial | 6 | Contoh dari ruang sempit hingga luas |
| Kondisi fisiologis | 5 | Normal, tiga jendela Ramadan, dan puasa intermiten terhidrasi |
| Konteks gabungan | 5 | Kombinasi lingkungan dan kondisi |
| Strategi adaptasi | 6 | Dikaitkan ke konteks oleh R10a sampai R10f |
| Cedera | 4 | Lutut, punggung bawah, bahu, dan pergelangan tangan |
| Praktisi | 4 | Persona uji |
| Program, sesi, preskripsi | 2, 2, 7 | Contoh FITT-VP |
| Total | 146 | |

##### Kosakata dan Anatomi

- Tingkat keparahan: `Level_Low` (1), `Level_Moderate` (2), `Level_High` (3). Tingkat kesulitan: `Difficulty_Beginner` (1), `Difficulty_Intermediate` (2), `Difficulty_Advanced` (3).
- Tujuan: kekuatan maksimal, hipertrofi, daya tahan otot, daya ledak, dan pemeliharaan kekuatan. Luaran: peningkatan kekuatan otot, hipertrofi otot, peningkatan kepadatan tulang, dan peningkatan stabilitas inti.
- Regio tubuh atas memuat sepuluh otot (dada, tiga kepala deltoid, trisep, bisep, latissimus dorsi, rhomboid, trapezius, dan fleksor lengan bawah). Regio inti memuat empat otot (erector spinae, rectus abdominis, transverse abdominis, dan oblik). Regio tubuh bawah memuat empat otot (gluteus maximus, kuadrisep, hamstring, dan betis). Sendi: bahu, siku, pergelangan tangan, lumbal, pinggul, lutut, dan pergelangan kaki.
- Peralatan: tanpa alat (`Equip_None`); matras, permukaan elevasi kokoh, dan palang pull-up kusen pintu (perlengkapan bantu berat badan); pita resistensi; *adjustable dumbbell* dan *kettlebell*; barbel dengan rak, stasiun *bench press* (`Equip_BenchPressStation`), dan kotak pliometrik; mesin kabel dan mesin *leg press*.

##### Katalog Latihan

Seluruh latihan dideklarasikan hanya sebagai `ExerciseType`. Atribut RPE dan hidrasi pada tabel berikut dipakai oleh R7 dan R8, dan atribut lantai, plafon, benturan, dan kebisingan dipakai oleh R1 sampai R6.

| Latihan | Pola gerak | Alat utama | Lantai (m²) | Plafon (m) | RPE | Kebisingan / benturan | Risiko dehidrasi |
|---|---|---|---|---|---|---|---|
| Barbell Back Squat | Squat | Barbel dan rak | 6,5 | 2,4 | 8,5 | Sedang / Sedang | Tinggi |
| Conventional Barbell Deadlift | Hip hinge | Barbel dan rak | 6,0 | 2,2 | 8,5 | Tinggi / Tinggi | Tinggi |
| Barbell Bench Press | Dorong horizontal | Stasiun bench press | 5,5 | 2,2 | 8,0 | Sedang / Rendah | Sedang |
| Standing Barbell Overhead Press | Dorong vertikal | Barbel dan rak | 4,5 | 2,6 | 8,0 | Rendah / Rendah | Sedang |
| Barbell Bent-Over Row | Tarik horizontal | Barbel dan rak | 5,0 | 2,2 | 8,0 | Sedang / Rendah | Sedang |
| Cable Lat Pulldown | Tarik vertikal | Mesin kabel | 4,0 | 2,5 | 7,0 | Sedang / Rendah | Rendah |
| 45-Degree Leg Press | Squat | Mesin leg press | 5,0 | 2,2 | 7,5 | Sedang / Rendah | Sedang |
| Plyometric Box Jump | Pliometrik | Kotak pliometrik | 4,0 | 2,6 | 8,5 | Tinggi / Tinggi | Tinggi |
| High-Intensity Burpee | Pliometrik | Tanpa alat | 2,8 | 2,5 | 9,0 | Tinggi / Tinggi | Tinggi |
| Bodyweight Jump Squat | Pliometrik | Tanpa alat | 2,2 | 2,6 | 8,5 | Tinggi / Tinggi | Tinggi |
| Standard Push-Up | Dorong horizontal | Tanpa alat | 2,0 | 1,5 | 6,5 | Rendah / Rendah | Rendah |
| Incline Push-Up | Dorong horizontal | Kursi atau tepi kasur | 1,8 | 1,8 | 5,5 | Rendah / Rendah | Rendah |
| Pike Push-Up | Dorong vertikal | Tanpa alat | 2,0 | 1,8 | 7,0 | Rendah / Rendah | Rendah |
| Tempo Bodyweight Squat | Squat | Tanpa alat | 1,5 | 2,1 | 6,0 | Rendah / Rendah | Rendah |
| Isometric Wall Sit | Squat (isometrik) | Tanpa alat | 1,2 | 2,0 | 6,0 | Rendah / Rendah | Rendah |
| Bodyweight Glute Bridge | Hip hinge | Tanpa alat | 1,8 | 1,2 | 5,5 | Rendah / Rendah | Rendah |
| Single-Leg Glute Bridge | Hip hinge | Tanpa alat | 1,8 | 1,2 | 6,5 | Rendah / Rendah | Rendah |
| Bulgarian Split Squat | Lunge | Kursi atau tepi kasur | 2,2 | 2,1 | 7,5 | Rendah / Rendah | Sedang |
| Forearm Plank | Stabilitas inti (isometrik) | Tanpa alat | 1,8 | 1,2 | 6,0 | Rendah / Rendah | Rendah |
| Dead Bug Isometric Hold | Stabilitas inti (isometrik) | Tanpa alat | 1,8 | 1,2 | 5,0 | Rendah / Rendah | Rendah |
| Doorframe Pull-Up | Tarik vertikal | Palang kusen pintu | 1,5 | 2,3 | 8,0 | Rendah / Rendah | Sedang |
| Resistance Band Seated Row | Tarik horizontal | Pita resistensi | 2,0 | 1,6 | 6,0 | Rendah / Rendah | Rendah |
| Resistance Band Chest Press | Dorong horizontal | Pita resistensi | 1,8 | 2,0 | 6,0 | Rendah / Rendah | Rendah |
| Resistance Band Romanian Deadlift | Hip hinge | Pita resistensi | 1,6 | 2,1 | 6,5 | Rendah / Rendah | Rendah |
| Resistance Band Biceps Curl | Isolasi lengan | Pita resistensi | 1,2 | 2,0 | 5,5 | Rendah / Rendah | Rendah |
| Half-Kneeling Band Overhead Press | Dorong vertikal | Pita resistensi | 1,6 | 2,0 | 6,0 | Rendah / Rendah | Rendah |
| Dumbbell Goblet Squat | Squat | Adjustable dumbbell | 1,8 | 2,1 | 6,5 | Rendah / Rendah | Rendah |
| Dumbbell Floor Press | Dorong horizontal | Adjustable dumbbell | 2,0 | 1,4 | 6,5 | Rendah / Rendah | Rendah |
| Standing Dumbbell Hammer Curl | Isolasi lengan | Adjustable dumbbell | 1,2 | 2,1 | 5,5 | Rendah / Rendah | Rendah |
| Supported One-Arm Dumbbell Row | Tarik horizontal | Adjustable dumbbell | 2,0 | 1,8 | 6,5 | Rendah / Rendah | Rendah |

Setiap latihan juga memiliki tipe kontraksi, kompleksitas, modalitas, tingkat kesulitan, tuntutan metabolik, otot primer, sinergis, dan antagonis, sendi yang terbebani, tujuan, dan luaran. Selain itu, beberapa latihan dipetakan langsung ke rujukan (mis. `Ex_DumbbellHammerCurl` ke LiFT, serta `Ex_StandardPushUp` dan `Ex_DoorframePullUp` ke PACO).

##### Lingkungan Spasial

Hanya `Env_BoardingRoom_Minimal` dan `Env_BoardingRoom_BodyweightOnly` yang mewakili tantangan kamar indekos; keempat lainnya membuktikan bahwa skema berlaku umum.

| Individu | Kelas | Lantai (m²) | Plafon (m) | Batas kebisingan / benturan | Alat tersedia |
|---|---|---|---|---|---|
| `Env_CommercialGym` | `IndoorEnvironment` | 80,0 | 3,8 | 3 / 3 | Seluruh 11 alat |
| `Env_HomeGymGarage` | `IndoorEnvironment` | 16,0 | 2,8 | 2 / 2 | Matras, elevasi kokoh, palang kusen, pita, dumbbell, kettlebell |
| `Env_BoardingRoom_Minimal` | `IndoorEnvironment` | 2,5 | 2,5 | 1 / 1 | Matras, elevasi kokoh, pita, dumbbell |
| `Env_BoardingRoom_BodyweightOnly` | `IndoorEnvironment` | 2,0 | 2,4 | 1 / 1 | Matras, elevasi kokoh |
| `Env_HotelRoom_Travel` | `IndoorEnvironment` | 2,4 | 2,5 | 1 / 1 | Pita |
| `Env_OutdoorCalisthenicsPark` | `OutdoorEnvironment` | 50,0 | 10,0 | 3 / 3 | Palang pull-up, pita |

##### Kondisi Fisiologis-Temporal

| Individu | Puasa | Akses cairan | Durasi puasa (jam) | Sisa jam ke rehidrasi | Batas RPE | Batas peringkat dehidrasi | Durasi sesi maks (menit) |
|---|---|---|---|---|---|---|---|
| `Phys_NormalFedHydrated` | Tidak | Ya | 0 | 0 | 9,5 | 3 | 75 |
| `Phys_RamadanDaytime_Midday` | Ya | Tidak | 8,5 | 5,0 | 6,5 | 1 | 35 |
| `Phys_RamadanDaytime_PreIftar` | Ya | Tidak | 12,5 | 1,0 | 7,0 | 1 | 40 |
| `Phys_RamadanPostIftar_Evening` | Tidak | Ya | 0 | 0 | 8,5 | 3 | 60 |
| `Phys_IntermittentFastingHydrated` | Ya | Ya | 14,0 | 0 | 8,0 | 2 | 50 |

##### Konteks Gabungan

| Individu | Lingkungan | Kondisi fisiologis |
|---|---|---|
| `Ctx_Gym_NormalFed` | `Env_CommercialGym` | `Phys_NormalFedHydrated` |
| `Ctx_BoardingRoom_NormalFed` | `Env_BoardingRoom_Minimal` | `Phys_NormalFedHydrated` |
| `Ctx_BoardingRoom_RamadanMidday` | `Env_BoardingRoom_Minimal` | `Phys_RamadanDaytime_Midday` |
| `Ctx_BoardingRoomBodyweight_RamadanPreIftar` | `Env_BoardingRoom_BodyweightOnly` | `Phys_RamadanDaytime_PreIftar` |
| `Ctx_BoardingRoom_RamadanPostIftar` | `Env_BoardingRoom_Minimal` | `Phys_RamadanPostIftar_Evening` |

##### Strategi Adaptasi

Enam individu `AdaptationStrategy` dikaitkan ke konteks oleh aturan R10a sampai R10f.

| Individu | Isi | Dipicu oleh |
|---|---|---|
| `Adapt_ReduceVolume30Pct` | Kurangi volume set sekitar 25–35% | R10a |
| `Adapt_CapRPEAt7` | Batasi RPE ≤ 7,0 (3–4 RIR) | R10b |
| `Adapt_ExtendRestInterval120s` | Perpanjang istirahat antarset menjadi 120–180 detik | R10c |
| `Adapt_AvoidHighSweatMiddayWindow` | Hindari latihan pemicu keringat tinggi; utamakan isometrik dan tempo terkendali | R10d (sisa jam > 3) |
| `Adapt_PreIftarModerateWindow` | Manfaatkan jendela moderat menjelang berbuka (sesi 30–40 menit) | R10e (sisa jam ≤ 1,5) |
| `Adapt_ControlledTempoLowNoise` | Tempo eksentrik terkontrol (3-1-1) tanpa lompatan atau bantingan beban | R10f (ruang ≤ 6,0 m²) |

##### Kondisi Cedera dan Praktisi

| Cedera | Sendi yang terdampak |
|---|---|
| `Injury_KneePatellofemoralPain` | Lutut |
| `Injury_LowerBackLumbarStrain` | Tulang belakang lumbal |
| `Injury_ShoulderImpingement` | Bahu |
| `Injury_WristTendonitis` | Pergelangan tangan |

| Praktisi | Pengalaman | Tujuan | Cedera | Konteks aktif |
|---|---|---|---|---|
| `Practitioner_Budi_GymNormal` | Menengah | Hipertrofi | Tidak ada | `Ctx_Gym_NormalFed` |
| `Practitioner_Rina_GymKneeInjury` | Pemula | Pemeliharaan kekuatan | Nyeri lutut patellofemoral | `Ctx_Gym_NormalFed` |
| `Practitioner_Andi_KosRamadanMidday` | Pemula | Pemeliharaan kekuatan | Ketegangan punggung bawah | `Ctx_BoardingRoom_RamadanMidday` |
| `Practitioner_Fajar_KosRamadanPreIftar` | Menengah | Hipertrofi | Tidak ada | `Ctx_BoardingRoomBodyweight_RamadanPreIftar` |

##### Program, Sesi, dan Preskripsi

Dua program contoh menunjukkan bahwa struktur FITT-VP yang sama dapat dipakai pada kondisi normal maupun pada konteks ganda.

| Program | Sesi | Konteks | Preskripsi |
|---|---|---|---|
| `Program_GeneralFullBody_Normal` (3 sesi per minggu) | `Session_NormalGym_DayA` (60 menit) | `Ctx_Gym_NormalFed` | Barbell Back Squat 4 × 6–8, RPE 8,0, istirahat 150 detik; Barbell Bench Press 4 × 6–8, RPE 8,0, istirahat 150 detik; Barbell Bent-Over Row 3 × 8–10, RPE 7,5, istirahat 120 detik |
| `Program_KosRamadan_Maintenance` (3 sesi per minggu) | `Session_KosRamadan_MiddayA` (30 menit) | `Ctx_BoardingRoom_RamadanMidday` | Dumbbell Floor Press 2 × 8–10, RPE 6,5, istirahat 120 detik; Resistance Band Seated Row 2 × 10–12, RPE 6,0, istirahat 120 detik; Glute Bridge 2 × 12–15, RPE 5,5, istirahat 120 detik; Dead Bug Isometric Hold 2 × 30 detik (`prescribedHoldDurationSec = 30`), RPE 5,0, istirahat 120 detik |

### 3.2 Perumusan Aturan

Bagian ini menjelaskan aturan inferensi CASTO: mengapa diperlukan, bagaimana ditulis, apa saja isinya, dan bagaimana aturan bekerja bersama aksioma OWL serta pascapenalaran CWA. Sumber kebenaran tunggal (*single source of truth*) adalah `SWRL_RULE_SPECS` pada `src/ontology/rules/apply_rules.py`, yang secara otomatis menghasilkan berkas human-readable `casto_rules.swrl`, menyuntikkan aturan ke ontologi, lalu mengeksekusinya via Pellet.

#### 3.2.1 Alasan Aturan Diperlukan

OWL 2 DL sudah menangani sebagian besar penalaran CASTO: klasifikasi kelas terdefinisi, properti *inverse*, dan tiga rantai properti. Tiga jenis penalaran berikut tidak terjangkau OWL 2 DL murni.

| Kebutuhan | Contoh pada CASTO | Mengapa tidak cukup dengan OWL |
|---|---|---|
| Membandingkan dua nilai numerik dari properti berbeda | `requiredFloorAreaSqm` milik latihan ≤ `usableFloorAreaSqm` milik ruang | Faset XSD hanya membandingkan nilai dengan konstanta, bukan dengan nilai properti individu lain |
| Menghubungkan beberapa individu dalam satu pola gabungan | Latihan pengganti (R11) mempertemukan dua latihan, satu konteks, satu ruang, satu pola gerak, dan satu otot | Pola seperti ini keluar dari struktur pohon yang dijaga OWL 2 DL agar tetap *decidable* |
| Menurunkan properti objek baru antarindividu dari hasil perbandingan | `isSpatiallyCompatibleWith`, `isSuitableForContext`, `recommendsAdaptation` | Kelas terdefinisi hanya mengelompokkan individu, tidak menghubungkan dua individu berbeda lewat properti objek |

Untuk itu dipakai aturan SWRL (*Semantic Web Rule Language*) berbentuk *DL-safe*: setiap variabel pada aturan hanya terikat pada individu bernama di ABox (Motik dkk., 2005). Seluruh latihan, ruang, kondisi, konteks, dan praktisi pada CASTO adalah individu bernama, sehingga pembatasan ini tidak mengurangi cakupan aturan, sementara penalaran tetap *decidable*.

Pembagian berkas menjaga kompatibilitas: ontologi dasar tidak memuat aturan, sedangkan aturan disuntikkan pada salinan terpisah (`with-rules`) dan dievaluasi Pellet. Hasilnya dimaterialisasi ke graf statis (`inferred`) agar dapat dikueri SPARQL tanpa menjalankan *reasoner* ulang.

#### 3.2.2 Konvensi Penulisan Aturan

Aturan ditulis dalam bentuk implikasi: anteseden (syarat, atom dipisah koma) menuju konsekuen (hasil).

Variabel yang konsisten dipakai pada semua aturan.

| Variabel | Mewakili | Variabel | Mewakili |
|---|---|---|---|
| `?e`, `?e1`, `?e2` | latihan | `?env` | lingkungan spasial |
| `?phys` | kondisi fisiologis | `?ctx` | konteks latihan gabungan |
| `?p` | praktisi | `?inj`, `?j` | cedera, sendi |
| `?nl`, `?il`, `?hr` | individu tingkat (`Level_*`) untuk kebisingan, benturan, risiko dehidrasi | `?eNoise`, `?eImp`, `?eHyd` | peringkat angka dari tingkat tersebut |

Atom *built-in* yang dipakai untuk perbandingan angka.

| Pengenal di kode | Padanan | Pengenal di kode | Padanan |
|---|---|---|---|
| `lessThanOrEqual` | ≤ | `greaterThan` | > |
| `greaterThanOrEqual` | ≥ | | |

Pada dokumen SWRL (`casto_rules.swrl`, dihasilkan otomatis dari `apply_rules.py`) atom ini ditulis dengan awalan `swrlb:`; pada `apply_rules.py` ditulis tanpa awalan.

Tingkat ordinal memerlukan perlakuan khusus. `Level_Low`, `Level_Moderate`, dan `Level_High` adalah individu, sehingga tidak dapat dibandingkan langsung. Peringkatnya disimpan sebagai angka pada `hasSeverityRank` (1, 2, 3), lalu aturan membandingkan angka tersebut. Pola yang sama berlaku untuk `hasLevelRank` pada tingkat kesulitan.

Pengenal aturan berbentuk `R{nomor}_{NamaDeskriptif}`. Ada 14 aturan konseptual (R1 sampai R14) yang diwujudkan sebagai 22 klausa *DL-safe* SWRL—karena R6 dipecah menjadi empat klausa (R6a luas lantai, R6b benturan, R6c tinggi plafon, R6d kebisingan) dan R10 menjadi enam klausa (R10a sampai R10f)—ditambah dua aturan pascapenalaran CWA (P1 dan P2) berbasis SPARQL `CONSTRUCT` untuk kondisi yang memerlukan negasi sebagai kegagalan (*negation as failure*).

#### 3.2.3 Daftar Aturan

| Klausa | Jenis | Anteseden (ringkas) | Konsekuen | CQ |
|---|---|---|---|---|
| R1 | Spasial | Luas lantai dan tinggi plafon yang dibutuhkan ≤ yang tersedia | `satisfiesSpatialDimensionsOf` | CQ-08 |
| R2 | Spasial | Latihan tanpa alat eksternal | `satisfiesEquipmentOf` | CQ-10 |
| R3 | Spasial | Alat utama latihan termasuk alat yang tersedia di ruang | `satisfiesEquipmentOf` | CQ-10 |
| R4 | Spasial | Peringkat kebisingan dan benturan latihan ≤ batas ruang | `satisfiesAcousticImpactOf` | CQ-10 |
| R5 | Spasial | R1, R2 atau R3, dan R4 terpenuhi | `isSpatiallyCompatibleWith` | CQ-08, CQ-10 |
| R6a | Spasial | Luas lantai dibutuhkan > luas efektif ruang | `isSpatiallyIncompatibleWith` | CQ-09 |
| R6b | Spasial | Peringkat benturan lantai latihan > batas ruang | `isSpatiallyIncompatibleWith` | CQ-09 |
| R6c | Spasial | Tinggi plafon dibutuhkan > tinggi plafon ruang | `isSpatiallyIncompatibleWith` | CQ-09 |
| R6d | Spasial | Peringkat kebisingan latihan > batas kebisingan ruang | `isSpatiallyIncompatibleWith` | CQ-09 |
| R7 | Fisiologis | RPE bawaan ≤ batas RPE konteks dan peringkat risiko dehidrasi ≤ batas konteks | `isPhysiologicallyCompatibleWith` | CQ-13 |
| R8 | Fisiologis | Puasa kering dan peringkat risiko dehidrasi latihan > batas konteks | `isPhysiologicallyContraindicatedIn` | CQ-12 |
| R9 | Gabungan | Latihan kompatibel secara spasial dan fisiologis dengan kedua bagian konteks | `isSuitableForContext` | CQ-16 |
| R10a | Adaptasi | Puasa kering | `recommendsAdaptation` ke `Adapt_ReduceVolume30Pct` | CQ-14 |
| R10b | Adaptasi | Puasa kering | `recommendsAdaptation` ke `Adapt_CapRPEAt7` | CQ-14 |
| R10c | Adaptasi | Puasa kering | `recommendsAdaptation` ke `Adapt_ExtendRestInterval120s` | CQ-14 |
| R10d | Adaptasi | Puasa kering dan sisa jam menuju rehidrasi > 3,0 | `recommendsAdaptation` ke `Adapt_AvoidHighSweatMiddayWindow` | CQ-14, CQ-15 |
| R10e | Adaptasi | Puasa kering dan sisa jam menuju rehidrasi ≤ 1,5 | `recommendsAdaptation` ke `Adapt_PreIftarModerateWindow` | CQ-14, CQ-15 |
| R10f | Adaptasi | Ruang dalam ruangan dengan luas lantai efektif ≤ 6,0 m² | `recommendsAdaptation` ke `Adapt_ControlledTempoLowNoise` | CQ-14 |
| R11 | Substitusi | Latihan e1 tidak kompatibel secara spasial dengan ruang konteks, e2 layak pada konteks itu, serta pola gerak dan otot primer sama | `hasContextualSubstitute` (e1 ke e2) | CQ-11 |
| R12 | Praktisi | Peringkat pengalaman praktisi ≥ peringkat kesulitan latihan | `isSkillAppropriateFor` | CQ-05 |
| R13 | Praktisi | Latihan membebani sendi yang terdampak cedera praktisi | `isContraindicatedForPractitioner` | CQ-06, CQ-07 |
| R14 | Praktisi | Latihan mendukung tujuan praktisi, layak pada konteks aktif, dan sesuai kemahiran | `isCandidateExerciseFor` (kandidat mentah OWA) | CQ-17 |
| P1 (CWA) | Pascapenalaran | Latihan tidak memiliki relasi `satisfiesEquipmentOf` terhadap ruang (`FILTER NOT EXISTS`); dilanjutkan propagasi substitusi kontekstual | `isSpatiallyIncompatibleWith`, `hasContextualSubstitute` | CQ-09, CQ-11 |
| P2 (CWA) | Pascapenalaran | Latihan merupakan `isCandidateExerciseFor` dan tidak berstatus `isContraindicatedForPractitioner` (`FILTER NOT EXISTS`) | `isRecommendedExerciseFor` / `hasRecommendedExercise` | CQ-07, CQ-17 |

Catatan keputusan kalibrasi jendela waktu adaptasi: rentang sisa waktu `1,5 < jam ≤ 3,0` menuju rehidrasi secara sengaja diperlakukan sebagai zona transisi yang hanya menerapkan tiga strategi dasar puasa kering (`R10a` sampai `R10c`) tanpa pembatasan khusus tengah hari (`R10d`) maupun kelonggaran pra-berbuka (`R10e`). Selain itu, jendela tengah hari dan menjelang berbuka sama-sama mempertahankan batas risiko dehidrasi konservatif (`maxAllowedHydrationRiskRank = 1`) karena abstinensi cairan total tetap berlaku hingga waktu berbuka; perbedaan keduanya tercermin pada batas RPE anjuran (`6,5` vs `7,0`) dan batas durasi sesi (`35` vs `40` menit). Peninjauan ulang kalibrasi numerik ini dicatat sebagai agenda validasi pakar pada bagian 3.3.3.

Tiga contoh bentuk lengkapnya, dalam sintaks yang dipakai pada `apply_rules.py`.

R1, perbandingan dua properti numerik:

```
StrengthExercise(?e), SpatialEnvironmentContext(?env),
requiredFloorAreaSqm(?e, ?reqArea), usableFloorAreaSqm(?env, ?availArea),
requiredCeilingClearanceM(?e, ?reqCeil), ceilingHeightM(?env, ?availCeil),
lessThanOrEqual(?reqArea, ?availArea), lessThanOrEqual(?reqCeil, ?availCeil)
-> satisfiesSpatialDimensionsOf(?e, ?env)
```

R10e, pemicu berbasis sisa waktu menuju rehidrasi:

```
TrainingContext(?ctx), hasPhysiologicalContext(?ctx, ?phys),
isFastingState(?phys, true), allowsFluidIntake(?phys, false),
hoursUntilRehydration(?phys, ?hrs), lessThanOrEqual(?hrs, 1.5)
-> recommendsAdaptation(?ctx, Adapt_PreIftarModerateWindow)
```

R11, pola gabungan untuk substitusi (variabel `?mp` dan `?m` dipakai di kedua latihan sehingga pola gerak dan otot primernya harus sama):

```
StrengthExercise(?e1), StrengthExercise(?e2),
TrainingContext(?ctx), hasSpatialContext(?ctx, ?env),
isSpatiallyIncompatibleWith(?e1, ?env), isSuitableForContext(?e2, ?ctx),
hasMovementPattern(?e1, ?mp), hasMovementPattern(?e2, ?mp),
targetsPrimaryMuscle(?e1, ?m), targetsPrimaryMuscle(?e2, ?m)
-> hasContextualSubstitute(?e1, ?e2)
```

#### 3.2.4 Ketergantungan Antaraturan

Pellet mengevaluasi aturan sampai tidak ada fakta baru yang muncul, sehingga urutan penulisan tidak memengaruhi hasil. Namun ada ketergantungan: konsekuen satu aturan menjadi anteseden aturan lain.

```mermaid
flowchart LR
    R1["R1<br/>Dimensi ruang terpenuhi"]
    R23["R2 atau R3<br/>Kebutuhan alat terpenuhi"]
    R4["R4<br/>Kebisingan dan benturan terpenuhi"]
    R5["R5<br/>Kompatibel secara spasial"]
    R7["R7<br/>Kompatibel secara fisiologis"]
    R6["R6a–R6d + P1 (CWA)<br/>Tidak kompatibel secara spasial"]
    R9["R9<br/>Layak untuk konteks"]
    R12["R12<br/>Sesuai tingkat kemahiran"]
    R11["R11 + P1b<br/>Substitusi kontekstual"]
    R14["R14<br/>Kandidat mentah (OWA)"]
    P2["P2 (CWA)<br/>Rekomendasi aman tersaring"]

    R1 --> R5
    R23 --> R5
    R4 --> R5
    R5 --> R9
    R7 --> R9
    R9 --> R11
    R6 --> R11
    R9 --> R14
    R12 --> R14
    R14 --> P2
```

Panah berarti hasil aturan di pangkal panah menjadi syarat bagi aturan di ujung panah. Rincian yang sama dalam bentuk tabel:

| Aturan | Bergantung pada | Catatan |
|---|---|---|
| R5 | R1, R2 atau R3, dan R4 | |
| R9 | R5 dan R7 | |
| R11 | R9 dan R6a–R6d (serta P1 CWA) | Aturan hilir substitusi |
| R14 | R9 dan R12 | Menurunkan kandidat mentah OWA |
| P2 (CWA) | R14 dan ketiadaan R13 | Menyaring kontraindikasi cedera menjadi `isRecommendedExerciseFor` |
| R8 | Tidak ada | Berdiri sendiri; penanda kontraindikasi fisiologis |
| R10a sampai R10f | Tidak ada | Berdiri sendiri; hanya memandang konteks |
| R13 | Tidak ada | Berdiri sendiri; sejajar dengan rantai properti 2 |

Dua hal perlu dicatat. Pertama, R11 dan R14 adalah aturan paling hilir sehingga akurasinya bergantung pada R1 sampai R9. Kedua, R13 dan rantai properti 2 (bagian 3.1.5) menurunkan kesimpulan yang sama dari arah berlawanan (`isContraindicatedForPractitioner` dan kebalikannya, `hasContraindicatedExercise`). Rantai properti berada pada tingkat aksioma OWL sehingga dapat diturunkan oleh HermiT tanpa SWRL, sedangkan R13 memberi hasil yang sama pada alur Pellet.

#### 3.2.5 Contoh Penelusuran Inferensi

Penelusuran berikut memakai tokoh Andi (`Practitioner_Andi_KosRamadanMidday`) pada `Ctx_BoardingRoom_RamadanMidday`. Ruangnya adalah `Env_BoardingRoom_Minimal` (2,5 m², plafon 2,5 m, batas kebisingan dan benturan 1) dengan kondisi `Phys_RamadanDaytime_Midday` (batas RPE 6,5, batas peringkat risiko dehidrasi 1, sisa 5,0 jam menuju berbuka).

| Langkah | Fakta atau aturan | Hasil |
|---|---|---|
| 1 | `Ex_BarbellBackSquat` membutuhkan 6,5 m², sedangkan ruang hanya 2,5 m² (R6a) | `isSpatiallyIncompatibleWith` terhadap ruang |
| 2 | Risiko dehidrasi *back squat* tinggi (peringkat 3) > batas 1 pada puasa kering (R8) | `isPhysiologicallyContraindicatedIn` terhadap kondisi tengah hari |
| 3 | `Ex_DumbbellGobletSquat`: 1,8 m² ≤ 2,5 dan plafon 2,1 ≤ 2,5 (R1); *dumbbell* tersedia (R3); kebisingan dan benturan rendah (R4); semuanya terpenuhi (R5) | `isSpatiallyCompatibleWith` terhadap ruang |
| 4 | *Goblet squat*: RPE 6,5 ≤ 6,5 dan risiko dehidrasi rendah (peringkat 1 ≤ 1) (R7) | `isPhysiologicallyCompatibleWith` terhadap kondisi |
| 5 | Langkah 3 dan 4 terpenuhi (R9) | `isSuitableForContext` terhadap konteks |
| 6 | *Back squat* tidak kompatibel (langkah 1), *goblet squat* layak (langkah 5), keduanya `Pattern_SquatKneeDominant` dengan `Muscle_Quadriceps` sebagai otot primer (R11) | `Ex_BarbellBackSquat` `hasContextualSubstitute` `Ex_DumbbellGobletSquat` |
| 7 | Andi pemula (peringkat 1) dan *goblet squat* berkesulitan pemula (R12); *goblet squat* mendukung `Goal_StrengthMaintenance` yang menjadi tujuan Andi (R14) | `isCandidateExerciseFor` untuk Andi |
| 8 | Andi memiliki `Injury_LowerBackLumbarStrain` yang memengaruhi `Joint_LumbarSpine`; *back squat* membebani sendi itu (R13 dan rantai properti 2) | *Back squat* dikontraindikasikan bagi Andi |
| 9 | Kondisi puasa kering dengan sisa 5,0 jam (> 3,0) dan ruang ≤ 6,0 m² (R10a sampai R10d, R10f) | Lima strategi adaptasi pada konteks |

Hasil langkah 1 sampai 9 sesuai dengan graf terinferensi: *back squat* memiliki tiga pengganti (*bodyweight squat*, *goblet squat*, dan *wall sit*), dan konteks tersebut menerima lima strategi adaptasi.

#### 3.2.6 Pembagian Kerja OWL, SWRL, SPARQL, dan SHACL

Tidak semua penalaran ditempatkan pada aturan. Masing-masing teknologi dipakai pada bagian yang paling sesuai.

| Teknologi | Asumsi dunia | Dipakai untuk |
|---|---|---|
| OWL 2 DL (aksioma) | Terbuka | Klasifikasi kelas terdefinisi, *inverse*, rantai properti, kelas dan properti saling lepas |
| SWRL (aturan) | Terbuka | Perbandingan numerik dan pola gabungan antarindividu (R1 sampai R14, 22 klausa) |
| SPARQL (`CONSTRUCT` & `SELECT`) | Tertutup pada negasi/penyaringan | Pascapenalaran `FILTER NOT EXISTS` untuk ketidaktersediaan alat (P1) dan penyaringan rekomendasi aman `isRecommendedExerciseFor` (P2), serta pengujian 17 CQ |
| SHACL (termasuk SHACL-SPARQL) | Tertutup | Memastikan atribut wajib terisi dan kepatuhan lintas entitas sesi/preskripsi terhadap batas konteks |

Alasan penyaringan kontraindikasi dan deteksi ketidaktersediaan alat tidak diletakkan pada SWRL: keduanya membutuhkan negasi sebagai kegagalan (*negation as failure*), yakni menyimpulkan suatu fakta karena fakta positif pasangannya tidak ada di graf (`NOT EXISTS`). SWRL mengikuti asumsi dunia terbuka (OWA) sehingga tidak mendukung negasi semacam ini. Oleh sebab itu, R14 tetap menurunkan kandidat mentah OWA (`isCandidateExerciseFor`), lalu tahap pascapenalaran SPARQL `CONSTRUCT` mematerialisasi relasi akhir bebas kontraindikasi (`isRecommendedExerciseFor` / `hasRecommendedExercise`) dan ketidakcocokan akibat alat tidak tersedia secara deterministik ke dalam `casto-inferred.{owl,ttl}`. Sistem rekomendasi Tahap 2 cukup mengueri `hasRecommendedExercise` secara langsung.

### 3.3 Evaluasi

#### 3.3.1 Bukti dan Implikasi Penerapan SoC terhadap Kemampuan Generalisasi Ontologi

#### 3.3.2 Verifikasi

#### 3.3.3 Validasi

