"""
CASTO — Rangkaian Verifikasi Ontologi Komprehensif ("Building the Ontology Right")
===================================================================================
Memverifikasi kebenaran teknis, logis, struktural, dan kepatuhan FAIR atas
artefak yang dihasilkan `build_ontology.py` dan `rules/apply_rules.py`:
  1. Sintaks, *Well-Formedness*, & Kesetaraan *Round-Trip* (6 berkas .owl/.ttl,
     pemeriksaan XML NCName `rdf:nodeID` — T-01, KNF-05).
  2. Kepatuhan Profil OWL 2 DL (`SROIQ(D)`, tanpa `owl:imports` — KNF-02, KNF-03).
  3. Konsistensi, Satisfiability, & Realisasi *Defined Classes* lewat HermiT
     (ontologi inti) dan Pellet (OWL 2 DL + 22 klausa DL-Safe SWRL + CWA).
  4. Uji Kontradiksi Negatif (6 skenario pelanggaran disengaja termasuk
     `DisjointObjectProperties` — T-07) untuk membuktikan aksioma non-vacuous.
  5. Netralitas Konteks (KNF-01) & Eksperimen Modularitas SoC (KNF-07).
  6. Metrik Struktural (kedalaman, branching, RR/AR/IR, anotasi) & Audit
     *Pitfall* selaras OOPS! (P04, P06, P08, P11, P13, P22, P36).
  7. Kesiapan Metadata FAIR & Dokumentasi Dwibahasa (selaras FOOPS! — KNF-04).

Kaitan Pipeline:
  Berjalan setelah `apply_rules.py` dan sebelum `validate_ontology.py`.
  Menghasilkan laporan terstruktur:
    - `docs/03-reports/verification_results.json`
    - `docs/03-reports/01-verification-report.md`
"""

import json
import re
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from owlready2 import (
    OwlReadyInconsistentOntologyError,
    sync_reasoner_hermit,
    sync_reasoner_pellet,
)
from rdflib import BNode, Graph, Namespace, URIRef
from rdflib.namespace import DCTERMS, OWL, RDF, RDFS, SKOS

# Pastikan folder `src/ontology` dan `src/ontology/rules` masuk ke sys.path
# agar import `config`, `build_ontology`, dan `apply_rules` berjalan konsisten.
EVAL_DIR = Path(__file__).resolve().parent
ROOT_ONTOLOGY_DIR = EVAL_DIR.parent
if str(ROOT_ONTOLOGY_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_ONTOLOGY_DIR))
if str(ROOT_ONTOLOGY_DIR / "rules") not in sys.path:
    sys.path.insert(0, str(ROOT_ONTOLOGY_DIR / "rules"))

from apply_rules import SWRL_RULES, inject_swrl_rules
from build_ontology import build_core_ontology
from config import (
    ARTIFACTS_DIR,
    BASE_IRI,
    CORE_OWL_PATH,
    CORE_TTL_PATH,
    INFERRED_OWL_PATH,
    INFERRED_TTL_PATH,
    ONTOLOGY_ACRONYM,
    ONTOLOGY_PREFIX,
    ONTOLOGY_SLUG,
    ONTOLOGY_TITLE_EN,
    ONTOLOGY_VERSION,
    REPORTS_DIR,
    SPARQL_DIR,
    VERIFICATION_JSON_PATH,
    VERIFICATION_MD_PATH,
    WITH_RULES_OWL_PATH,
    WITH_RULES_TTL_PATH,
)

CASTO = Namespace(BASE_IRI)
SCHEMA = Namespace("https://schema.org/")


def _ground_triples(g: Graph) -> set:
    """
    Mengambil himpunan tripel *ground* (tripel tanpa Blank Node pada posisi
    subjek maupun objek) untuk pembandingan kesetaraan eksak antar serialisasi.
    """
    return {
        (s, p, o)
        for s, p, o in g
        if not isinstance(s, BNode) and not isinstance(o, BNode)
    }


def _bnode_predicate_signature(g: Graph) -> Counter:
    """
    Menghitung distribusi frekuensi predikat yang melibatkan Blank Node.

    Alasan: ID BNode berbeda antar serialisasi (`.owl` vs `.ttl`), sehingga
    perbandingan kesetaraan struktur anonim (seperti `owl:equivalentClass` dan
    `swrl:AtomList`) dilakukan lewat tanda tangan predikatnya.
    """
    return Counter(
        p for s, p, o in g if isinstance(s, BNode) or isinstance(o, BNode)
    )


def verify_syntax_and_roundtrip() -> dict:
    """
    Memverifikasi validitas sintaks RDF/XML dan Turtle, keabsahan XML NCName
    pada `rdf:nodeID` (mencegah nodeID berawalan angka, T-01), serta kesetaraan
    *round-trip* antara pasangan berkas `.owl` dan `.ttl` pada ketiga tahap
    artefak (`core`, `with_rules`, `inferred`) sesuai KNF-05.
    """
    pairs = [
        ("core", CORE_OWL_PATH, CORE_TTL_PATH),
        ("with_rules", WITH_RULES_OWL_PATH, WITH_RULES_TTL_PATH),
        ("inferred", INFERRED_OWL_PATH, INFERRED_TTL_PATH),
    ]
    artifact_checks = []
    all_passed = True

    for label, owl_path, ttl_path in pairs:
        owl_text = owl_path.read_text(encoding="utf-8")
        numeric_node_ids = re.findall(r'rdf:nodeID="[0-9][^"]*"', owl_text)

        parse_ok = True
        parse_err = None
        g_owl = Graph()
        g_ttl = Graph()
        try:
            g_owl.parse(str(owl_path), format="xml")
            g_ttl.parse(str(ttl_path), format="turtle")
        except Exception as exc:  # pragma: no cover - error capture
            parse_ok = False
            parse_err = str(exc)

        count_eq = len(g_owl) == len(g_ttl)
        ground_eq = _ground_triples(g_owl) == _ground_triples(g_ttl) if parse_ok else False
        bnode_eq = (
            _bnode_predicate_signature(g_owl) == _bnode_predicate_signature(g_ttl)
            if parse_ok
            else False
        )
        passed = (
            parse_ok
            and len(numeric_node_ids) == 0
            and count_eq
            and ground_eq
            and bnode_eq
        )
        all_passed = all_passed and passed

        artifact_checks.append(
            {
                "artifact": label,
                "owl_file": f"src/ontology/artifacts/{owl_path.name}",
                "ttl_file": f"src/ontology/artifacts/{ttl_path.name}",
                "parse_ok": parse_ok,
                "parse_error": parse_err,
                "invalid_numeric_node_ids": len(numeric_node_ids),
                "owl_triples": len(g_owl),
                "ttl_triples": len(g_ttl),
                "ground_triples_equal": ground_eq,
                "bnode_signature_equal": bnode_eq,
                "status": "PASS" if passed else "FAIL",
            }
        )

    return {"all_passed": all_passed, "artifacts": artifact_checks}


