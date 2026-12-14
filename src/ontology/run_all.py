"""
CASTO — End-to-End Stage 1 Ontology Pipeline Runner
====================================================
Executes the full reproducible Stage 1 ontology engineering workflow:
1. Build core OWL 2 DL ontology        -> artifacts/casto.owl & casto.ttl
2. Export casto_rules.swrl, inject     -> artifacts/casto-with-rules.{owl,ttl}
     22 DL-Safe SWRL clauses, run Pellet    artifacts/casto-inferred.{owl,ttl}
     + 2 CWA SPARQL CONSTRUCT passes
3. Run Verification Suite              -> Round-trip, OWL 2 DL profile, HermiT,
                                            Pellet, 6 Negative Tests, KNF-01/07,
                                            OOPS! Pitfalls, Structural Metrics, FAIR
4. Run CQ, SHACL & Proxy Validation    -> 17 SPARQL CQs, Violation Queries,
                                            pySHACL (+2 Neg), Gold-Standard, Proxy

Usage:
  python src/ontology/run_all.py
"""

import subprocess
import sys
from pathlib import Path

ONTOLOGY_DIR = Path(__file__).resolve().parent
if str(ONTOLOGY_DIR) not in sys.path:
    sys.path.insert(0, str(ONTOLOGY_DIR))

from config import ONTOLOGY_ACRONYM


def run_step(title: str, script_path: Path) -> None:
    """Execute one pipeline stage as a subprocess and abort immediately on failure."""
    print("\n" + "=" * 76)
    print(f"STEP: {title}")
    print("=" * 76)
    res = subprocess.run([sys.executable, str(script_path)], check=False)
    if res.returncode != 0:
        print(f"[ERROR] Step failed with exit code {res.returncode}: {script_path}")
        sys.exit(res.returncode)


def main():
    run_step(
        f"1. Build Core {ONTOLOGY_ACRONYM} OWL 2 DL Ontology (RDF/XML & Turtle)",
        ONTOLOGY_DIR / "build_ontology.py",
    )
    run_step(
        "2. Export SWRL, Run Pellet (22 Clauses) & CWA Post-Reasoning Materialization",
        ONTOLOGY_DIR / "rules" / "apply_rules.py",
    )
    run_step(
        "3. Run Verification Suite (Round-Trip, Profile, HermiT, Pellet, 6 Neg Tests, KNF-01/07, OOPS!, FAIR)",
        ONTOLOGY_DIR / "evaluation" / "verify_ontology.py",
    )
    run_step(
        "4. Run CQ, SHACL & Empirical Validation Suite (17 CQs, SHACL+T-08, Gold-Standard, Task Proxy)",
        ONTOLOGY_DIR / "evaluation" / "validate_ontology.py",
    )

    print("\n" + "=" * 76)
    print(f"ALL {ONTOLOGY_ACRONYM} STAGE 1 PIPELINE STEPS COMPLETED SUCCESSFULLY!")
    print("=" * 76)


if __name__ == "__main__":
    main()