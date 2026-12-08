## Spesifikasi Tugas Besar

### 1. Garis Besar Tahapan
- Tahap 1: Mengembangkan ontologi latihan kekuatan.
- Tahap 2: Mengembangkan sistem rekomendasi berbasis ontologi yang sudah dibuat.
- Tahap 3: Mengembangkan aplikasi yang bernilai dengan memanfaatkan sistem rekomendasi tersebut.

### 2. Spesifikasi Ontologi
- Fokus: Ontolologi untuk latihan kekuatan.
- Tantangan:
  - Ontologi wajib dapat menangani jenis latihan di kamar kos yang terbatas baik secara alat maupun dimensi ruangan.
  - Ontologi wajib dapat menangani jenis latihan pada waktu siang di bulan Ramadan.
  - Pada tahapan pendefinisian sekumpulan pertanyaan kompetensi diwajibkan untuk mendefinisikan beberapa pertanyaan yang tidak atau belum mampu dijawab oleh keempat ontologi referensi.
- Eksistensi tantangan berimplikasi pada munculnya konteks, tetapi ontologi tetap wajib dikembangkan ke arah yang cenderung *general* tanpa terlalu terbiaskan oleh konteks—sehingga konteks tetap terakomodasi tanpa mengubah esensi latihan kekuatan secara umum.
- Ontologi-Ontologi sebagai Referensi:
  - Linked Fitness Training (LiFT): https://nkos.dublincore.org/2022NKOSworkshop/Coladangelo-Linked%20Fitness%20Training%20(LiFT)%20Ontology-PPT.pdf
  - Ontology of Physical Exercises (OPE): https://bioportal.bioontology.org/ontologies/OPE
  - Physical Activity Ontology (PACO): https://bioportal.bioontology.org/ontologies/PACO
  - Exercise Medicine Ontology (EXMO): https://bioportal.bioontology.org/ontologies/EXMO
- Metodologi Rekayasa Ontologi: Ontology Development 101 oleh Noy dan McGuinness (2001)—biasa disingkat sebagai OD101.
- Terdapat perumusan aturan untuk ontologi.
- Fokus untuk membangun ontologi-nya, bukan sistem rekomendasinya, dengan tetap memperhatikan keterpakaian/*consumability* ontologi di sistem rekomendasi nantinya.
- Pertanyaan kompetensi tetap ada yang harus mencakup kondisi normal bukan hanya dari *constraint*/tantangan/konteks saja.
- Tidak perlu memasukkan semua isi dari ontologi-ontologi referensi yang diperintahkan—Wajib tetap memasukkan yang relevan (atau setidaknya inspired) sedemikian sehingga ontologi secara clarity berdiri dengan sempurna dan sesuai cakupan.

### 3. Keluaran pada Tahapan Pengembangan Ontologi—Artefak Tahap 1:
- Laporan utama terstruktur yang berekstensi `.pdf`.
- *Ontology Requirements Specification Document* (ORSD)—dengan templat acuan resmi: https://github.com/oeg-upm/LOT-resources/tree/master/templates%20for%20ORSD
- Berkas ontologi dalam format serialisasi `RDF/XML` dan `turtle`.
- Bukti Evaluasi Ontologi
  - Verifikasi: Pengujian konsistensi logis dan inferensi aturan menggunakan *reasoner*. Mungkin hermit+ dan/atau protege?
  - Validasi: Pengujian pemenuhan pertanyaan-pertanyaan kompetensi atau *Competency Questions* (CQs).
  - dan lain-lainnya (jika memang ada).