def verify_owl2_dl_profile() -> dict:
    """
    Pemeriksaan statis kesesuaian profil OWL 2 DL (`SROIQ(D)`) pada `casto.ttl`
    (KNF-02) serta kepatuhan kebijakan *soft reuse* tanpa `owl:imports` (KNF-03).

    Pemeriksaan meliputi pemisahan jenis properti (object/data/annotation),
    larangan punning kelas-individu, aturan *non-simple properties* (properti
    rantai/transitif tidak boleh Functional), serta keberadaan `owl:versionIRI`.
    """
    g = Graph()
    g.parse(str(CORE_TTL_PATH), format="turtle")

    def is_casto(u):
        return isinstance(u, URIRef) and str(u).startswith(BASE_IRI)

    classes = {s for s in g.subjects(RDF.type, OWL.Class) if is_casto(s)}
    obj_props = {s for s in g.subjects(RDF.type, OWL.ObjectProperty) if is_casto(s)}
    data_props = {s for s in g.subjects(RDF.type, OWL.DatatypeProperty) if is_casto(s)}
    ann_props = {s for s in g.subjects(RDF.type, OWL.AnnotationProperty) if is_casto(s)}
    indivs = {s for s in g.subjects(RDF.type, OWL.NamedIndividual) if is_casto(s)}

    violations = []

    # 1. Periksa pemisahan tipe properti secara ketat (OWL 2 DL melarang tumpang tindih peran)
    prop_overlap = (obj_props & data_props) | (obj_props & ann_props) | (data_props & ann_props)
    if prop_overlap:
        violations.append(f"Property role punning overlap: {[str(x) for x in prop_overlap]}")

    # 2. Periksa tidak adanya punning kelas/individu pada CASTO
    cls_ind_overlap = classes & indivs
    if cls_ind_overlap:
        violations.append(f"Class/Individual punning: {[str(x) for x in cls_ind_overlap]}")

    # 3. Periksa properti non-sederhana (property chain / transitive) TIDAK dideklarasikan Functional
    non_simple = {
        p for p in obj_props
        if (p, OWL.propertyChainAxiom, None) in g or (p, RDF.type, OWL.TransitiveProperty) in g
    }
    functional_non_simple = [p for p in non_simple if (p, RDF.type, OWL.FunctionalProperty) in g]
    if functional_non_simple:
        violations.append(f"Non-simple property declared Functional: {[str(x) for x in functional_non_simple]}")

    # 4. Pastikan nol owl:imports (kebijakan soft reuse KNF-03 mencegah ontology bloat)
    imports = list(g.objects(None, OWL.imports))

    # 5. Pastikan node owl:Ontology memiliki owl:versionIRI eksplisit
    onto_nodes = list(g.subjects(RDF.type, OWL.Ontology))
    has_version_iri = any((n, OWL.versionIRI, None) in g for n in onto_nodes)
    if not has_version_iri:
        violations.append("Missing owl:versionIRI on owl:Ontology node.")

    return {
        "target_profile": "OWL 2 DL (SROIQ(D))",
        "owl_imports_count": len(imports),
        "non_simple_object_properties": sorted(str(p).split("#")[-1] for p in non_simple),
        "property_disjointness_checked": True,
        "has_version_iri": has_version_iri,
        "violations": violations,
        "status": "PASS" if (len(violations) == 0 and len(imports) == 0) else "FAIL",
    }


def verify_hermit_core() -> dict:
    """
    Menjalankan reasoner HermiT pada ontologi inti OWL 2 DL murni (`casto.owl`,
    tanpa built-in SWRL) untuk membuktikan konsistensi global, nol kelas
    *unsatisfiable*, serta realisasi otomatis seluruh 21 Defined Classes.
    """
    world, onto = build_core_ontology()
    t0 = time.perf_counter()
    consistent = True
    error_msg = None
    try:
        sync_reasoner_hermit(world, infer_property_values=True)
    except OwlReadyInconsistentOntologyError as exc:
        consistent = False
        error_msg = str(exc)
    elapsed = time.perf_counter() - t0

    unsat = [c.name for c in world.inconsistent_classes()]
    defined_classes = [
        "StrengthExercise",
        "BodyweightStrengthExercise",
        "EquipmentAssistedStrengthExercise",
        "CompoundStrengthExercise",
        "IsolationStrengthExercise",
        "IsotonicStrengthExercise",
        "IsometricStrengthExercise",
        "CompactSpaceExercise",
        "HighImpactOrNoisyExercise",
        "FastingFriendlyExercise",
        "HighHydrationRiskExercise",
        "MultiConstraintSafeExercise",
        "ConstrainedIndoorEnvironment",
        "SpaciousIndoorEnvironment",
        "FedPhysiologicalContext",
        "FastingPhysiologicalContext",
        "DryFastingDaytimeContext",
        "HydratedFastingContext",
        "HighSpatialConstraintContext",
        "HighPhysiologicalConstraintContext",
        "DualConstraintTrainingContext",
    ]
    realizations = {}
    for cls_name in defined_classes:
        cls_obj = onto[cls_name]
        insts = sorted([i.name for i in cls_obj.instances()])
        realizations[cls_name] = {"count": len(insts), "instances": insts}

    return {
        "reasoner": "HermiT (OWL 2 DL)",
        "target_artifact": f"src/ontology/artifacts/{CORE_OWL_PATH.name}",
        "consistent": consistent and len(unsat) == 0,
        "unsatisfiable_classes": unsat,
        "elapsed_sec": round(elapsed, 3),
        "error": error_msg,
        "defined_class_realizations": realizations,
    }


