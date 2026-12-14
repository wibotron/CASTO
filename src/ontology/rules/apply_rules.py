"""
CASTO — Pipeline Injeksi Aturan SWRL, Penalaran Pellet & Pascapenalaran CWA
==========================================================================
Sumber kebenaran tunggal (*Single Source of Truth*) bagi seluruh 14 aturan
konseptual DL-Safe SWRL (22 klausa) serta kueri pascapenalaran berbasis
Closed-World Assumption (CWA) menggunakan SPARQL CONSTRUCT.

Mengapa perlu pemisahan OWL 2 DL inti, SWRL, dan pascapenalaran CWA?
  1. Inti `casto.owl` dijaga murni OWL 2 DL agar tetap 100% kompatibel dengan
     reasoner HermiT. Perbandingan numerik antar dua properti berbeda (mis.
     `requiredFloorAreaSqm <= usableFloorAreaSqm`) tidak dapat diekspresikan
     dalam OWL 2 DL murni tanpa melanggar *tree-model property*, sehingga
     dimodelkan sebagai aturan DL-Safe SWRL dan dinalar oleh Pellet.
  2. Aturan tertentu membutuhkan *negation-as-failure* (mis. alat tidak
     tersedia di lingkungan, atau menyaring latihan kandidat yang tidak
     terkontraindikasi cedera). Di bawah Open-World Assumption (OWA) bawaan
     OWL/SWRL, ketiadaan relasi tidak berarti salah; oleh karena itu proses
     tersebut dijalankan secara eksplisit pada tahap pascapenalaran CWA.

Alur Eksekusi Pipeline:
  1. Bangun ontologi inti OWL 2 DL (`casto.owl` / `casto.ttl`) bila belum ada.
  2. Hasilkan otomatis berkas `rules/casto_rules.swrl` langsung dari
     `SWRL_RULE_SPECS` agar kode dan dokumentasi aturan selalu sinkron (T-05).
  3. Suntikkan 22 klausa DL-Safe SWRL -> `artifacts/casto-with-rules.{owl,ttl}`.
  4. Jalankan Pellet (OWL 2 DL + SWRL) untuk mematerialisasikan deduksi OWA.
  5. Sanitasi ID blank-node ke XML NCName valid (T-01), lakukan penutupan
     hierarki `rdfs:subClassOf`, lalu jalankan kueri CWA SPARQL CONSTRUCT:
       - P1a/P1b: Ketidaktersediaan alat -> `isSpatiallyIncompatibleWith` +
                  propagasi substitusi kontekstual (T-02).
       - P2:      Penapisan kontraindikasi -> `isRecommendedExerciseFor` /
                  `hasRecommendedExercise` untuk konsumsi Sistem Rekomendasi
                  Tahap 2 (T-03).
  6. Ekspor graf termaterialisasi akhir -> `artifacts/casto-inferred.{owl,ttl}`.
"""

import re
import sys
import time
import warnings
from pathlib import Path

from owlready2 import Imp, sync_reasoner_pellet
from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import OWL, RDF, RDFS

# Pastikan direktori induk src/ontology berada di sys.path agar import config dan
# build_ontology tetap berjalan baik saat dipanggil langsung maupun lewat run_all.py.
ROOT_ONTOLOGY_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_ONTOLOGY_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_ONTOLOGY_DIR))

from build_ontology import (
    bind_standard_prefixes,
    build_core_ontology,
    export_ontology,
    sanitize_blank_nodes,
)
from config import (
    ARTIFACTS_DIR,
    BASE_IRI,
    CORE_OWL_PATH,
    CORE_TTL_PATH,
    INFERRED_OWL_PATH,
    INFERRED_TTL_PATH,
    ONTOLOGY_ACRONYM,
    ONTOLOGY_PREFIX,
    ONTOLOGY_TITLE_EN,
    SWRL_TEXT_PATH,
    VERSION_IRI,
    WITH_RULES_OWL_PATH,
    WITH_RULES_TTL_PATH,
)

