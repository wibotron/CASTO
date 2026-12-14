"""
CASTO — Konfigurasi Terpusat & Daftar Path Artefak Ontologi
==========================================================
Sumber kebenaran tunggal (*single source of truth*) untuk identitas ontologi,
IRI, prefix namespace, metadata, serta path berkas standar di seluruh skrip
Tahap 1 (pembangunan, penalaran, verifikasi, validasi, dan pelaporan).
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Identitas & Metadata Ontologi (Single Source of Truth — menyelesaikan T-12)
# ---------------------------------------------------------------------------
ONTOLOGY_ACRONYM = "CASTO"
ONTOLOGY_PREFIX = "casto"
ONTOLOGY_SLUG = "casto"

ONTOLOGY_TITLE_EN = "Context-Aware Strength Training Ontology (CASTO)"
ONTOLOGY_TITLE_ID = "Ontologi Latihan Kekuatan Peka Konteks (CASTO)"
ONTOLOGY_CREATOR = "Tim Pengembang Ontologi KRR — CASTO"
ONTOLOGY_LICENSE = "https://creativecommons.org/licenses/by/4.0/"
ONTOLOGY_CREATED = "2026-12-07"
ONTOLOGY_MODIFIED = "2026-12-14"
ONTOLOGY_VERSION = "1.0.0"

ONTO_IRI = f"https://purl.org/{ONTOLOGY_SLUG}/ontology"
BASE_IRI = f"{ONTO_IRI}#"
VERSION_IRI = f"{ONTO_IRI}/{ONTOLOGY_VERSION}"

# ---------------------------------------------------------------------------
# Path Kanonik Direktori & Berkas Artefak Pipeline
# ---------------------------------------------------------------------------
ONTOLOGY_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = ONTOLOGY_DIR.parent.parent

ARTIFACTS_DIR = ONTOLOGY_DIR / "artifacts"
RULES_DIR = ONTOLOGY_DIR / "rules"
EVAL_DIR = ONTOLOGY_DIR / "evaluation"
SPARQL_DIR = EVAL_DIR / "sparql"
SHAPES_DIR = EVAL_DIR / "shapes"

DOCS_DIR = PROJECT_ROOT / "docs"
REPORTS_DIR = DOCS_DIR / "03-reports"
REFERENCES_DIR = DOCS_DIR / "04-references"
ASSETS_DIR = PROJECT_ROOT / "assets"

# Artefak serialisasi ontologi (RDF/XML utama + pendamping Turtle)
CORE_OWL_PATH = ARTIFACTS_DIR / f"{ONTOLOGY_SLUG}.owl"
CORE_TTL_PATH = ARTIFACTS_DIR / f"{ONTOLOGY_SLUG}.ttl"
WITH_RULES_OWL_PATH = ARTIFACTS_DIR / f"{ONTOLOGY_SLUG}-with-rules.owl"
WITH_RULES_TTL_PATH = ARTIFACTS_DIR / f"{ONTOLOGY_SLUG}-with-rules.ttl"
INFERRED_OWL_PATH = ARTIFACTS_DIR / f"{ONTOLOGY_SLUG}-inferred.owl"
INFERRED_TTL_PATH = ARTIFACTS_DIR / f"{ONTOLOGY_SLUG}-inferred.ttl"

# Artefak aturan SWRL & kontrak validasi SHACL
SWRL_TEXT_PATH = RULES_DIR / f"{ONTOLOGY_SLUG}_rules.swrl"
SHACL_SHAPES_PATH = SHAPES_DIR / f"{ONTOLOGY_SLUG}_shapes.shacl.ttl"

# Artefak laporan verifikasi, validasi, dan dokumen resmi
VERIFICATION_JSON_PATH = REPORTS_DIR / "verification_results.json"
VERIFICATION_MD_PATH = REPORTS_DIR / "01-verification-report.md"
VALIDATION_JSON_PATH = REPORTS_DIR / "validation_results.json"
VALIDATION_MD_PATH = REPORTS_DIR / "02-validation-cq-report.md"
ORSD_TEX_PATH = REPORTS_DIR / f"ORSD-{ONTOLOGY_ACRONYM}.tex"
ORSD_PDF_PATH = REPORTS_DIR / f"ORSD-{ONTOLOGY_ACRONYM}.pdf"
MAIN_REPORT_PDF_PATH = REPORTS_DIR / f"Laporan-Utama-Tahap1-Ontologi-{ONTOLOGY_ACRONYM}.pdf"