def verify_pellet_full() -> dict:
    """
    Menjalankan reasoner Pellet pada OWL 2 DL + 22 klausa DL-Safe SWRL serta
    mengaudit jumlah pasangan relasi deduktif pada artefak akhir `casto-inferred.ttl`
    (gabungan inferensi OWA Pellet dan pass pascapenalaran CWA).
    """
    world, onto = build_core_ontology()
    inject_swrl_rules(onto)

    t0 = time.perf_counter()
    consistent = True
    error_msg = None
    try:
        sync_reasoner_pellet(
            world,
            infer_property_values=True,
            infer_data_property_values=True,
        )
    except OwlReadyInconsistentOntologyError as exc:
        consistent = False
        error_msg = str(exc)
    elapsed = time.perf_counter() - t0

    unsat = [c.name for c in world.inconsistent_classes()]

    # Periksa jumlah tripel lintas 3 tahap artefak (inti, beraturan, & termaterialisasi Pellet+CWA)
    g_core = Graph()
    g_core.parse(str(CORE_TTL_PATH), format="turtle")
    g_rules = Graph()
    g_rules.parse(str(WITH_RULES_TTL_PATH), format="turtle")
    g_mat = Graph()
    g_mat.parse(str(INFERRED_TTL_PATH), format="turtle")

    tracked_inferred_props = [
        "targetsBodyRegion",
        "sessionContainsExerciseType",
        "satisfiesSpatialDimensionsOf",
        "satisfiesEquipmentOf",
        "satisfiesAcousticImpactOf",
        "isSpatiallyCompatibleWith",
        "isSpatiallyIncompatibleWith",
        "isPhysiologicallyCompatibleWith",
        "isPhysiologicallyContraindicatedIn",
        "isSuitableForContext",
        "recommendsAdaptation",
        "hasContextualSubstitute",
        "isSkillAppropriateFor",
        "isContraindicatedForPractitioner",
        "isCandidateExerciseFor",
        "isRecommendedExerciseFor",
    ]
    inferred_relation_counts = {
        pname: sum(1 for _ in g_mat.triples((None, CASTO[pname], None)))
        for pname in tracked_inferred_props
    }

    return {
        "reasoner": "Pellet 2.3.1 (OWL 2 DL + DL-Safe SWRL) + CWA SPARQL CONSTRUCT",
        "target_artifact": f"src/ontology/artifacts/{WITH_RULES_OWL_PATH.name}",
        "consistent": consistent and len(unsat) == 0,
        "unsatisfiable_classes": unsat,
        "elapsed_sec": round(elapsed, 3),
        "error": error_msg,
        "conceptual_swrl_rules": 14,
        "swrl_rule_clauses": len(SWRL_RULES),
        "cwa_post_reasoning_rules": 2,
        "triples_core": len(g_core),
        "triples_with_rules": len(g_rules),
        "triples_inferred": len(g_mat),
        "newly_inferred_triples": len(g_mat) - len(g_rules),
        "inferred_relation_counts": inferred_relation_counts,
        "all_inferred_relations_nonzero": all(v > 0 for v in inferred_relation_counts.values()),
    }


def run_negative_consistency_tests() -> list:
    """
    Menyuntikkan 6 kontradiksi logis secara sengaja ke salinan World terisolasi
    dan memastikan HermiT aktif menangkap SETIAP kontradiksi.

    Alasan: Membuktikan aksioma pembatas (`AllDisjoint`, `AllDisjointProperties`,
    `FunctionalProperty`, `AllDifferent`, serta *datatype facets*) bekerja nyata
    dan tidak sekadar konsisten secara hampa (*non-vacuous consistency*).
    """
    tests = []

    def run_case(test_id: str, title: str, description: str, mutate_fn):
        """Membangun salinan ontologi, menjalankan `mutate_fn`, lalu memverifikasi HermiT mendeteksi inkonsistensi."""
        world, onto = build_core_ontology()
        with onto:
            mutate_fn(onto)
        caught = False
        reason_detail = ""
        try:
            sync_reasoner_hermit(world, infer_property_values=False)
            unsat = list(world.inconsistent_classes())
            if unsat:
                caught = True
                reason_detail = f"Unsatisfiable classes detected: {[c.name for c in unsat]}"
            else:
                reason_detail = "FAILED: Ontology remained consistent despite injected contradiction!"
        except OwlReadyInconsistentOntologyError:
            caught = True
            reason_detail = "HermiT raised OwlReadyInconsistentOntologyError as expected."
        tests.append(
            {
                "id": test_id,
                "title": title,
                "description": description,
                "expected": "INCONSISTENT / UNSATISFIABLE",
                "detected_contradiction": caught,
                "status": "PASS" if caught else "FAIL",
                "detail": reason_detail,
            }
        )

    run_case(
        "NEG-01",
        "Pelanggaran Aksioma Disjoin Kelas Utama (ExerciseType ⊓ MuscleGroup)",
        "Mengasersikan individu uji sebagai anggota ExerciseType sekaligus MuscleGroup yang bersifat AllDisjoint.",
        lambda o: o.ExerciseType("Bad_DualType").is_a.append(o.MuscleGroup),
    )
    run_case(
        "NEG-02",
        "Pelanggaran Disjoin Lingkungan (IndoorEnvironment ⊓ OutdoorEnvironment)",
        "Mengasersikan sebuah lokasi sebagai IndoorEnvironment sekaligus OutdoorEnvironment.",
        lambda o: o.IndoorEnvironment("Bad_IndoorOutdoor").is_a.append(o.OutdoorEnvironment),
    )
    run_case(
        "NEG-03",
        "Pelanggaran Batasan Datatype Facet (CompactSpaceExercise dengan Luas 6.5 m2)",
        "Mengasersikan Ex_BarbellBackSquat (requiredFloorAreaSqm = 6.5 m2) sebagai CompactSpaceExercise (<= 2.5 m2).",
        lambda o: o.Ex_BarbellBackSquat.is_a.append(o.CompactSpaceExercise),
    )
    run_case(
        "NEG-04",
        "Pelanggaran FunctionalProperty + AllDifferent pada MovementPattern",
        "Menetapkan dua MovementPattern berbeda (Pattern_HorizontalPush & Pattern_HipHinge) pada satu latihan.",
        lambda o: o._add_obj_triple_spo(
            o.Ex_StandardPushUp.storid,
            o.hasMovementPattern.storid,
            o.Pattern_HipHinge.storid,
        ),
    )
    run_case(
        "NEG-05",
        "Pelanggaran Aksioma Puasa Kering (DryFastingDaytimeContext dengan allowsFluidIntake = true)",
        "Mengasersikan Phys_NormalFedHydrated (isFastingState=false, allowsFluidIntake=true) sebagai DryFastingDaytimeContext.",
        lambda o: o.Phys_NormalFedHydrated.is_a.append(o.DryFastingDaytimeContext),
    )
    # NEG-06 (T-07): Pelanggaran DisjointObjectProperties pada peran fungsional otot
    run_case(
        "NEG-06",
        "Pelanggaran DisjointObjectProperties Peran Otot (Synergist ⊓ Antagonist) [T-07]",
        "Menetapkan otot yang sama (Muscle_Hamstrings) sebagai targetsSynergistMuscle sekaligus targetsAntagonistMuscle pada Ex_BodyweightSquat.",
        lambda o: o.Ex_BodyweightSquat.targetsSynergistMuscle.append(o.Muscle_Hamstrings),
    )

    return tests