# ---------------------------------------------------------------------------
# Spesifikasi Aturan DL-Safe SWRL — Sumber Kebenaran Tunggal (14 aturan / 22 klausa)
# Skema tuple: (rule_id, group_label, description_id, owlready2_rule_str)
# Catatan: Seluruh klausa bersifat DL-Safe (variabel hanya terikat pada individu
# eksplisit di ABox) sehingga penalaran Pellet tetap terjamin decidable.
# ---------------------------------------------------------------------------
SWRL_RULE_SPECS = [
    # --- GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL) ---
    (
        "R1_SpatialDimensionsMatch",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Latihan memenuhi dimensi fisik ruang bila kebutuhan luas lantai dan tinggi plafon <= batas ruang.",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "requiredFloorAreaSqm(?e, ?reqArea), usableFloorAreaSqm(?env, ?availArea), "
        "requiredCeilingClearanceM(?e, ?reqCeil), ceilingHeightM(?env, ?availCeil), "
        "lessThanOrEqual(?reqArea, ?availArea), lessThanOrEqual(?reqCeil, ?availCeil) "
        "-> satisfiesSpatialDimensionsOf(?e, ?env)",
    ),
    (
        "R2_EquipmentBodyweightUniversal",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Latihan berat badan murni tanpa peralatan eksternal memenuhi syarat alat pada ruang mana pun.",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "requiresNoExternalEquipment(?e, true) "
        "-> satisfiesEquipmentOf(?e, ?env)",
    ),
    (
        "R3_EquipmentAvailableMatch",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Latihan beralat memenuhi syarat alat bila peralatan utamanya tersedia pada lingkungan latihan.",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "requiresPrimaryEquipment(?e, ?eq), hasAvailableEquipment(?env, ?eq) "
        "-> satisfiesEquipmentOf(?e, ?env)",
    ),
    (
        "R4_AcousticAndImpactCompliance",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Latihan memenuhi batas akustik dan benturan lantai ruang bila peringkatnya <= batas ruang.",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "hasNoiseLevel(?e, ?nl), hasSeverityRank(?nl, ?eNoise), maxAllowedNoiseRank(?env, ?maxNoise), "
        "hasImpactLevel(?e, ?il), hasSeverityRank(?il, ?eImp), maxAllowedImpactRank(?env, ?maxImp), "
        "lessThanOrEqual(?eNoise, ?maxNoise), lessThanOrEqual(?eImp, ?maxImp) "
        "-> satisfiesAcousticImpactOf(?e, ?env)",
    ),
    (
        "R5_FullSpatialCompatibility",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Kompatibilitas spasial penuh tercapai bila dimensi, alat, dan akustik/benturan terpenuhi.",
        "satisfiesSpatialDimensionsOf(?e, ?env), "
        "satisfiesEquipmentOf(?e, ?env), "
        "satisfiesAcousticImpactOf(?e, ?env) "
        "-> isSpatiallyCompatibleWith(?e, ?env)",
    ),
    (
        "R6a_SpatialIncompatibility_FloorOverflow",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Ketidakcocokan spasial terdeteksi bila kebutuhan luas lantai melebihi luas lantai efektif ruang.",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "requiredFloorAreaSqm(?e, ?reqArea), usableFloorAreaSqm(?env, ?availArea), "
        "greaterThan(?reqArea, ?availArea) "
        "-> isSpatiallyIncompatibleWith(?e, ?env)",
    ),
    (
        "R6b_SpatialIncompatibility_ImpactOverflow",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Ketidakcocokan spasial terdeteksi bila peringkat benturan lantai latihan melebihi batas ruang.",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "hasImpactLevel(?e, ?il), hasSeverityRank(?il, ?eImp), maxAllowedImpactRank(?env, ?maxImp), "
        "greaterThan(?eImp, ?maxImp) "
        "-> isSpatiallyIncompatibleWith(?e, ?env)",
    ),
    (
        "R6c_SpatialIncompatibility_CeilingOverflow",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Ketidakcocokan spasial terdeteksi bila kebutuhan tinggi plafon latihan melebihi tinggi plafon ruang (T-02).",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "requiredCeilingClearanceM(?e, ?reqCeil), ceilingHeightM(?env, ?availCeil), "
        "greaterThan(?reqCeil, ?availCeil) "
        "-> isSpatiallyIncompatibleWith(?e, ?env)",
    ),
    (
        "R6d_SpatialIncompatibility_NoiseOverflow",
        "GROUP A: SPATIAL, EQUIPMENT, & ACOUSTIC-IMPACT REASONING (GENERAL)",
        "Ketidakcocokan spasial terdeteksi bila peringkat kebisingan latihan melebihi batas ruang (T-02).",
        "StrengthExercise(?e), SpatialEnvironmentContext(?env), "
        "hasNoiseLevel(?e, ?nl), hasSeverityRank(?nl, ?eNoise), maxAllowedNoiseRank(?env, ?maxNoise), "
        "greaterThan(?eNoise, ?maxNoise) "
        "-> isSpatiallyIncompatibleWith(?e, ?env)",
    ),
    # --- GROUP B: PHYSIOLOGICAL-TEMPORAL & DRY FASTING REASONING (GENERAL) ---
    (
        "R7_PhysiologicalCompatibility",
        "GROUP B: PHYSIOLOGICAL-TEMPORAL & DRY FASTING REASONING (GENERAL)",
        "Latihan aman secara fisiologis bila RPE bawaan dan risiko dehidrasinya berada di dalam ambang konteks.",
        "StrengthExercise(?e), PhysiologicalTemporalContext(?phys), "
        "defaultRPE(?e, ?rpe), recommendedMaxRPE(?phys, ?maxRpe), "
        "hasHydrationRisk(?e, ?hr), hasSeverityRank(?hr, ?eHyd), maxAllowedHydrationRiskRank(?phys, ?maxHyd), "
        "lessThanOrEqual(?rpe, ?maxRpe), lessThanOrEqual(?eHyd, ?maxHyd) "
        "-> isPhysiologicallyCompatibleWith(?e, ?phys)",
    ),
    (
        "R8_PhysiologicalContraindication_DryFasting",
        "GROUP B: PHYSIOLOGICAL-TEMPORAL & DRY FASTING REASONING (GENERAL)",
        "Pada puasa kering (tanpa asupan cairan), latihan dengan risiko dehidrasi melampaui ambang dikontraindikasikan.",
        "StrengthExercise(?e), PhysiologicalTemporalContext(?phys), "
        "isFastingState(?phys, true), allowsFluidIntake(?phys, false), "
        "hasHydrationRisk(?e, ?hr), hasSeverityRank(?hr, ?eHyd), maxAllowedHydrationRiskRank(?phys, ?maxHyd), "
        "greaterThan(?eHyd, ?maxHyd) "
        "-> isPhysiologicallyContraindicatedIn(?e, ?phys)",
    ),
    # --- GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION ---
    (
        "R9_CompositeContextSuitability",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Latihan layak pada konteks gabungan bila kompatibel secara spasial sekaligus fisiologis.",
        "TrainingContext(?ctx), hasSpatialContext(?ctx, ?env), hasPhysiologicalContext(?ctx, ?phys), "
        "isSpatiallyCompatibleWith(?e, ?env), isPhysiologicallyCompatibleWith(?e, ?phys) "
        "-> isSuitableForContext(?e, ?ctx)",
    ),
    (
        "R10a_Adaptation_DryFastingVolume",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Puasa kering merekomendasikan pengurangan volume set sebesar 25-35%.",
        "TrainingContext(?ctx), hasPhysiologicalContext(?ctx, ?phys), "
        "isFastingState(?phys, true), allowsFluidIntake(?phys, false) "
        "-> recommendsAdaptation(?ctx, Adapt_ReduceVolume30Pct)",
    ),
    (
        "R10b_Adaptation_DryFastingRPE",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Puasa kering merekomendasikan pembatasan intensitas subjektif RPE <= 7.0 (3-4 RIR).",
        "TrainingContext(?ctx), hasPhysiologicalContext(?ctx, ?phys), "
        "isFastingState(?phys, true), allowsFluidIntake(?phys, false) "
        "-> recommendsAdaptation(?ctx, Adapt_CapRPEAt7)",
    ),
    (
        "R10c_Adaptation_DryFastingRest",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Puasa kering merekomendasikan perpanjangan jeda istirahat antarset menjadi 120-180 detik.",
        "TrainingContext(?ctx), hasPhysiologicalContext(?ctx, ?phys), "
        "isFastingState(?phys, true), allowsFluidIntake(?phys, false) "
        "-> recommendsAdaptation(?ctx, Adapt_ExtendRestInterval120s)",
    ),
    (
        "R10d_Adaptation_DryFastingMiddayWindow",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Bila sisa waktu menuju rehidrasi > 3.0 jam (tengah hari), hindari latihan pemicu keringat tinggi. "
        "(Catatan T-04: jendela transisi 1.5 < jam <= 3.0 sengaja menggunakan tiga strategi dasar R10a-R10c.)",
        "TrainingContext(?ctx), hasPhysiologicalContext(?ctx, ?phys), "
        "isFastingState(?phys, true), allowsFluidIntake(?phys, false), "
        "hoursUntilRehydration(?phys, ?hrs), greaterThan(?hrs, 3.0) "
        "-> recommendsAdaptation(?ctx, Adapt_AvoidHighSweatMiddayWindow)",
    ),
    (
        "R10e_Adaptation_DryFastingPreIftarWindow",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Bila sisa waktu menuju rehidrasi <= 1.5 jam (menjelang berbuka), manfaatkan jendela moderat pra-berbuka.",
        "TrainingContext(?ctx), hasPhysiologicalContext(?ctx, ?phys), "
        "isFastingState(?phys, true), allowsFluidIntake(?phys, false), "
        "hoursUntilRehydration(?phys, ?hrs), lessThanOrEqual(?hrs, 1.5) "
        "-> recommendsAdaptation(?ctx, Adapt_PreIftarModerateWindow)",
    ),
    (
        "R10f_Adaptation_ConstrainedIndoorTempo",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Ruang dalam ruangan terbatas (<= 6.0 m2) merekomendasikan kontrol tempo eksentrik dan akustik.",
        "TrainingContext(?ctx), hasSpatialContext(?ctx, ?env), "
        "IndoorEnvironment(?env), usableFloorAreaSqm(?env, ?area), lessThanOrEqual(?area, 6.0) "
        "-> recommendsAdaptation(?ctx, Adapt_ControlledTempoLowNoise)",
    ),
    (
        "R11_ContextualExerciseSubstitution",
        "GROUP C: COMPOSITE CONTEXT SUITABILITY, ADAPTATION & SUBSTITUTION",
        "Bila latihan e1 tidak kompatibel secara spasial sedangkan e2 layak pada konteks tersebut dengan "
        "pola gerak dan otot primer sama, maka e2 menjadi substitusi kontekstual bagi e1.",
        "StrengthExercise(?e1), StrengthExercise(?e2), "
        "TrainingContext(?ctx), hasSpatialContext(?ctx, ?env), "
        "isSpatiallyIncompatibleWith(?e1, ?env), isSuitableForContext(?e2, ?ctx), "
        "hasMovementPattern(?e1, ?mp), hasMovementPattern(?e2, ?mp), "
        "targetsPrimaryMuscle(?e1, ?m), targetsPrimaryMuscle(?e2, ?m) "
        "-> hasContextualSubstitute(?e1, ?e2)",
    ),
    # --- GROUP D: PRACTITIONER SAFETY, LEVEL MATCH & CANDIDATE INFERENCE ---
    (
        "R12_SkillLevelAppropriateness",
        "GROUP D: PRACTITIONER SAFETY, LEVEL MATCH & CANDIDATE INFERENCE",
        "Latihan sesuai tingkat kemahiran bila peringkat pengalaman praktisi >= tingkat kesulitan latihan.",
        "Practitioner(?p), hasExperienceLevel(?p, ?plvl), hasLevelRank(?plvl, ?pRank), "
        "StrengthExercise(?e), hasDifficultyLevel(?e, ?elvl), hasLevelRank(?elvl, ?eRank), "
        "greaterThanOrEqual(?pRank, ?eRank) "
        "-> isSkillAppropriateFor(?e, ?p)",
    ),
    (
        "R13_InjuryContraindication",
        "GROUP D: PRACTITIONER SAFETY, LEVEL MATCH & CANDIDATE INFERENCE",
        "Latihan dikontraindikasikan bagi praktisi bila membebani sendi yang terdampak cedera praktisi.",
        "Practitioner(?p), hasInjuryCondition(?p, ?inj), affectsAnatomicalJoint(?inj, ?j), "
        "StrengthExercise(?e), placesHighStressOnJoint(?e, ?j) "
        "-> isContraindicatedForPractitioner(?e, ?p)",
    ),
    (
        "R14_CandidateExerciseInference",
        "GROUP D: PRACTITIONER SAFETY, LEVEL MATCH & CANDIDATE INFERENCE",
        "Menurunkan kandidat mentah OWA (tujuan, kelayakan konteks, kemahiran). "
        "Penyaringan kontraindikasi cedera menjadi isRecommendedExerciseFor dilakukan via CWA SPARQL CONSTRUCT (T-03).",
        "Practitioner(?p), hasTrainingGoal(?p, ?g), operatesInContext(?p, ?ctx), "
        "StrengthExercise(?e), supportsTrainingGoal(?e, ?g), "
        "isSuitableForContext(?e, ?ctx), isSkillAppropriateFor(?e, ?p) "
        "-> isCandidateExerciseFor(?e, ?p)",
    ),
]

