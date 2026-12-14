"""
CASTO — Orkestrator Pipeline (End-to-End Ontology Engineering Runner)
==========================================================================
Menjalankan seluruh alur kerja rekayasa ontologi Tahap 1 secara berurutan dan
reproducible dari satu titik masuk:
1. Pembangunan ontologi inti OWL 2 DL   -> artifacts/casto.owl & casto.ttl
2. Ekspor spesifikasi aturan SWRL      -> rules/casto_rules.swrl,
   injeksi 22 klausa DL-Safe SWRL        -> artifacts/casto-with-rules.{owl,ttl},
   serta penalaran Pellet (OWA) +
   2 pass pascapenalaran CWA (SPARQL)    -> artifacts/casto-inferred.{owl,ttl}
3. Rangkaian Verifikasi (*Verification*) -> Round-trip RDF/XML-Turtle, profil
                                            OWL 2 DL, HermiT, Pellet, 6 uji
                                            kontradiksi negatif, KNF-01/07,
                                            audit pitfall OOPS!, metrik, & FAIR
4. Rangkaian Validasi (*Validation*)     -> 17 kueri CQ SPARQL, kueri anomali,
                                            pySHACL (+2 uji negatif), cakupan
                                            Gold-Standard, & evaluasi proksi

Keterkaitan Pipeline:
  Setiap tahap dijalankan pada proses Python terpisah (subprocess) agar memori
  JVM reasoner (HermiT/Pellet) maupun World Owlready2 selalu bersih antar-tahap
  dan setiap skrip dapat pula dieksekusi secara mandiri.

Cara Pakai:
  python src/ontology/run_all.py
"""

import subprocess
import sys
from pathlib import Path

# Pastikan direktori induk src/ontology berada di sys.path agar modul config terbaca
# baik saat skrip dipanggil dari root proyek maupun langsung dari subfolder.
ONTOLOGY_DIR = Path(__file__).resolve().parent
if str(ONTOLOGY_DIR) not in sys.path:
    sys.path.insert(0, str(ONTOLOGY_DIR))

from config import ONTOLOGY_ACRONYM


def run_step(title: str, script_path: Path) -> None:
    """
    Menjalankan satu tahap pipeline sebagai subprocess terpisah.

    Input:
      - title: Judul tahap yang ditampilkan di log konsol.
      - script_path: Path absolut ke skrip Python tahap terkait.

    Proses & Efek Samping:
      Menjalankan skrip melalui interpreter Python aktif (`sys.executable`).
      Menggunakan subprocess terpisah agar state Owlready2 dan JVM reasoner
      terisolasi bersih, serta langsung menghentikan pipeline (`sys.exit`)
      apabila tahap menghasilkan returncode != 0 agar artefak hilir tidak
      diproses di atas keluaran yang gagal.
    """
    print("\n" + "=" * 76)
    print(f"STEP: {title}")
    print("=" * 76)
    res = subprocess.run([sys.executable, str(script_path)], check=False)
    if res.returncode != 0:
        print(f"[ERROR] Step failed with exit code {res.returncode}: {script_path}")
        sys.exit(res.returncode)


def main():
    """Titik masuk utama yang mengoordinasikan 4 tahap berurutan pipeline CASTO Tahap 1."""
    # Tahap 1: Membangun TBox, RBox, ABox, dan Defined Classes inti (bebas SWRL)
    run_step(
        f"1. Build Core {ONTOLOGY_ACRONYM} OWL 2 DL Ontology (RDF/XML & Turtle)",
        ONTOLOGY_DIR / "build_ontology.py",
    )
    # Tahap 2: Menurunkan fakta implisit lewat Pellet (OWA) dan SPARQL CONSTRUCT (CWA)
    run_step(
        "2. Export SWRL, Run Pellet (22 Clauses) & CWA Post-Reasoning Materialization",
        ONTOLOGY_DIR / "rules" / "apply_rules.py",
    )
    # Tahap 3: Verifikasi teknis ("building the ontology right")
    run_step(
        "3. Run Verification Suite (Round-Trip, Profile, HermiT, Pellet, 6 Neg Tests, KNF-01/07, OOPS!, FAIR)",
        ONTOLOGY_DIR / "evaluation" / "verify_ontology.py",
    )
    # Tahap 4: Validasi kebutuhan domain & kontrak data ("building the right ontology")
    run_step(
        "4. Run CQ, SHACL & Empirical Validation Suite (17 CQs, SHACL+T-08, Gold-Standard, Task Proxy)",
        ONTOLOGY_DIR / "evaluation" / "validate_ontology.py",
    )

    print("\n" + "=" * 76)
    print(f"ALL {ONTOLOGY_ACRONYM} STAGE 1 PIPELINE STEPS COMPLETED SUCCESSFULLY!")
    print("=" * 76)


if __name__ == "__main__":
    main()