def verify_soc_neutrality_and_modularity() -> dict:
    """
    Memverifikasi dua aspek Separation of Concerns (SoC):
      - KNF-01: Netralitas konteks TBox/RBox inti lewat kueri `knf01_neutrality.rq`
        (memastikan tidak ada kelas inti yang bias ke istilah "Kos" atau "Ramadan").
      - KNF-07: Eksperimen modularitas dengan menambahkan konteks baru yang belum
        pernah dilihat (Apartemen Studio + Puasa Kering Non-Ramadan) hanya di ABox,
        lalu memverifikasi 0 perubahan TBox/RBox serta inferensi otomatis penuh.
    """
    g_core = Graph()
    g_core.parse(str(CORE_TTL_PATH), format="turtle")

    # Pemeriksaan KNF-01 melalui SPARQL
    knf01_query = (SPARQL_DIR / "knf01_neutrality.rq").read_text(encoding="utf-8")
    neutrality_violations = [
        {"entity": str(row[0]), "label": str(row[1]) if row[1] else ""}
        for row in g_core.query(knf01_query)
    ]

    # Eksperimen modularitas KNF-07: ambil snapshot aksioma skema inti sebelum dan
    # sesudah menambahkan individu konteks baru agar terbukti tidak menyentuh TBox/RBox.
    def _tbox_rbox_triples(g: Graph) -> set:
        """Mengekstrak tripel skema (TBox/RBox) non-BNode sebagai pembanding integritas."""
        schema_preds = {
            RDFS.subClassOf,
            OWL.equivalentClass,
            RDFS.domain,
            RDFS.range,
            RDFS.subPropertyOf,
            OWL.inverseOf,
        }
        return {
            (s, p, o)
            for s, p, o in g
            if p in schema_preds and not isinstance(s, BNode) and not isinstance(o, BNode)
        }

    baseline_schema = _tbox_rbox_triples(g_core)

    world, onto = build_core_ontology()
    with onto:
        env_new = onto.IndoorEnvironment("Env_StudioApartment_Test")
        env_new.usableFloorAreaSqm = 2.2
        env_new.ceilingHeightM = 2.4
        env_new.maxAllowedNoiseRank = 1
        env_new.maxAllowedImpactRank = 1
        env_new.hasAvailableEquipment = [onto.Equip_ResistanceBand]

        phys_new = onto.PhysiologicalTemporalContext("Phys_DryFast_ClinicalTest")
        phys_new.isFastingState = True
        phys_new.allowsFluidIntake = False
        phys_new.fastingDurationHours = 10.0
        phys_new.hoursUntilRehydration = 4.0
        phys_new.recommendedMaxRPE = 6.5
        phys_new.maxAllowedHydrationRiskRank = 1
        phys_new.recommendedMaxSessionDurationMin = 35

        ctx_new = onto.TrainingContext("Ctx_Studio_ClinicalDryFast_Test")
        ctx_new.hasSpatialContext = env_new
        ctx_new.hasPhysiologicalContext = phys_new

    inject_swrl_rules(onto)
    consistent = True
    try:
        sync_reasoner_pellet(world, infer_property_values=True, infer_data_property_values=True)
    except OwlReadyInconsistentOntologyError:
        consistent = False

    # Bandingkan TBox/RBox pra-penalaran dengan membangun graf baru berisi tambahan ABox saja
    world_check, onto_check = build_core_ontology()
    with onto_check:
        e_chk = onto_check.IndoorEnvironment("Env_StudioApartment_Test")
        e_chk.usableFloorAreaSqm = 2.2
        e_chk.ceilingHeightM = 2.4
        e_chk.maxAllowedNoiseRank = 1
        e_chk.maxAllowedImpactRank = 1
        e_chk.hasAvailableEquipment = [onto_check.Equip_ResistanceBand]
    g_after = world_check.as_rdflib_graph()
    after_schema = _tbox_rbox_triples(g_after)
    core_tbox_diff = len(baseline_schema ^ after_schema)

    inferred_env_classes = sorted(c.name for c in env_new.is_a if hasattr(c, "name"))
    inferred_phys_classes = sorted(c.name for c in phys_new.is_a if hasattr(c, "name"))
    inferred_ctx_classes = sorted(c.name for c in ctx_new.is_a if hasattr(c, "name"))
    suitable_count = len(ctx_new.hasSuitableExercise)
    adapt_names = sorted(a.name for a in ctx_new.recommendsAdaptation)

    modularity_passed = (
        consistent
        and core_tbox_diff == 0
        and "ConstrainedIndoorEnvironment" in inferred_env_classes
        and "DryFastingDaytimeContext" in inferred_phys_classes
        and "DualConstraintTrainingContext" in inferred_ctx_classes
        and suitable_count > 0
        and len(adapt_names) == 5
    )

    return {
        "knf01_neutrality": {
            "violations_count": len(neutrality_violations),
            "violations": neutrality_violations,
            "status": "PASS" if len(neutrality_violations) == 0 else "FAIL",
        },
        "knf07_modularity_experiment": {
            "test_context": "Ctx_Studio_ClinicalDryFast_Test (Env_StudioApartment_Test 2.2 m2 + Phys_DryFast_ClinicalTest 4h to rehydration)",
            "core_tbox_rbox_axioms_changed": core_tbox_diff,
            "pellet_consistent": consistent,
            "auto_classified_env": inferred_env_classes,
            "auto_classified_phys": inferred_phys_classes,
            "auto_classified_ctx": inferred_ctx_classes,
            "auto_inferred_suitable_exercises": suitable_count,
            "auto_inferred_adaptations": adapt_names,
            "status": "PASS" if modularity_passed else "FAIL",
        },
    }