# Daftar tuple ringkas (nama, rule_str) untuk kompatibilitas modul verifikasi
SWRL_RULES = [(rid, rule_str) for rid, _, _, rule_str in SWRL_RULE_SPECS]

# ---------------------------------------------------------------------------
# Aturan Pascapenalaran Closed-World Assumption (CWA) Berbasis SPARQL CONSTRUCT
# Mengekspresikan Negation-as-Failure (FILTER NOT EXISTS) secara jujur dan
# terpisah di luar logika Open-World (OWA) milik OWL 2 DL / SWRL.
# ---------------------------------------------------------------------------
# P1a: Menandai ketidakcocokan alat jika latihan membutuhkan alat yang tidak
# terdaftar pada hasAvailableEquipment milik lingkungan (butuh CWA).
CWA_EQUIPMENT_INCOMPATIBILITY_QUERY = f"""
PREFIX {ONTOLOGY_PREFIX}: <{BASE_IRI}>

CONSTRUCT {{
  ?e {ONTOLOGY_PREFIX}:isSpatiallyIncompatibleWith ?env .
}}
WHERE {{
  ?e a {ONTOLOGY_PREFIX}:StrengthExercise .
  ?env a {ONTOLOGY_PREFIX}:SpatialEnvironmentContext .
  FILTER NOT EXISTS {{ ?e {ONTOLOGY_PREFIX}:satisfiesEquipmentOf ?env . }}
}}
"""

# P1b: Menyebarkan relasi substitusi kontekstual untuk pasangan latihan yang baru
# terdeteksi tidak kompatibel secara alat pada langkah P1a di atas.
CWA_SUBSTITUTE_PROPAGATION_QUERY = f"""
PREFIX {ONTOLOGY_PREFIX}: <{BASE_IRI}>

CONSTRUCT {{
  ?e1 {ONTOLOGY_PREFIX}:hasContextualSubstitute ?e2 .
  ?e2 {ONTOLOGY_PREFIX}:isContextualSubstituteFor ?e1 .
}}
WHERE {{
  ?e1 a {ONTOLOGY_PREFIX}:StrengthExercise ;
      {ONTOLOGY_PREFIX}:isSpatiallyIncompatibleWith ?env ;
      {ONTOLOGY_PREFIX}:hasMovementPattern ?mp ;
      {ONTOLOGY_PREFIX}:targetsPrimaryMuscle ?m .
  ?ctx a {ONTOLOGY_PREFIX}:TrainingContext ;
       {ONTOLOGY_PREFIX}:hasSpatialContext ?env .
  ?e2 a {ONTOLOGY_PREFIX}:StrengthExercise ;
      {ONTOLOGY_PREFIX}:isSuitableForContext ?ctx ;
      {ONTOLOGY_PREFIX}:hasMovementPattern ?mp ;
      {ONTOLOGY_PREFIX}:targetsPrimaryMuscle ?m .
  FILTER(?e1 != ?e2)
}}
"""