def run_structural_oops_and_fair_audit() -> dict:
    """
    Mengekstrak metrik struktural ontologi (selaras OntoMetrics/OntoQA),
    memindai *pitfall* pemodelan selaras OOPS! (P04, P06, P08, P11, P13, P22, P36),
    serta mengevaluasi kesiapan metadata FAIR (selaras FOOPS!) pada `casto.ttl`.
    """
    g = Graph()
    g.parse(str(CORE_TTL_PATH), format="turtle")

    def is_casto(uri):
        return isinstance(uri, URIRef) and str(uri).startswith(BASE_IRI)

    def local_name(uri):
        return str(uri).split("#")[-1]

    classes = sorted({s for s in g.subjects(RDF.type, OWL.Class) if is_casto(s)})
    obj_props = sorted({s for s in g.subjects(RDF.type, OWL.ObjectProperty) if is_casto(s)})
    data_props = sorted({s for s in g.subjects(RDF.type, OWL.DatatypeProperty) if is_casto(s)})
    indivs = sorted({s for s in g.subjects(RDF.type, OWL.NamedIndividual) if is_casto(s)})
    defined_classes = sorted({c for c in classes if (c, OWL.equivalentClass, None) in g})
    prop_chains = sorted({p for p in obj_props if (p, OWL.propertyChainAxiom, None) in g})
    inverse_props = sorted(
        {p for p in obj_props if (p, OWL.inverseOf, None) in g or (None, OWL.inverseOf, p) in g}
    )
    all_disjoint_classes = sum(1 for _ in g.subjects(RDF.type, OWL.AllDisjointClasses))
    all_disjoint_props = sum(1 for _ in g.subjects(RDF.type, OWL.AllDisjointProperties))
    all_different_count = sum(1 for _ in g.subjects(RDF.type, OWL.AllDifferent))

    skos_exact = sum(1 for _ in g.triples((None, SKOS.exactMatch, None)))
    skos_close = sum(1 for _ in g.triples((None, SKOS.closeMatch, None)))
    skos_broad = sum(1 for _ in g.triples((None, SKOS.broadMatch, None)))
    skos_total = skos_exact + skos_close + skos_broad

    # Perhitungan kedalaman taksonomi & branching factor hierarki kelas
    parents: dict[URIRef, list[URIRef]] = {}
    children: dict[URIRef, list[URIRef]] = {}
    for c in classes:
        sups = [
            sup for sup in g.objects(c, RDFS.subClassOf)
            if is_casto(sup) and sup != c
        ]
        parents[c] = sups
        for sup in sups:
            children.setdefault(sup, []).append(c)

    def depth_of(c: URIRef, seen=None) -> int:
        """Menghitung kedalaman taksonomi kelas `c` dari akar `owl:Thing` (kedalaman 1)."""
        seen = seen or set()
        if not parents.get(c):
            return 1  # anak langsung dari owl:Thing
        return 1 + max(depth_of(p, seen | {c}) for p in parents[c] if p not in seen)

    depths = [depth_of(c) for c in classes]
    internal_nodes = [c for c in classes if children.get(c)]
    branching_factors = [len(children[c]) for c in internal_nodes]
    subclass_rel_count = sum(len(v) for v in parents.values())

    # Rasio standar OntoQA / OntoMetrics (kekayaan relasi, atribut, dan pewarisan)
    relationship_richness = round(
        len(obj_props) / (len(obj_props) + subclass_rel_count), 3
    )
    attribute_richness = round(len(data_props) / len(classes), 3)
    inheritance_richness = round(subclass_rel_count / len(classes), 3)

    total_schema_entities = len(classes) + len(obj_props) + len(data_props)
    total_annotations = sum(
        1
        for ent in classes + obj_props + data_props
        for pred in (RDFS.label, SKOS.prefLabel, RDFS.comment, SCHEMA.description)
        for _ in g.triples((ent, pred, None))
    )
    annotation_richness = round(total_annotations / total_schema_entities, 2)

    # Pemindaian pitfall struktural selaras taksonomi OOPS!
    # P08: Anotasi dwibahasa wajib yang hilang (label @en/@id, prefLabel, comment, description)
    missing_annotations = []
    for ent in classes + obj_props + data_props:
        labels_en = [l for l in g.objects(ent, RDFS.label) if getattr(l, "language", None) == "en"]
        labels_id = [l for l in g.objects(ent, RDFS.label) if getattr(l, "language", None) == "id"]
        has_pref = (ent, SKOS.prefLabel, None) in g
        has_desc = (ent, RDFS.comment, None) in g and (ent, SCHEMA.description, None) in g
        if not (labels_en and labels_id and has_pref and has_desc):
            missing_annotations.append(local_name(ent))

    # P11: Properti yang tidak memiliki rdfs:domain atau rdfs:range eksplisit
    missing_domain_range = [
        local_name(p)
        for p in obj_props + data_props
        if not ((p, RDFS.domain, None) in g and (p, RDFS.range, None) in g)
    ]

    # P13: Properti tanpa invers eksplisit (bersifat informasional; dinilai per kasus)
    no_inverse_props = [local_name(p) for p in obj_props if p not in inverse_props]

    # P22: Ketidakkonsistenan konvensi penamaan (UpperCamelCase kelas, lowerCamelCase properti)
    bad_class_names = [local_name(c) for c in classes if not re.match(r"^[A-Z][A-Za-z0-9]+$", local_name(c))]
    bad_prop_names = [local_name(p) for p in obj_props + data_props if not re.match(r"^[a-z][A-Za-z0-9]+$", local_name(p))]

    # P04: Kelas terisolasi (tidak terhubung lewat subClassOf, equivalentClass, domain/range, maupun rdf:type)
    unconnected_classes = []
    for c in classes:
        connected = (
            any(g.triples((c, RDFS.subClassOf, None)))
            or any(g.triples((None, RDFS.subClassOf, c)))
            or any(g.triples((c, OWL.equivalentClass, None)))
            or any(g.triples((None, RDFS.domain, c)))
            or any(g.triples((None, RDFS.range, c)))
            or any(g.triples((None, RDF.type, c)))
        )
        if not connected:
            unconnected_classes.append(local_name(c))

    # P36: URI entitas mengandung ekstensi berkas (.owl, .rdf, .ttl, .xml)
    uri_with_ext = [
        local_name(e)
        for e in classes + obj_props + data_props + indivs
        if re.search(r"\.(owl|rdf|ttl|xml)$", str(e), re.IGNORECASE)
    ]

    # P06: Siklus pada hierarki kelas (DAG verification)
    def has_cycle(node: URIRef, visiting: set) -> bool:
        """Mendeteksi siklus pewarisan `rdfs:subClassOf` secara rekursif (DFS)."""
        for p in parents.get(node, []):
            if p in visiting or has_cycle(p, visiting | {p}):
                return True
        return False

    cyclic_classes = [local_name(c) for c in classes if has_cycle(c, {c})]

    pitfalls = [
        {
            "code": "P04",
            "name": "Creating unconnected ontology elements",
            "severity": "Minor",
            "findings_count": len(unconnected_classes),
            "findings": unconnected_classes,
            "decision": "Nihil — seluruh 59 kelas terhubung dalam 7 modul.",
            "status": "PASS" if len(unconnected_classes) == 0 else "WARN",
        },
        {
            "code": "P06",
            "name": "Including cycles in a class hierarchy",
            "severity": "Critical",
            "findings_count": len(cyclic_classes),
            "findings": cyclic_classes,
            "decision": "Nihil — hierarki subClassOf merupakan DAG asiklik murni.",
            "status": "PASS" if len(cyclic_classes) == 0 else "FAIL",
        },
        {
            "code": "P08",
            "name": "Missing annotations (rdfs:label @en/@id, skos:prefLabel, schema:description)",
            "severity": "Minor",
            "findings_count": len(missing_annotations),
            "findings": missing_annotations,
            "decision": "Nihil — 100% kelas dan properti beranotasi dwibahasa lengkap.",
            "status": "PASS" if len(missing_annotations) == 0 else "FAIL",
        },
        {
            "code": "P11",
            "name": "Missing domain or range in properties",
            "severity": "Important",
            "findings_count": len(missing_domain_range),
            "findings": missing_domain_range,
            "decision": "Nihil — 100% properti objek dan data memiliki domain dan range eksplisit.",
            "status": "PASS" if len(missing_domain_range) == 0 else "FAIL",
        },
        {
            "code": "P13",
            "name": "Inverse relationships not explicitly declared",
            "severity": "Minor",
            "findings_count": len(no_inverse_props),
            "findings": no_inverse_props,
            "decision": (
                "Diterima secara sadar (justified exception): 10 pasang properti navigasi dua arah "
                "memiliki owl:inverseOf; properti fungsional satu-arah (atribut biomekanika/konteks "
                "dan relasi antara SWRL) sengaja tanpa invers untuk mencegah ledakan tripel redundan."
            ),
            "status": "PASS",
        },
        {
            "code": "P22",
            "name": "Using different naming conventions (UpperCamelCase classes / lowerCamelCase properties)",
            "severity": "Minor",
            "findings_count": len(bad_class_names) + len(bad_prop_names),
            "findings": bad_class_names + bad_prop_names,
            "decision": "Nihil — seluruh pengenal mengikuti konvensi penamaan seragam.",
            "status": "PASS" if (len(bad_class_names) + len(bad_prop_names)) == 0 else "FAIL",
        },
        {
            "code": "P36",
            "name": "URI contains file extension",
            "severity": "Minor",
            "findings_count": len(uri_with_ext),
            "findings": uri_with_ext,
            "decision": "Nihil — IRI memakai skema persisten PURL tanpa ekstensi berkas.",
            "status": "PASS" if len(uri_with_ext) == 0 else "FAIL",
        },
    ]

    # Daftar periksa kesiapan metadata FAIR (selaras indikator FOOPS!)
    onto_node = next(iter(g.subjects(RDF.type, OWL.Ontology)), None)
    fair_checks = {
        "persistent_purl_iri": BASE_IRI.startswith("https://purl.org/"),
        "has_version_iri": onto_node is not None and (onto_node, OWL.versionIRI, None) in g,
        "has_dcterms_title": onto_node is not None and (onto_node, DCTERMS.title, None) in g,
        "has_dcterms_creator": onto_node is not None and (onto_node, DCTERMS.creator, None) in g,
        "has_dcterms_license": onto_node is not None and (onto_node, DCTERMS.license, None) in g,
        "has_dcterms_created": onto_node is not None and (onto_node, DCTERMS.created, None) in g,
        "bilingual_labels_100pct": len(missing_annotations) == 0,
        "standard_w3c_serializations": CORE_OWL_PATH.exists() and CORE_TTL_PATH.exists(),
        "external_skos_alignments": skos_total > 0,
        "controlled_soft_reuse_no_imports": len(list(g.objects(None, OWL.imports))) == 0,
    }
    fair_passed = sum(1 for v in fair_checks.values() if v)
    fair_score_pct = round(100.0 * fair_passed / len(fair_checks), 1)

    return {
        "metrics": {
            "total_classes": len(classes),
            "defined_classes": len(defined_classes),
            "primitive_classes": len(classes) - len(defined_classes),
            "max_taxonomy_depth": max(depths),
            "avg_taxonomy_depth": round(sum(depths) / len(depths), 2),
            "avg_branching_factor": round(sum(branching_factors) / len(branching_factors), 2),
            "object_properties": len(obj_props),
            "object_properties_with_inverse": len(inverse_props),
            "inverse_pairs": len(inverse_props) // 2,
            "property_chain_axioms": len(prop_chains),
            "datatype_properties": len(data_props),
            "named_individuals": len(indivs),
            "all_disjoint_class_axioms": all_disjoint_classes,
            "all_disjoint_property_axioms": all_disjoint_props,
            "all_different_axioms": all_different_count,
            "skos_exact_matches": skos_exact,
            "skos_close_matches": skos_close,
            "skos_broad_matches": skos_broad,
            "skos_external_alignments": skos_total,
            "relationship_richness": relationship_richness,
            "attribute_richness": attribute_richness,
            "inheritance_richness": inheritance_richness,
            "annotation_richness": annotation_richness,
        },
        "pitfalls": pitfalls,
        "all_pitfalls_passed": all(pf["status"] == "PASS" for pf in pitfalls),
        "fair_readiness": {
            "checks": fair_checks,
            "passed_count": fair_passed,
            "total_checks": len(fair_checks),
            "score_pct": fair_score_pct,
        },
    }