# P2: Menurunkan rekomendasi akhir yang aman dengan mengurangkan himpunan kandidat
# mentah (OWA R14) terhadap latihan yang terkontraindikasi cedera sendi.
CWA_SAFE_RECOMMENDATION_QUERY = f"""
PREFIX {ONTOLOGY_PREFIX}: <{BASE_IRI}>

CONSTRUCT {{
  ?e {ONTOLOGY_PREFIX}:isRecommendedExerciseFor ?p .
  ?p {ONTOLOGY_PREFIX}:hasRecommendedExercise ?e .
}}
WHERE {{
  ?e {ONTOLOGY_PREFIX}:isCandidateExerciseFor ?p .
  FILTER NOT EXISTS {{
    ?e {ONTOLOGY_PREFIX}:isContraindicatedForPractitioner ?p .
  }}
}}
"""


def _format_human_readable_swrl(rule_str: str) -> str:
    """
    Mengubah string aturan format Owlready2 menjadi format SWRL kanonik yang
    mudah dibaca manusia dengan prefix `swrlb:` pada setiap atom built-in.

    Input:  rule_str (string aturan Owlready2 satu baris `body -> head`).
    Output: string SWRL multi-baris dengan pemisah konjungsi `^`.
    """
    body, head = [part.strip() for part in rule_str.split("->", 1)]
    for builtin in ("lessThanOrEqual", "greaterThanOrEqual", "greaterThan", "lessThan"):
        body = re.sub(rf"\b{builtin}\(", f"swrlb:{builtin}(", body)
    # Pecah atom tepat pada batas "), " agar koma di dalam argumen atom tidak ikut terpotong
    atoms = [a.strip() for a in re.split(r"\),\s*", body)]
    atoms = [a if a.endswith(")") else a + ")" for a in atoms]
    formatted_body = " ^\n".join(atoms)
    return f"{formatted_body}\n-> {head}"


def export_swrl_text(output_path: Path = SWRL_TEXT_PATH) -> None:
    """
    Menghasilkan berkas dokumentasi aturan `casto_rules.swrl` secara otomatis
    dari `SWRL_RULE_SPECS` agar spesifikasi tertulis dan kode selalu sinkron (T-05).

    Input:  output_path (target file `.swrl`, default ke `SWRL_TEXT_PATH`).
    Output: File teks UTF-8 berisi seluruh aturan SWRL terkelompok beserta deskripsi.
    """
    lines = [
        "# =============================================================================",
        f"# {ONTOLOGY_ACRONYM} — {ONTOLOGY_TITLE_EN}",
        f"# DL-Safe SWRL Rule Specification (14 Conceptual Rules / {len(SWRL_RULE_SPECS)} Clauses)",
        "# =============================================================================",
        "# AUTO-GENERATED from src/ontology/rules/apply_rules.py (SWRL_RULE_SPECS).",
        "# Do not edit manually; re-run apply_rules.py to keep rules synchronized (T-05).",
        f"# Base Prefix: {ONTOLOGY_PREFIX}: <{BASE_IRI}>",
        "# Built-ins:   swrlb: <http://www.w3.org/2003/11/swrlb#>",
        "# Execution:   Evaluated by Pellet (OWL 2 DL + DL-Safe SWRL Built-ins).",
        "#              Core OWL 2 DL ontology (casto.owl) remains 100% compatible",
        "#              with HermiT; SWRL clauses are modularized into",
        "#              casto-with-rules.owl and materialized into casto-inferred.owl.",
        "# Post-Step:   Closed-World Negation-as-Failure (equipment unavailability &",
        "#              injury-filtered recommendations) is materialized via SPARQL",
        "#              CONSTRUCT after Pellet completes Open-World reasoning.",
        "# =============================================================================",
        "",
    ]
    current_group = None
    for rule_id, group_label, desc_id, rule_str in SWRL_RULE_SPECS:
        if group_label != current_group:
            lines.append(f"# --- {group_label} ---")
            lines.append("")
            current_group = group_label
        lines.append(f"[{rule_id}]")
        lines.append(f"# {desc_id}")
        lines.append(_format_human_readable_swrl(rule_str))
        lines.append("")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def inject_swrl_rules(onto) -> None:
    """
    Menyuntikkan seluruh 22 klausa aturan DL-Safe SWRL ke dalam objek ontologi
    Owlready2 sebagai entitas `Imp` (implication rule) untuk dieksekusi Pellet.
    """
    with onto:
        for rule_name, rule_str in SWRL_RULES:
            imp = Imp()
            imp.set_as_rule(rule_str)
            imp.label.append(rule_name)


def save_rdflib_graph(
    g: Graph, owl_path: Path, ttl_path: Path, keep_existing_owl: bool = False
) -> None:
    """
    Menyimpan graf RDFLib dengan prefix terikat rapi ke format Turtle dan RDF/XML.

    Alasan parameter `keep_existing_owl`:
      Pada artefak `casto-with-rules.owl`, ekspor RDF/XML bawaan Owlready2
      dipertahankan (`keep_existing_owl=True`) agar tipe blank-node `swrl:AtomList`
      tetap utuh dikenali oleh Protégé dan Pellet tanpa disederhanakan ulang
      oleh serializer RDFLib.
    """
    bind_standard_prefixes(g)
    # Pastikan node owl:Ontology menyertakan owl:versionIRI demi kepatuhan metadata FAIR
    for s in list(g.subjects(RDF.type, OWL.Ontology)):
        g.add((s, OWL.versionIRI, URIRef(VERSION_IRI)))
    if not keep_existing_owl:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            g.serialize(destination=str(owl_path), format="xml")
    g.serialize(destination=str(ttl_path), format="turtle")