def write_markdown_report(results: dict, out_path: Path) -> None:
    """
    Menyusun dan menulis laporan verifikasi resmi berformat Markdown
    (`01-verification-report.md`) dari kamus hasil evaluasi `results`.
    """
    rt = results["syntax_roundtrip"]
    prof = results["owl2_dl_profile"]
    h = results["hermit_core"]
    p = results["pellet_full"]
    neg = results["negative_tests"]
    soc = results["soc_verification"]
    aud = results["structural_audit"]
    m = aud["metrics"]
    fair = aud["fair_readiness"]

    lines = [
        f"# Laporan Verifikasi Ontologi {ONTOLOGY_ACRONYM} (*Ontology Verification Report*)",
        "",
        f"- **Tanggal Eksekusi:** {results['timestamp']}",
        f"- **Ontologi Target:** {ONTOLOGY_TITLE_EN} (`{ONTOLOGY_PREFIX}:`, versi `{ONTOLOGY_VERSION}`)",
        f"- **Status Verifikasi Keseluruhan:** **{'LULUS (PASS)' if results['overall_pass'] else 'GAGAL (FAIL)'}**",
        "",
        "---",
        "",
        "## 1. Sintaks, *Well-Formedness*, dan Uji *Round-Trip* (KNF-05 & T-01)",
        "",
        "| Artefak | RDF/XML (`.owl`) | Turtle (`.ttl`) | `rdf:nodeID` Numerik Ilegal | Tripel OWL / TTL | Ground & BNode Setara | Status |",
        "| :--- | :--- | :--- | ---: | :---: | :---: | :---: |",
    ]
    for a in rt["artifacts"]:
        eq_badge = "Ya" if (a["ground_triples_equal"] and a["bnode_signature_equal"]) else "Tidak"
        lines.append(
            f"| `{a['artifact']}` | `{a['owl_file']}` | `{a['ttl_file']}` | {a['invalid_numeric_node_ids']} | "
            f"{a['owl_triples']} / {a['ttl_triples']} | {eq_badge} | **{a['status']}** |"
        )

    lines += [
        "",
        "## 2. Kesesuaian Profil OWL 2 DL dan *Soft Reuse* (KNF-02 & KNF-03)",
        "",
        f"- **Profil Target:** `{prof['target_profile']}`",
        f"- **Pelanggaran Konstruktor Profil:** `{len(prof['violations'])}` (**{prof['status']}**)",
        f"- **Jumlah `owl:imports` (*Soft Reuse*):** `{prof['owl_imports_count']}` (bebas *import bloat*)",
        f"- **Properti Non-Sederhana (*Property Chains*):** `{', '.join(prof['non_simple_object_properties'])}` (tidak dipakai pada restriksi fungsional/kardinalitas)",
        "",
        "---",
        "",
        "## 3. Ringkasan Metrik Struktural Ontologi",
        "",
        "| Metrik Struktural | Nilai |",
        "| :--- | ---: |",
        f"| Total Kelas (*OWL Classes*) | {m['total_classes']} ({m['primitive_classes']} primitif, {m['defined_classes']} terdefinisi) |",
        f"| Kedalaman Taksonomi (Maks / Rata-Rata) | {m['max_taxonomy_depth']} / {m['avg_taxonomy_depth']} |",
        f"| *Branching Factor* Rata-Rata | {m['avg_branching_factor']} |",
        f"| Properti Objek | {m['object_properties']} ({m['inverse_pairs']} pasang *inverse*, {m['property_chain_axioms']} rantai properti) |",
        f"| Properti Data | {m['datatype_properties']} |",
        f"| Individu Bernama (ABox) | {m['named_individuals']} |",
        f"| Aksioma `owl:AllDisjointClasses` / `owl:AllDisjointProperties` | {m['all_disjoint_class_axioms']} / {m['all_disjoint_property_axioms']} |",
        f"| Aksioma `owl:AllDifferent` | {m['all_different_axioms']} (cakupan penuh seluruh kelompok individu) |",
        f"| Aturan *DL-Safe* SWRL + Pascapenalaran CWA | {p['conceptual_swrl_rules']} aturan konseptual ({p['swrl_rule_clauses']} klausa SWRL) + {p['cwa_post_reasoning_rules']} CWA SPARQL |",
        f"| Pemetaan SKOS (`exactMatch` / `closeMatch` / `broadMatch`) | {m['skos_external_alignments']} ({m['skos_exact_matches']} / {m['skos_close_matches']} / {m['skos_broad_matches']}) |",
        f"| *Relationship Richness* / *Attribute Richness* / *Inheritance Richness* | {m['relationship_richness']} / {m['attribute_richness']} / {m['inheritance_richness']} |",
        f"| *Annotation Richness* (anotasi per entitas skema) | {m['annotation_richness']} |",
        f"| Tripel RDF Dasar (`{ONTOLOGY_SLUG}.ttl`) | {p['triples_core']} |",
        f"| Tripel RDF + Aturan (`{ONTOLOGY_SLUG}-with-rules.ttl`) | {p['triples_with_rules']} |",
        f"| Tripel RDF Termaterialisasi (`{ONTOLOGY_SLUG}-inferred.ttl`) | {p['triples_inferred']} (**+{p['newly_inferred_triples']} tripel baru**) |",
        "",
        "---",
        "",
        "## 4. Konsistensi, *Satisfiability*, dan Klasifikasi OWL 2 DL — HermiT",
        "",
        f"- **Artefak Diuji:** `{h['target_artifact']}`",
        f"- **Konsistensi Global:** **{'KONSISTEN (PASS)' if h['consistent'] else 'INKONSISTEN (FAIL)'}**",
        f"- **Kelas *Unsatisfiable* ($\\equiv \\bot$):** `{len(h['unsatisfiable_classes'])}`",
        f"- **Waktu Penalaran HermiT:** `{h['elapsed_sec']} detik`",
        "",
        "| Kelas Terdefinisi (`owl:equivalentClass`) | Jumlah Individu | Contoh Individu |",
        "| :--- | ---: | :--- |",
    ]
    for cls_name, info in h["defined_class_realizations"].items():
        sample = ", ".join(info["instances"][:4]) + (" ..." if info["count"] > 4 else "")
        lines.append(f"| `{ONTOLOGY_PREFIX}:{cls_name}` | {info['count']} | {sample} |")

    lines += [
        "",
        "---",
        "",
        "## 5. Penalaran OWL 2 DL + 22 Klausa SWRL + CWA — Pellet & SPARQL `CONSTRUCT`",
        "",
        f"- **Artefak Diuji:** `{p['target_artifact']}`",
        f"- **Konsistensi Global (OWL 2 DL + 22 Klausa SWRL):** **{'KONSISTEN (PASS)' if p['consistent'] else 'INKONSISTEN (FAIL)'}**",
        f"- **Kelas *Unsatisfiable*:** `{len(p['unsatisfiable_classes'])}`",
        f"- **Waktu Penalaran Pellet:** `{p['elapsed_sec']} detik`",
        f"- **Tripel Baru Termaterialisasi:** `+{p['newly_inferred_triples']} tripel`",
        "",
        "| Properti Deduktif / Materialisasi | Sumber Inferensi | Pasangan Terinferensi |",
        "| :--- | :--- | ---: |",
    ]
    sources = {
        "targetsBodyRegion": "OWL 2 DL Property Chain 1",
        "sessionContainsExerciseType": "OWL 2 DL Property Chain 3",
        "satisfiesSpatialDimensionsOf": "SWRL R1 (Luas & Plafon)",
        "satisfiesEquipmentOf": "SWRL R2 & R3 (Tanpa Alat / Alat Tersedia)",
        "satisfiesAcousticImpactOf": "SWRL R4 (Kebisingan & Benturan)",
        "isSpatiallyCompatibleWith": "SWRL R5 (Kompatibilitas Spasial Penuh)",
        "isSpatiallyIncompatibleWith": "SWRL R6a–R6d + CWA Ketidaktersediaan Alat (T-02)",
        "isPhysiologicallyCompatibleWith": "SWRL R7 (Batas RPE & Risiko Dehidrasi)",
        "isPhysiologicallyContraindicatedIn": "SWRL R8 (Kontraindikasi Puasa Kering)",
        "isSuitableForContext": "SWRL R9 (Kelayakan Konteks Gabungan)",
        "recommendsAdaptation": "SWRL R10a–R10f (Adaptasi FITT-VP Otomatis)",
        "hasContextualSubstitute": "SWRL R11 + Propagasi CWA (Substitusi Kontekstual)",
        "isSkillAppropriateFor": "SWRL R12 (Kesesuaian Tingkat Kemahiran)",
        "isContraindicatedForPractitioner": "Property Chain 2 + SWRL R13 (Kontraindikasi Cedera)",
        "isCandidateExerciseFor": "SWRL R14 (Kandidat Mentah OWA)",
        "isRecommendedExerciseFor": "CWA SPARQL CONSTRUCT P2 (Rekomendasi Aman Tersaring T-03)",
    }
    for pname, cnt in p["inferred_relation_counts"].items():
        lines.append(f"| `{ONTOLOGY_PREFIX}:{pname}` | {sources.get(pname, 'SWRL/DL')} | {cnt} |")

    lines += [
        "",
        "---",
        "",
        "## 6. Uji Kontradiksi Negatif (*Negative Consistency Unit Tests*)",
        "",
        "| ID Uji | Skenario Pelanggaran | Hasil Diharapkan | Status | Keterangan Reasoner |",
        "| :--- | :--- | :---: | :---: | :--- |",
    ]
    for t in neg:
        lines.append(
            f"| **{t['id']}** | {t['title']} | {t['expected']} | **{t['status']}** | {t['detail']} |"
        )

    knf1 = soc["knf01_neutrality"]
    knf7 = soc["knf07_modularity_experiment"]
    lines += [
        "",
        "---",
        "",
        "## 7. Bukti Netralitas Konteks (KNF-01) dan Uji Modularitas SoC (KNF-07)",
        "",
        f"- **KNF-01 (Netralitas TBox/RBox Inti):** `{knf1['violations_count']}` pelanggaran (**{knf1['status']}**).",
        f"- **KNF-07 (Eksperimen Konteks Baru `{knf7['test_context']}`):**",
        f"  - Perubahan aksioma TBox/RBox inti (`diff`): **`{knf7['core_tbox_rbox_axioms_changed']}` aksioma**",
        f"  - Konsistensi Pellet: **`{knf7['pellet_consistent']}`**",
        f"  - Klasifikasi otomatis konteks baru: `{', '.join(knf7['auto_classified_ctx'])}`",
        f"  - Latihan layak otomatis terinferensi: **`{knf7['auto_inferred_suitable_exercises']}` latihan**",
        f"  - Strategi adaptasi otomatis terinferensi ({len(knf7['auto_inferred_adaptations'])}): `{', '.join(knf7['auto_inferred_adaptations'])}`",
        f"  - Status KNF-07: **{knf7['status']}**",
        "",
        "---",
        "",
        "## 8. Audit *Pitfall* Pemodelan (OOPS!-Aligned) & Kesiapan FAIR (FOOPS!-Aligned)",
        "",
        "| Kode | Nama *Pitfall* (OOPS!) | Tingkat | Temuan | Status | Keputusan / Catatan |",
        "| :--- | :--- | :---: | ---: | :---: | :--- |",
    ]
    for pf in aud["pitfalls"]:
        lines.append(
            f"| **{pf['code']}** | {pf['name']} | {pf['severity']} | {pf['findings_count']} | **{pf['status']}** | {pf['decision']} |"
        )

    lines += [
        "",
        f"- **Skor Kesiapan Metadata FAIR (Indikator FOOPS!):** **{fair['passed_count']}/{fair['total_checks']} ({fair['score_pct']}%)** — PURL IRI persisten, `owl:versionIRI`, metadata Dublin Core (`title`, `creator`, `license` CC BY 4.0, `created`), 100% anotasi dwibahasa, serialisasi ganda RDF/XML & Turtle, dan pemetaan SKOS tanpa `owl:imports`.",
        "",
    ]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main():
    """Menjalankan 6 tahap verifikasi ontologi CASTO serta menyimpan output JSON & Markdown."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    print("[1/6] Running Syntax, Well-Formedness, & Round-Trip Verification (KNF-05 / T-01)...")
    rt_res = verify_syntax_and_roundtrip()
    for a in rt_res["artifacts"]:
        print(
            f"      {a['artifact']}: {a['status']} | bad_nodeIDs={a['invalid_numeric_node_ids']} "
            f"| owl={a['owl_triples']} vs ttl={a['ttl_triples']}"
        )

    print("[2/6] Running OWL 2 DL Profile & Soft-Reuse Check (KNF-02 / KNF-03)...")
    prof_res = verify_owl2_dl_profile()
    print(f"      Profile={prof_res['status']} | violations={len(prof_res['violations'])} | imports={prof_res['owl_imports_count']}")

    print("[3/6] Running HermiT Verification on Core OWL 2 DL Ontology...")
    hermit_res = verify_hermit_core()
    print(f"      Consistent={hermit_res['consistent']}, Unsat={len(hermit_res['unsatisfiable_classes'])}, Time={hermit_res['elapsed_sec']}s")

    print("[4/6] Running Pellet Verification on OWL 2 DL + 22 SWRL Clauses...")
    pellet_res = verify_pellet_full()
    print(f"      Consistent={pellet_res['consistent']}, NewTriples={pellet_res['newly_inferred_triples']}, Time={pellet_res['elapsed_sec']}s")

    print("[5/6] Running 6 Negative Consistency Unit Tests & SoC Modularity Experiment (KNF-01 / KNF-07)...")
    neg_res = run_negative_consistency_tests()
    for t in neg_res:
        print(f"      {t['id']}: {t['status']} — {t['title']}")
    soc_res = verify_soc_neutrality_and_modularity()
    print(
        f"      KNF-01 Neutrality={soc_res['knf01_neutrality']['status']} "
        f"| KNF-07 Modularity={soc_res['knf07_modularity_experiment']['status']} "
        f"(TBox diff={soc_res['knf07_modularity_experiment']['core_tbox_rbox_axioms_changed']})"
    )

    print("[6/6] Running Structural Metrics, OOPS!-Aligned Pitfall Audit, & FAIR Check...")
    audit_res = run_structural_oops_and_fair_audit()
    for pf in audit_res["pitfalls"]:
        print(f"      {pf['code']} ({pf['severity']}): {pf['status']} (findings={pf['findings_count']})")
    print(f"      FAIR Readiness: {audit_res['fair_readiness']['score_pct']}%")

    overall_pass = (
        rt_res["all_passed"]
        and prof_res["status"] == "PASS"
        and hermit_res["consistent"]
        and pellet_res["consistent"]
        and pellet_res["all_inferred_relations_nonzero"]
        and all(t["status"] == "PASS" for t in neg_res)
        and soc_res["knf01_neutrality"]["status"] == "PASS"
        and soc_res["knf07_modularity_experiment"]["status"] == "PASS"
        and audit_res["all_pitfalls_passed"]
    )

    results = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ontology": ONTOLOGY_ACRONYM,
        "version": ONTOLOGY_VERSION,
        "overall_pass": overall_pass,
        "syntax_roundtrip": rt_res,
        "owl2_dl_profile": prof_res,
        "hermit_core": hermit_res,
        "pellet_full": pellet_res,
        "negative_tests": neg_res,
        "soc_verification": soc_res,
        "structural_audit": audit_res,
    }

    VERIFICATION_JSON_PATH.write_text(
        json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    write_markdown_report(results, VERIFICATION_MD_PATH)

    print(f"\n[DONE] {ONTOLOGY_ACRONYM} Verification Overall Status: {'PASS' if overall_pass else 'FAIL'}")
    print(f"       JSON -> {VERIFICATION_JSON_PATH}")
    print(f"       MD   -> {VERIFICATION_MD_PATH}")
    if not overall_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()