def _materialize_rdfs_subclass_closure(g: Graph) -> int:
    """
    Mematerialisasikan penutupan transitif `rdfs:subClassOf` yang sah untuk seluruh
    kelas bernama CASTO (jika `x rdf:type C` dan `C rdfs:subClassOf* D`, maka
    tambahkan `x rdf:type D`).

    Alasan Teknis:
      Pellet melalui Owlready2 umumnya hanya mengembalikan tipe spesifik langsung
      atau sebagian superkelas; dengan mematerialisasikan penutupan `rdf:type` ke
      superkelasnya, kueri SPARQL 1.1 dan pengecekan `sh:targetClass` SHACL
      (yang berjalan tanpa inferensi runtime) dapat melihat keanggotaan penuh.

    Output: Jumlah tripel `rdf:type` baru yang ditambahkan ke graf `g`.
    """
    subclass_edges: dict[URIRef, set[URIRef]] = {}
    for sub, _, sup in g.triples((None, RDFS.subClassOf, None)):
        if isinstance(sub, URIRef) and isinstance(sup, URIRef):
            if str(sub).startswith(BASE_IRI) and str(sup).startswith(BASE_IRI):
                subclass_edges.setdefault(sub, set()).add(sup)

    def all_superclasses(cls_uri: URIRef) -> set[URIRef]:
        visited: set[URIRef] = set()
        stack = list(subclass_edges.get(cls_uri, ()))
        while stack:
            cur = stack.pop()
            if cur not in visited:
                visited.add(cur)
                stack.extend(subclass_edges.get(cur, ()))
        return visited

    before = len(g)
    extra_types = []
    for ind, _, cls_uri in list(g.triples((None, RDF.type, None))):
        if (
            isinstance(ind, URIRef)
            and isinstance(cls_uri, URIRef)
            and str(cls_uri).startswith(BASE_IRI)
        ):
            for sup in all_superclasses(cls_uri):
                extra_types.append((ind, RDF.type, sup))
    for triple in extra_types:
        g.add(triple)
    return len(g) - before


def _materialize_cwa_post_reasoning(g: Graph) -> dict[str, int]:
    """
    Menjalankan pass SPARQL CONSTRUCT berbasis Closed-World Assumption (CWA) di atas
    graf hasil penalaran Pellet untuk menurunkan relasi *negation-as-failure*:
      - P1a: Ketidakcocokan spasial akibat peralatan yang tidak tersedia (T-02).
      - P1b: Propagasi substitusi kontekstual atas ketidakcocokan baru dari P1a (T-02).
      - P2:  Rekomendasi akhir aman setelah menyingkirkan kontraindikasi cedera (T-03).

    Output: Dictionary berisi jumlah tripel baru yang ditambahkan pada tiap sub-langkah.
    """
    cwa_stats: dict[str, int] = {}

    # P1a: Ketidaktersediaan alat -> isSpatiallyIncompatibleWith
    before = len(g)
    for triple in g.query(CWA_EQUIPMENT_INCOMPATIBILITY_QUERY):
        g.add(triple)
    cwa_stats["cwa_equipment_incompatibility_added"] = len(g) - before

    # P1b: Propagasi substitusi kontekstual untuk ketidakcocokan baru akibat alat
    before = len(g)
    for triple in g.query(CWA_SUBSTITUTE_PROPAGATION_QUERY):
        g.add(triple)
    cwa_stats["cwa_substitute_propagation_added"] = len(g) - before

    # P2: Kandidat mentah (OWA) dikurangi kontraindikasi cedera -> isRecommendedExerciseFor
    before = len(g)
    for triple in g.query(CWA_SAFE_RECOMMENDATION_QUERY):
        g.add(triple)
    cwa_stats["cwa_safe_recommendation_added"] = len(g) - before

    return cwa_stats


def run_rules_and_materialize():
    """
    Orkestrator penuh tahap penalaran:
      1. Mengekspor teks SWRL ke `casto_rules.swrl`.
      2. Membangun ontologi inti (`casto.owl`/`casto.ttl` jika belum ada).
      3. Menyuntikkan 22 klausa SWRL -> menyimpan `casto-with-rules.{owl,ttl}`.
      4. Menjalankan Pellet untuk penalaran OWA (OWL 2 DL + SWRL).
      5. Melakukan sanitasi blank-node, penutupan RDFS, dan pass CWA SPARQL.
      6. Mengekspor graf final `casto-inferred.{owl,ttl}` beserta metrik statistik.

    Output: Tuple `(world, onto, g_inferred, stats)`.
    """
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    export_swrl_text(SWRL_TEXT_PATH)

    world, onto = build_core_ontology()
    if not CORE_OWL_PATH.exists():
        export_ontology(world, onto, CORE_OWL_PATH, CORE_TTL_PATH)

    g_core = Graph()
    g_core.parse(str(CORE_OWL_PATH), format="xml")
    core_triples = len(g_core)

    # Suntikkan aturan SWRL dan ekspor casto-with-rules
    inject_swrl_rules(onto)
    onto.save(file=str(WITH_RULES_OWL_PATH), format="rdfxml")
    # Sisipkan owl:versionIRI sebagai rdf:resource pada RDF/XML bawaan Owlready2
    # agar casto-with-rules.owl dan casto-with-rules.ttl 100% setara secara graf (KNF-05).
    xml_text = WITH_RULES_OWL_PATH.read_text(encoding="utf-8")
    if "owl:versionIRI" not in xml_text:
        xml_text = xml_text.replace(
            "</owl:Ontology>",
            f'  <owl:versionIRI rdf:resource="{VERSION_IRI}"/>\n</owl:Ontology>',
            1,
        )
        WITH_RULES_OWL_PATH.write_text(xml_text, encoding="utf-8")
    g_rules_raw = Graph()
    g_rules_raw.parse(str(WITH_RULES_OWL_PATH), format="xml")
    g_rules = sanitize_blank_nodes(g_rules_raw)
    save_rdflib_graph(
        g_rules, WITH_RULES_OWL_PATH, WITH_RULES_TTL_PATH, keep_existing_owl=True
    )

    # Jalankan reasoner Pellet untuk materialisasi penuh OWL 2 DL + SWRL (OWA)
    t0 = time.perf_counter()
    sync_reasoner_pellet(
        world,
        infer_property_values=True,
        infer_data_property_values=True,
    )
    elapsed = time.perf_counter() - t0

    # Sanitasi blank-node dari graf world Owlready2 (mencegah rdf:nodeID numerik ilegal T-01)
    g_inferred = sanitize_blank_nodes(world.as_rdflib_graph())
    pellet_triples = len(g_inferred)

    # Materialisasikan penutupan subkelas RDFS serta relasi pascapenalaran CWA
    rdfs_added = _materialize_rdfs_subclass_closure(g_inferred)
    cwa_stats = _materialize_cwa_post_reasoning(g_inferred)

    # Ekspor graf termaterialisasi lengkap ke RDF/XML (.owl) dan Turtle (.ttl)
    save_rdflib_graph(g_inferred, INFERRED_OWL_PATH, INFERRED_TTL_PATH)

    inconsistent = list(world.inconsistent_classes())
    stats = {
        "pellet_elapsed_sec": round(elapsed, 3),
        "consistent": len(inconsistent) == 0,
        "unsatisfiable_classes": [c.name for c in inconsistent],
        "conceptual_swrl_rules": 14,
        "swrl_rule_clauses": len(SWRL_RULES),
        "cwa_post_reasoning_rules": 2,
        "core_triples": core_triples,
        "with_rules_triples": len(g_rules),
        "pellet_materialized_triples": pellet_triples,
        "rdfs_closure_triples_added": rdfs_added,
        **cwa_stats,
        "inferred_triples": len(g_inferred),
        "newly_inferred_triples": len(g_inferred) - len(g_rules),
    }
    return world, onto, g_inferred, stats


def main():
    """Menjalankan pipeline penalaran dan mencetak ringkasan sampel inferensi ke konsol."""
    world, onto, g_inferred, stats = run_rules_and_materialize()
    casto = Namespace(BASE_IRI)

    print(f"[OK] {ONTOLOGY_ACRONYM} SWRL rules generated -> {SWRL_TEXT_PATH}")
    print(f"[OK] {ONTOLOGY_ACRONYM} Pellet + CWA materialization completed:")
    for k, v in stats.items():
        print(f"     {k}: {v}")

    andi_rec = sorted(
        str(ex).split("#")[-1]
        for ex in g_inferred.objects(
            casto.Practitioner_Andi_KosRamadanMidday, casto.hasRecommendedExercise
        )
    )
    rina_cand = sorted(
        str(ex).split("#")[-1]
        for ex in g_inferred.objects(
            casto.Practitioner_Rina_GymKneeInjury, casto.hasCandidateExercise
        )
    )
    rina_rec = sorted(
        str(ex).split("#")[-1]
        for ex in g_inferred.objects(
            casto.Practitioner_Rina_GymKneeInjury, casto.hasRecommendedExercise
        )
    )
    kos_incompat = sorted(
        str(ex).split("#")[-1]
        for ex in g_inferred.subjects(
            casto.isSpatiallyIncompatibleWith, casto.Env_BoardingRoom_Minimal
        )
    )
    print(f"     CompactSpaceExercise ({len(onto.CompactSpaceExercise.instances())})")
    print(f"     FastingFriendlyExercise ({len(onto.FastingFriendlyExercise.instances())})")
    print(f"     MultiConstraintSafeExercise ({len(onto.MultiConstraintSafeExercise.instances())})")
    print(f"     Spatially incompatible w/ Env_BoardingRoom_Minimal ({len(kos_incompat)}): {kos_incompat}")
    print(f"     Rina raw candidates ({len(rina_cand)}) vs safe recommendations ({len(rina_rec)})")
    print(f"     Andi safe recommendations ({len(andi_rec)}): {andi_rec[:6]} ...")


if __name__ == "__main__":
    main()
