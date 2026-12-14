"""
Context-Aware Strength Training Ontology (CASTO) — Pembangun Inti OWL 2 DL
========================================================================
Membangun keseluruhan ontologi inti CASTO pada profil OWL 2 DL (SROIQ(D))
menggunakan Owlready2 dan RDFLib, mencakup:
  - TBox: 7 modul kelas ortogonal + 21 Defined Classes (`owl:equivalentClass`)
  - RBox: Object Properties (fungsional, invers, dan 3 Property Chains) +
          Datatype Properties + Disjointness Axioms (`AllDisjoint`)
  - ABox: Kosakata terkendali, anatomi, peralatan, 30 latihan kekuatan,
          konteks spasial & fisiologis, profil praktisi, resep FITT-VP,
          aksioma `AllDifferent`, serta pemetaan SKOS ke LiFT, OPE, PACO,
          EXMO, NCIt, UBERON, dan GO.

Keluaran (pada `src/ontology/artifacts/`):
  - `casto.owl` (serialisasi RDF/XML — kompatibel dengan HermiT & Protégé)
  - `casto.ttl` (serialisasi Turtle — sintaks W3C RDF yang ringkas dibaca)

Kaitan Pipeline:
  Berkas `casto.owl` hasil skrip ini sengaja dijaga murni OWL 2 DL tanpa klausa
  SWRL agar dapat diverifikasi secara penuh oleh reasoner HermiT. Klausa SWRL
  dan pass CWA disuntikkan secara terpisah oleh `rules/apply_rules.py`.

Metodologi: Ontology Development 101 (Noy & McGuinness, 2001)
Profil:     OWL 2 DL (SROIQ(D))
"""

import sys
from pathlib import Path
from owlready2 import (
    World,
    Thing,
    ObjectProperty,
    DataProperty,
    AnnotationProperty,
    FunctionalProperty,
    AllDisjoint,
    AllDifferent,
    ConstrainedDatatype,
    PropertyChain,
    locstr,
)
from rdflib import BNode, Graph, Namespace, URIRef
from rdflib.namespace import RDF, RDFS, OWL, XSD, SKOS, DCTERMS

# Pastikan direktori `src/ontology` masuk ke sys.path agar import `config` berhasil
# baik saat dijalankan langsung maupun lewat subprocess `run_all.py`.
_CURRENT_DIR = Path(__file__).resolve().parent
if str(_CURRENT_DIR) not in sys.path:
    sys.path.insert(0, str(_CURRENT_DIR))

from config import (
    ARTIFACTS_DIR,
    BASE_IRI,
    CORE_OWL_PATH,
    CORE_TTL_PATH,
    ONTO_IRI,
    ONTOLOGY_CREATED,
    ONTOLOGY_CREATOR,
    ONTOLOGY_LICENSE,
    ONTOLOGY_PREFIX,
    ONTOLOGY_TITLE_EN,
    ONTOLOGY_TITLE_ID,
    VERSION_IRI,
)


def bind_standard_prefixes(g: Graph) -> None:
    """
    Mengikat prefix namespace standar dan ontologi rujukan pada graf RDFLib
    agar hasil ekspor Turtle dan RDF/XML ringkas, konsisten, dan mudah dibaca.
    """
    g.bind(ONTOLOGY_PREFIX, Namespace(BASE_IRI))
    g.bind("owl", OWL)
    g.bind("rdf", RDF)
    g.bind("rdfs", RDFS)
    g.bind("xsd", XSD)
    g.bind("skos", SKOS)
    g.bind("dcterms", DCTERMS)
    g.bind("schema", Namespace("https://schema.org/"))
    g.bind("lift", Namespace("https://purl.archive.org/domain/lift/"))
    g.bind("ope", Namespace("http://www.semanticweb.org/ontologies/2013/2/OPE.owl#"))
    g.bind(
        "paco",
        Namespace(
            "http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#"
        ),
    )
    g.bind("obo", Namespace("http://purl.obolibrary.org/obo/"))
    g.bind("ncit", Namespace("http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#"))


def sanitize_blank_nodes(source_graph: Graph) -> Graph:
    """
    Menyalin seluruh tripel ke graf RDFLib baru sambil memetakan ulang setiap
    Blank Node menjadi objek `BNode()` baru milik RDFLib.

    Alasan Teknis (T-01):
      Owlready2 memaparkan `storid` integer internal SQLite sebagai pengenal
      BNode (mis. `BNode("85")`). Saat diserialisasikan ke RDF/XML, nilai
      `rdf:nodeID` yang diawali angka melanggar aturan XML NCName sehingga
      ditolak oleh parser ketat (RDFLib, Protégé, OWL API). Pengenal BNode
      baru dari RDFLib selalu diawali huruf ASCII ('N...'), sehingga menjamin
      XML NCName valid sekaligus menjaga isomorfisme graf tetap utuh.

    Input:  source_graph (graf RDFLib mentah, misalnya dari world Owlready2).
    Output: clean_graph (graf RDFLib baru bebas nodeID numerik).
    """
    clean_graph = Graph()
    bnode_map: dict[BNode, BNode] = {}

    def _remap(node):
        if isinstance(node, BNode):
            if node not in bnode_map:
                bnode_map[node] = BNode()
            return bnode_map[node]
        return node

    for s, p, o in source_graph:
        clean_graph.add((_remap(s), _remap(p), _remap(o)))
    return clean_graph


def annotate(entity, label_en: str, label_id: str, desc_id: str, alt_labels=None):
    """
    Menambahkan anotasi dwibahasa wajib pada entitas skema maupun individu ABox:
    `rdfs:label` (@en, @id), `skos:prefLabel` (@en, @id), `rdfs:comment` (@id),
    `schema:description` (@id), serta `skos:altLabel` opsional (@en).

    Alasan: Menjamin 0 pitfall OOPS! P08 (missing annotations) sekaligus
    kepatuhan KNF-04 (dokumentasi dwibahasa Inggris–Indonesia).
    """
    entity.label.append(locstr(label_en, lang="en"))
    entity.label.append(locstr(label_id, lang="id"))
    entity.prefLabel.append(locstr(label_en, lang="en"))
    entity.prefLabel.append(locstr(label_id, lang="id"))
    entity.comment.append(locstr(desc_id, lang="id"))
    entity.description.append(locstr(desc_id, lang="id"))
    if alt_labels:
        for alt in alt_labels:
            entity.altLabel.append(locstr(alt, lang="en"))


def build_core_ontology():
    """
    Membangun ontologi inti CASTO OWL 2 DL di dalam `World` Owlready2 terisolasi.

    Proses Utama:
      1. Mendeklarasikan AnnotationProperties eksternal (SKOS, Schema.org, DCTERMS).
      2. Mendefinisikan TBox (7 modul kelas ortogonal) dan RBox (Object/Data
         Properties, invers, dan 3 OWL 2 Property Chains).
      3. Menetapkan aksioma `AllDisjoint` pada kelas dan peran otot.
      4. Mendefinisikan 21 Defined Classes (`owl:equivalentClass`) termasuk
         batasan *XSD datatype facets* (`ConstrainedDatatype`).
      5. Mengisi ABox (kosakata terkendali, anatomi, peralatan, 30 latihan
         sebagai `ExerciseType`, konteks, praktisi, dan resep FITT-VP).
      6. Menutup seluruh himpunan individu dengan `AllDifferent` (mengatasi
         ketiadaan Unique Name Assumption / No-UNA di OWL).

    Output: Tuple `(world, onto)` siap dinalar oleh HermiT atau diekspor.
    """
    world = World()
    onto = world.get_ontology(BASE_IRI)

    # Namespace anotasi eksternal untuk interoperabilitas & metadata FAIR (tanpa owl:imports)
    skos_ns = world.get_ontology("http://www.w3.org/2004/02/skos/core#")
    schema_ns = world.get_ontology("https://schema.org/")
    dcterms_ns = world.get_ontology("http://purl.org/dc/terms/")

    with skos_ns:
        class prefLabel(AnnotationProperty):
            pass

        class altLabel(AnnotationProperty):
            pass

        class exactMatch(AnnotationProperty):
            pass

        class closeMatch(AnnotationProperty):
            pass

        class broadMatch(AnnotationProperty):
            pass

    with schema_ns:
        class description(AnnotationProperty):
            pass

    with dcterms_ns:
        class title(AnnotationProperty):
            pass

        class creator(AnnotationProperty):
            pass

        class license(AnnotationProperty):
            pass

        class created(AnnotationProperty):
            pass

        class bibliographicCitation(AnnotationProperty):
            pass

    with onto:
        # Metadata tingkat ontologi (bersumber tunggal dari config.py)
        onto.metadata.title.append(locstr(ONTOLOGY_TITLE_EN, lang="en"))
        onto.metadata.title.append(locstr(ONTOLOGY_TITLE_ID, lang="id"))
        onto.metadata.comment.append(
            locstr(
                "Ontologi OWL 2 DL domain latihan kekuatan yang dirancang secara umum "
                "dengan lapisan konteks modular (spasial-akustik-peralatan dan fisiologis-temporal) "
                "untuk mendukung penalaran adaptif pada kondisi normal maupun lingkungan terbatas "
                "(seperti kamar indekos) dan kondisi puasa kering (seperti siang hari bulan Ramadan).",
                lang="id",
            )
        )
        onto.metadata.creator.append(ONTOLOGY_CREATOR)
        onto.metadata.license.append(ONTOLOGY_LICENSE)
        onto.metadata.created.append(ONTOLOGY_CREATED)

        # =====================================================================
        # 1. TBOX — HIERARKI KELAS (7 Modul Tingkat Atas yang Ortogonal)
        #    Prinsip Separation of Concerns (KNF-01): konteks dimodelkan sebagai
        #    modul terpisah (Modul E), bukan dilekatkan ke kelas latihan spesifik
        #    seperti "KamarKos" atau "Ramadan".
        # =====================================================================

        # --- Modul A: Domain Latihan Kekuatan ---
        class ExerciseType(Thing):
            pass

        class StrengthExercise(ExerciseType):
            pass

        # Subkelas terdefinisi dari StrengthExercise (diklasifikasikan otomatis oleh DL reasoner)
        class BodyweightStrengthExercise(StrengthExercise):
            pass

        # Dinamai ulang dari WeightedStrengthExercise (T-09) agar akurat mencakup
        # baik beban eksternal maupun alat bantu berat badan tanpa beban (mis. kursi elevasi).
        class EquipmentAssistedStrengthExercise(StrengthExercise):
            pass

        class CompoundStrengthExercise(StrengthExercise):
            pass

        class IsolationStrengthExercise(StrengthExercise):
            pass

        class IsotonicStrengthExercise(StrengthExercise):
            pass

        class IsometricStrengthExercise(StrengthExercise):
            pass

        class CompactSpaceExercise(StrengthExercise):
            pass

        class HighImpactOrNoisyExercise(StrengthExercise):
            pass

        class FastingFriendlyExercise(StrengthExercise):
            pass

        class HighHydrationRiskExercise(StrengthExercise):
            pass

        class MultiConstraintSafeExercise(StrengthExercise):
            pass

        # --- Modul B: Struktur Anatomi Muskuloskeletal ---
        class AnatomicalStructure(Thing):
            pass

        class BodyRegion(AnatomicalStructure):
            pass

        class MuscleGroup(AnatomicalStructure):
            pass

        class AnatomicalJoint(AnatomicalStructure):
            pass

        # --- Modul C: Taksonomi Peralatan & Portabilitas ---
        class ExerciseEquipment(Thing):
            pass

        class NoEquipment(ExerciseEquipment):
            pass

        class PortableEquipment(ExerciseEquipment):
            pass

        class BodyweightSupportGear(PortableEquipment):
            pass

        class ElasticResistanceEquipment(PortableEquipment):
            pass

        class CompactFreeWeight(PortableEquipment):
            pass

        class HeavyOrStationaryEquipment(ExerciseEquipment):
            pass

        class BarbellSystemEquipment(HeavyOrStationaryEquipment):
            pass

        class StationaryMachineEquipment(HeavyOrStationaryEquipment):
            pass

        # --- Modul D: Atribut Biomekanika & Kualitatif ---
        class BiomechanicalAttribute(Thing):
            pass

        class MovementPattern(BiomechanicalAttribute):
            pass

        class MuscleActionType(BiomechanicalAttribute):
            pass

        class MovementComplexity(BiomechanicalAttribute):
            pass

        class ExerciseModality(BiomechanicalAttribute):
            pass

        class DifficultyLevel(BiomechanicalAttribute):
            pass

        class SeverityOrIntensityLevel(BiomechanicalAttribute):
            pass

        class TrainingGoal(BiomechanicalAttribute):
            pass

        class HealthOutcome(BiomechanicalAttribute):
            pass

        class StrengthTrainingOutcome(HealthOutcome):
            pass

        # --- Modul E: Lapisan Konteks Umum (Spasial + Fisiologis + Gabungan) ---
        class TrainingContextEntity(Thing):
            pass

        class SpatialEnvironmentContext(TrainingContextEntity):
            pass

        class IndoorEnvironment(SpatialEnvironmentContext):
            pass

        class ConstrainedIndoorEnvironment(IndoorEnvironment):
            pass

        class SpaciousIndoorEnvironment(IndoorEnvironment):
            pass

        class OutdoorEnvironment(SpatialEnvironmentContext):
            pass

        class PhysiologicalTemporalContext(TrainingContextEntity):
            pass

        class FedPhysiologicalContext(PhysiologicalTemporalContext):
            pass

        class FastingPhysiologicalContext(PhysiologicalTemporalContext):
            pass

        class DryFastingDaytimeContext(FastingPhysiologicalContext):
            pass

        class HydratedFastingContext(FastingPhysiologicalContext):
            pass

        class TrainingContext(TrainingContextEntity):
            pass

        class HighSpatialConstraintContext(TrainingContext):
            pass

        class HighPhysiologicalConstraintContext(TrainingContext):
            pass

        class DualConstraintTrainingContext(TrainingContext):
            pass

        class AdaptationStrategy(TrainingContextEntity):
            pass

        # --- Modul F: Profil Praktisi & Keselamatan Klinis ---
        class PractitionerEntity(Thing):
            pass

        class Practitioner(PractitionerEntity):
            pass

        class InjuryCondition(PractitionerEntity):
            pass

        # --- Modul G: Program Latihan & Peresepan FITT-VP ---
        class TrainingProgramEntity(Thing):
            pass

        class TrainingProgram(TrainingProgramEntity):
            pass

        class TrainingSession(TrainingProgramEntity):
            pass

        class ExercisePrescription(TrainingProgramEntity):
            pass

        # =====================================================================
        # 2. RBOX — OBJECT PROPERTIES, KARAKTERISTIK, INVERS, & PROPERTY CHAINS
        #    Catatan Profil OWL 2 DL: properti yang memiliki PropertyChain tidak
        #    dideklarasikan Functional atau Disjoint (menjaga sifat *non-simple*
        #    property agar tetap decidable dalam SROIQ(D)).
        # =====================================================================

        # --- Relasi Biomekanika & Anatomi ---
        class targetsMuscle(ObjectProperty):
            domain = [ExerciseType]
            range = [MuscleGroup]

        class targetsPrimaryMuscle(targetsMuscle):
            domain = [ExerciseType]
            range = [MuscleGroup]

        class targetsSynergistMuscle(targetsMuscle):
            domain = [ExerciseType]
            range = [MuscleGroup]

        class targetsAntagonistMuscle(targetsMuscle):
            domain = [ExerciseType]
            range = [MuscleGroup]

        class isTargetedByExercise(ObjectProperty):
            domain = [MuscleGroup]
            range = [ExerciseType]
            inverse_property = targetsMuscle

        class isPartOfBodyRegion(ObjectProperty, FunctionalProperty):
            domain = [MuscleGroup]
            range = [BodyRegion]

        class hasMuscleMember(ObjectProperty):
            domain = [BodyRegion]
            range = [MuscleGroup]
            inverse_property = isPartOfBodyRegion

        class targetsBodyRegion(ObjectProperty):
            domain = [ExerciseType]
            range = [BodyRegion]

        # OWL 2 DL Property Chain 1:
        # targetsPrimaryMuscle o isPartOfBodyRegion -> targetsBodyRegion
        # (Menurunkan regio tubuh latihan secara deduktif dari otot primernya)
        targetsBodyRegion.property_chain.append(
            PropertyChain([targetsPrimaryMuscle, isPartOfBodyRegion])
        )

        class placesHighStressOnJoint(ObjectProperty):
            domain = [ExerciseType]
            range = [AnatomicalJoint]

        class isStressedByExercise(ObjectProperty):
            domain = [AnatomicalJoint]
            range = [ExerciseType]
            inverse_property = placesHighStressOnJoint

        class hasMovementPattern(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [MovementPattern]

        class hasMuscleAction(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [MuscleActionType]

        class hasMovementComplexity(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [MovementComplexity]

        class hasModality(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [ExerciseModality]

        class hasDifficultyLevel(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [DifficultyLevel]

        class hasImpactLevel(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [SeverityOrIntensityLevel]

        class hasNoiseLevel(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [SeverityOrIntensityLevel]

        class hasMetabolicDemand(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [SeverityOrIntensityLevel]

        class hasHydrationRisk(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [SeverityOrIntensityLevel]

        class requiresPrimaryEquipment(ObjectProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [ExerciseEquipment]

        class isPrimaryEquipmentFor(ObjectProperty):
            domain = [ExerciseEquipment]
            range = [ExerciseType]
            inverse_property = requiresPrimaryEquipment

        class supportsTrainingGoal(ObjectProperty):
            domain = [ExerciseType]
            range = [TrainingGoal]

        class hasIntendedOutcome(ObjectProperty):
            domain = [ExerciseType]
            range = [HealthOutcome]

        # --- Relasi Konteks & Lingkungan Latihan ---
        class hasAvailableEquipment(ObjectProperty):
            domain = [SpatialEnvironmentContext]
            range = [ExerciseEquipment]

        class hasSpatialContext(ObjectProperty, FunctionalProperty):
            domain = [TrainingContext]
            range = [SpatialEnvironmentContext]

        class hasPhysiologicalContext(ObjectProperty, FunctionalProperty):
            domain = [TrainingContext]
            range = [PhysiologicalTemporalContext]

        class recommendsAdaptation(ObjectProperty):
            domain = [TrainingContext]
            range = [AdaptationStrategy]

        # --- Relasi Kompatibilitas & Substitusi Deduktif (diturunkan lewat SWRL & CWA) ---
        class satisfiesSpatialDimensionsOf(ObjectProperty):
            domain = [ExerciseType]
            range = [SpatialEnvironmentContext]

        class satisfiesEquipmentOf(ObjectProperty):
            domain = [ExerciseType]
            range = [SpatialEnvironmentContext]

        class satisfiesAcousticImpactOf(ObjectProperty):
            domain = [ExerciseType]
            range = [SpatialEnvironmentContext]

        class isSpatiallyCompatibleWith(ObjectProperty):
            domain = [ExerciseType]
            range = [SpatialEnvironmentContext]

        class isSpatiallyIncompatibleWith(ObjectProperty):
            domain = [ExerciseType]
            range = [SpatialEnvironmentContext]

        class isPhysiologicallyCompatibleWith(ObjectProperty):
            domain = [ExerciseType]
            range = [PhysiologicalTemporalContext]

        class isPhysiologicallyContraindicatedIn(ObjectProperty):
            domain = [ExerciseType]
            range = [PhysiologicalTemporalContext]

        class isSuitableForContext(ObjectProperty):
            domain = [ExerciseType]
            range = [TrainingContext]

        class hasSuitableExercise(ObjectProperty):
            domain = [TrainingContext]
            range = [ExerciseType]
            inverse_property = isSuitableForContext

        class hasContextualSubstitute(ObjectProperty):
            domain = [ExerciseType]
            range = [ExerciseType]

        class isContextualSubstituteFor(ObjectProperty):
            domain = [ExerciseType]
            range = [ExerciseType]
            inverse_property = hasContextualSubstitute

        # --- Relasi Praktisi & Keselamatan Cedera ---
        class hasExperienceLevel(ObjectProperty, FunctionalProperty):
            domain = [Practitioner]
            range = [DifficultyLevel]

        class hasTrainingGoal(ObjectProperty):
            domain = [Practitioner]
            range = [TrainingGoal]

        class hasInjuryCondition(ObjectProperty):
            domain = [Practitioner]
            range = [InjuryCondition]

        class affectsAnatomicalJoint(ObjectProperty):
            domain = [InjuryCondition]
            range = [AnatomicalJoint]

        class operatesInContext(ObjectProperty, FunctionalProperty):
            domain = [Practitioner]
            range = [TrainingContext]

        class isSkillAppropriateFor(ObjectProperty):
            domain = [ExerciseType]
            range = [Practitioner]

        class isContraindicatedForPractitioner(ObjectProperty):
            domain = [ExerciseType]
            range = [Practitioner]

        class hasContraindicatedExercise(ObjectProperty):
            domain = [Practitioner]
            range = [ExerciseType]
            inverse_property = isContraindicatedForPractitioner

        # OWL 2 DL Property Chain 2:
        # hasInjuryCondition o affectsAnatomicalJoint o isStressedByExercise -> hasContraindicatedExercise
        # (Menghubungkan cedera praktisi ke latihan berbeban sendi tinggi secara otomatis)
        hasContraindicatedExercise.property_chain.append(
            PropertyChain(
                [hasInjuryCondition, affectsAnatomicalJoint, isStressedByExercise]
            )
        )

        class isCandidateExerciseFor(ObjectProperty):
            domain = [ExerciseType]
            range = [Practitioner]

        class hasCandidateExercise(ObjectProperty):
            domain = [Practitioner]
            range = [ExerciseType]
            inverse_property = isCandidateExerciseFor

        # Rekomendasi aman tersaring (T-03): dimaterialisasikan pascapenalaran via
        # kueri CWA SPARQL CONSTRUCT (kandidat mentah dikurangi kontraindikasi cedera).
        class isRecommendedExerciseFor(ObjectProperty):
            domain = [ExerciseType]
            range = [Practitioner]

        class hasRecommendedExercise(ObjectProperty):
            domain = [Practitioner]
            range = [ExerciseType]
            inverse_property = isRecommendedExerciseFor

        # --- Relasi Program & Peresepan FITT-VP ---
        class hasTrainingSession(ObjectProperty):
            domain = [TrainingProgram]
            range = [TrainingSession]

        class isSessionOfProgram(ObjectProperty):
            domain = [TrainingSession]
            range = [TrainingProgram]
            inverse_property = hasTrainingSession

        class hasPrescribedExercise(ObjectProperty):
            domain = [TrainingSession]
            range = [ExercisePrescription]

        class prescribesExerciseType(ObjectProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [ExerciseType]

        class designedForContext(ObjectProperty, FunctionalProperty):
            domain = [TrainingSession]
            range = [TrainingContext]

        class sessionContainsExerciseType(ObjectProperty):
            domain = [TrainingSession]
            range = [ExerciseType]

        # OWL 2 DL Property Chain 3:
        # hasPrescribedExercise o prescribesExerciseType -> sessionContainsExerciseType
        # (Mengagregasi jenis latihan apa saja yang ada di dalam suatu sesi)
        sessionContainsExerciseType.property_chain.append(
            PropertyChain([hasPrescribedExercise, prescribesExerciseType])
        )

        # =====================================================================
        # 3. RBOX — DATATYPE PROPERTIES (Faset Kuantitatif & Parameter FITT-VP)
        # =====================================================================

        class requiredFloorAreaSqm(DataProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [float]

        class requiredCeilingClearanceM(DataProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [float]

        class defaultRPE(DataProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [float]

        class requiresNoExternalEquipment(DataProperty, FunctionalProperty):
            domain = [ExerciseType]
            range = [bool]

        class usableFloorAreaSqm(DataProperty, FunctionalProperty):
            domain = [SpatialEnvironmentContext]
            range = [float]

        class ceilingHeightM(DataProperty, FunctionalProperty):
            domain = [SpatialEnvironmentContext]
            range = [float]

        class maxAllowedNoiseRank(DataProperty, FunctionalProperty):
            domain = [SpatialEnvironmentContext]
            range = [int]

        class maxAllowedImpactRank(DataProperty, FunctionalProperty):
            domain = [SpatialEnvironmentContext]
            range = [int]

        class isFastingState(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [bool]

        class allowsFluidIntake(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [bool]

        class fastingDurationHours(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [float]

        class hoursUntilRehydration(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [float]

        class recommendedMaxRPE(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [float]

        class maxAllowedHydrationRiskRank(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [int]

        class recommendedMaxSessionDurationMin(DataProperty, FunctionalProperty):
            domain = [PhysiologicalTemporalContext]
            range = [int]

        class hasSeverityRank(DataProperty, FunctionalProperty):
            domain = [SeverityOrIntensityLevel]
            range = [int]

        class hasLevelRank(DataProperty, FunctionalProperty):
            domain = [DifficultyLevel]
            range = [int]

        class prescribedSets(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [int]

        class prescribedRepsMin(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [int]

        class prescribedRepsMax(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [int]

        class prescribedTargetRPE(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [float]

        class prescribedRestSec(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [int]

        class prescribedTempo(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [str]

        # Durasi tahan khusus (detik) untuk resep latihan isometrik (T-08)
        class prescribedHoldDurationSec(DataProperty, FunctionalProperty):
            domain = [ExercisePrescription]
            range = [int]

        class hasSessionDurationMin(DataProperty, FunctionalProperty):
            domain = [TrainingSession]
            range = [int]

        class hasWeeklyFrequency(DataProperty, FunctionalProperty):
            domain = [TrainingProgram]
            range = [int]

        # =====================================================================
        # 4. AKSIOMA DISJOIN (Mutual Exclusion untuk Ketegasan Logika & Non-Vacuity)
        #    Di bawah Open-World Assumption (OWA), dua kelas tidak otomatis
        #    saling lepas kecuali dinyatakan secara eksplisit lewat AllDisjoint.
        # =====================================================================
        AllDisjoint(
            [
                ExerciseType,
                AnatomicalStructure,
                ExerciseEquipment,
                BiomechanicalAttribute,
                TrainingContextEntity,
                PractitionerEntity,
                TrainingProgramEntity,
            ]
        )
        AllDisjoint([BodyRegion, MuscleGroup, AnatomicalJoint])
        AllDisjoint([NoEquipment, PortableEquipment, HeavyOrStationaryEquipment])
        AllDisjoint(
            [BodyweightSupportGear, ElasticResistanceEquipment, CompactFreeWeight]
        )
        AllDisjoint([BarbellSystemEquipment, StationaryMachineEquipment])
        AllDisjoint(
            [
                MovementPattern,
                MuscleActionType,
                MovementComplexity,
                ExerciseModality,
                DifficultyLevel,
                SeverityOrIntensityLevel,
                TrainingGoal,
                HealthOutcome,
            ]
        )
        AllDisjoint(
            [
                SpatialEnvironmentContext,
                PhysiologicalTemporalContext,
                TrainingContext,
                AdaptationStrategy,
            ]
        )
        AllDisjoint([IndoorEnvironment, OutdoorEnvironment])
        AllDisjoint([ConstrainedIndoorEnvironment, SpaciousIndoorEnvironment])
        AllDisjoint([FedPhysiologicalContext, FastingPhysiologicalContext])
        AllDisjoint([DryFastingDaytimeContext, HydratedFastingContext])
        AllDisjoint([Practitioner, InjuryCondition])
        AllDisjoint([TrainingProgram, TrainingSession, ExercisePrescription])
        AllDisjoint([BodyweightStrengthExercise, EquipmentAssistedStrengthExercise])
        AllDisjoint([CompoundStrengthExercise, IsolationStrengthExercise])
        AllDisjoint([IsotonicStrengthExercise, IsometricStrengthExercise])

        # Memastikan satu peran otot fungsional tunggal per pasangan (Latihan, Otot) (T-07)
        AllDisjoint(
            [targetsPrimaryMuscle, targetsSynergistMuscle, targetsAntagonistMuscle]
        )

        # =====================================================================
        # 5. INDIVIDU KOSAKATA TERKENDALI (Atribut Biomekanika & Luaran)
        # =====================================================================
        # Skala ordinal tingkat keparahan / intensitas (1=Rendah .. 3=Tinggi)
        Level_Low = SeverityOrIntensityLevel("Level_Low")
        Level_Low.hasSeverityRank = 1
        annotate(Level_Low, "Low Level", "Tingkat Rendah", "Tingkat rendah (peringkat ordinal 1) untuk kebisingan, benturan, beban metabolik, atau risiko dehidrasi.")

        Level_Moderate = SeverityOrIntensityLevel("Level_Moderate")
        Level_Moderate.hasSeverityRank = 2
        annotate(Level_Moderate, "Moderate Level", "Tingkat Sedang", "Tingkat sedang (peringkat ordinal 2) untuk kebisingan, benturan, beban metabolik, atau risiko dehidrasi.")

        Level_High = SeverityOrIntensityLevel("Level_High")
        Level_High.hasSeverityRank = 3
        annotate(Level_High, "High Level", "Tingkat Tinggi", "Tingkat tinggi (peringkat ordinal 3) untuk kebisingan, benturan, beban metabolik, atau risiko dehidrasi.")

        # Skala ordinal tingkat kesulitan latihan / pengalaman praktisi (1..3)
        Difficulty_Beginner = DifficultyLevel("Difficulty_Beginner")
        Difficulty_Beginner.hasLevelRank = 1
        annotate(Difficulty_Beginner, "Beginner", "Pemula", "Tingkat kemahiran atau kesulitan dasar (peringkat 1).")

        Difficulty_Intermediate = DifficultyLevel("Difficulty_Intermediate")
        Difficulty_Intermediate.hasLevelRank = 2
        annotate(Difficulty_Intermediate, "Intermediate", "Menengah", "Tingkat kemahiran atau kesulitan menengah (peringkat 2).")

        Difficulty_Advanced = DifficultyLevel("Difficulty_Advanced")
        Difficulty_Advanced.hasLevelRank = 3
        annotate(Difficulty_Advanced, "Advanced", "Lanjut", "Tingkat kemahiran atau kesulitan lanjut (peringkat 3).")

        # Tipe kontraksi otot (diselaraskan dengan OPE & LiFT)
        MuscleAction_Isotonic = MuscleActionType("MuscleAction_Isotonic")
        annotate(MuscleAction_Isotonic, "Isotonic Contraction", "Kontraksi Isotonik", "Kontraksi otot dinamis melibatkan fase konsentrik dan eksentrik.")
        MuscleAction_Isotonic.closeMatch.append("http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Isotonic_Exercise")

        MuscleAction_Isometric = MuscleActionType("MuscleAction_Isometric")
        annotate(MuscleAction_Isometric, "Isometric Contraction", "Kontraksi Isometrik", "Kontraksi otot statis menghasilkan tegangan tanpa perubahan panjang otot atau sudut sendi.")
        MuscleAction_Isometric.closeMatch.append("http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Isometric_Exercise")
        MuscleAction_Isometric.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000153")

        MuscleAction_Isokinetic = MuscleActionType("MuscleAction_Isokinetic")
        annotate(MuscleAction_Isokinetic, "Isokinetic Contraction", "Kontraksi Isokinetik", "Kontraksi otot pada kecepatan angular konstan menggunakan peralatan khusus.")
        MuscleAction_Isokinetic.closeMatch.append("http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Isokinetic_Exercise")

        # Kompleksitas sendi gerakan (multi-sendi vs. sendi tunggal)
        Complexity_MultiJoint = MovementComplexity("Complexity_MultiJoint")
        annotate(Complexity_MultiJoint, "Compound (Multi-Joint)", "Kompon (Multi-Sendi)", "Gerakan melibatkan dua atau lebih sendi utama secara simultan.")

        Complexity_SingleJoint = MovementComplexity("Complexity_SingleJoint")
        annotate(Complexity_SingleJoint, "Isolation (Single-Joint)", "Isolasi (Sendi Tunggal)", "Gerakan memfokuskan resistensi pada satu sendi utama.")

        # Modalitas pelaksanaan latihan kekuatan
        Modality_Bodyweight = ExerciseModality("Modality_Bodyweight")
        annotate(Modality_Bodyweight, "Bodyweight Modality", "Modalitas Berat Badan", "Latihan resistensi menggunakan bobot tubuh sendiri sebagai beban utama.")
        Modality_Bodyweight.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000207")

        Modality_ResistanceBand = ExerciseModality("Modality_ResistanceBand")
        annotate(Modality_ResistanceBand, "Elastic Resistance Modality", "Modalitas Pita Resistensi Elastis", "Latihan resistensi menggunakan pita elastis dengan profil tegangan progresif.")

        Modality_FreeWeight = ExerciseModality("Modality_FreeWeight")
        annotate(Modality_FreeWeight, "Free Weight Modality", "Modalitas Beban Bebas", "Latihan resistensi menggunakan dumbbell, kettlebell, atau barbel.")

        Modality_Machine = ExerciseModality("Modality_Machine")
        annotate(Modality_Machine, "Machine Modality", "Modalitas Mesin Stasioner", "Latihan resistensi dengan lintasan gerak terpandu pada mesin gym.")

        Modality_Plyometric = ExerciseModality("Modality_Plyometric")
        annotate(Modality_Plyometric, "Plyometric Modality", "Modalitas Pliometrik", "Latihan daya ledak memanfaatkan siklus regang-pendek (stretch-shortening cycle).")

        # 10 Pola gerak fundamental latihan kekuatan
        patterns_spec = [
            ("Pattern_HorizontalPush", "Horizontal Push", "Dorongan Horizontal", "Pola gerak mendorong beban menjauhi torso pada bidang transversal."),
            ("Pattern_VerticalPush", "Vertical Push", "Dorongan Vertikal", "Pola gerak mendorong beban ke arah atas kepala pada bidang frontal/sagital."),
            ("Pattern_HorizontalPull", "Horizontal Pull", "Tarikan Horizontal", "Pola gerak menarik beban mendekati torso pada bidang transversal."),
            ("Pattern_VerticalPull", "Vertical Pull", "Tarikan Vertikal", "Pola gerak menarik tubuh ke atas atau menarik beban ke bawah dari atas kepala."),
            ("Pattern_SquatKneeDominant", "Squat / Knee-Dominant", "Squat / Dominan Lutut", "Pola gerak fleksi-ekstensi lutut dan pinggul bilateral."),
            ("Pattern_HipHinge", "Hip Hinge", "Engsel Pinggul (Hip Hinge)", "Pola gerak fleksi-ekstensi dominan sendi pinggul untuk rantai posterior."),
            ("Pattern_UnilateralLunge", "Unilateral Lunge", "Lunge / Unilateral Tungkai", "Pola gerak dominan satu tungkai pada bidang sagital."),
            ("Pattern_CoreStability", "Core Stability", "Stabilitas Inti (Core)", "Pola gerak anti-ekstensi, anti-rotasi, dan stabilisasi lumbopelvik."),
            ("Pattern_ArmIsolation", "Arm Isolation", "Isolasi Lengan", "Pola gerak sendi tunggal untuk otot fleksor atau ekstensor lengan."),
            ("Pattern_ExplosivePlyometric", "Explosive Plyometric", "Pliometrik Eksplosif", "Pola gerak lompatan/akselerasi eksplosif berkecepatan tinggi."),
        ]
        patterns = {}
        for pid, en, id_, desc in patterns_spec:
            p = MovementPattern(pid)
            annotate(p, en, id_, desc)
            patterns[pid] = p

        # Tujuan latihan praktisi
        goals_spec = [
            ("Goal_MaximalStrength", "Maximal Strength", "Kekuatan Maksimal", "Peningkatan gaya kontraktil puncak (1RM) dan efisiensi rekrutmen unit motorik."),
            ("Goal_MuscleHypertrophy", "Muscle Hypertrophy", "Hipertrofi Otot", "Peningkatan luas penampang lintang serabut otot melalui tegangan mekanis dan volume."),
            ("Goal_MuscularEndurance", "Muscular Endurance", "Daya Tahan Otot", "Kemampuan otot mempertahankan kontraksi submaksimal berulang."),
            ("Goal_ExplosivePower", "Explosive Power", "Daya Ledak Otot", "Peningkatan laju produksi gaya (Rate of Force Development)."),
            ("Goal_StrengthMaintenance", "Strength Maintenance", "Pemeliharaan Kekuatan", "Mempertahankan massa otot dan kekuatan selama fase keterbatasan energi/waktu (mis. puasa atau perjalanan)."),
        ]
        goals = {}
        for gid, en, id_, desc in goals_spec:
            g = TrainingGoal(gid)
            annotate(g, en, id_, desc)
            goals[gid] = g

        # Luaran kesehatan / adaptasi kekuatan (diselaraskan dengan PACO, OPE, EXMO, GO)
        Outcome_IncreasedMuscleStrength = StrengthTrainingOutcome("Outcome_IncreasedMuscleStrength")
        annotate(Outcome_IncreasedMuscleStrength, "Increased Muscle Strength", "Peningkatan Kekuatan Otot", "Adaptasi neuromuskular yang meningkatkan kapasitas gaya otot.")
        Outcome_IncreasedMuscleStrength.exactMatch.append("http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Increased_muscle_strength")
        Outcome_IncreasedMuscleStrength.closeMatch.append("http://www.semanticweb.org/ontologies/2013/2/OPE.owl#StrengthFitnessHealthOutcome")
        Outcome_IncreasedMuscleStrength.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000088")

        Outcome_MuscleHypertrophy = StrengthTrainingOutcome("Outcome_MuscleHypertrophy")
        annotate(Outcome_MuscleHypertrophy, "Muscle Hypertrophy", "Hipertrofi Otot", "Pertumbuhan ukuran sel otot rangka akibat stimulus latihan resistensi.")
        Outcome_MuscleHypertrophy.exactMatch.append("http://purl.obolibrary.org/obo/GO_0014896")

        Outcome_IncreasedBoneDensity = StrengthTrainingOutcome("Outcome_IncreasedBoneDensity")
        annotate(Outcome_IncreasedBoneDensity, "Increased Bone Strength", "Peningkatan Kepadatan Tulang", "Adaptasi osteogenik dari pembebanan mekanis latihan kekuatan.")
        Outcome_IncreasedBoneDensity.exactMatch.append("http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Increased_bone_strength")
        Outcome_IncreasedBoneDensity.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000384")

        Outcome_CoreStabilityEnhancement = StrengthTrainingOutcome("Outcome_CoreStabilityEnhancement")
        annotate(Outcome_CoreStabilityEnhancement, "Core Stability Enhancement", "Peningkatan Stabilitas Inti", "Peningkatan kekakuan dan kontrol batang tubuh melindungi tulang belakang.")

        # =====================================================================
        # 6. DEFINED CLASSES OWL 2 DL (Aksioma `owl:equivalentClass`)
        #    Menyatakan syarat perlu & cukup sehingga HermiT maupun Pellet
        #    dapat mengklasifikasikan individu secara otomatis tanpa asersi manual.
        # =====================================================================
        StrengthExercise.equivalent_to = [
            ExerciseType & hasIntendedOutcome.some(StrengthTrainingOutcome)
        ]
        BodyweightStrengthExercise.equivalent_to = [
            StrengthExercise & requiresNoExternalEquipment.value(True)
        ]
        EquipmentAssistedStrengthExercise.equivalent_to = [
            StrengthExercise & requiresNoExternalEquipment.value(False)
        ]
        CompoundStrengthExercise.equivalent_to = [
            StrengthExercise & hasMovementComplexity.value(Complexity_MultiJoint)
        ]
        IsolationStrengthExercise.equivalent_to = [
            StrengthExercise & hasMovementComplexity.value(Complexity_SingleJoint)
        ]
        IsotonicStrengthExercise.equivalent_to = [
            StrengthExercise & hasMuscleAction.value(MuscleAction_Isotonic)
        ]
        IsometricStrengthExercise.equivalent_to = [
            StrengthExercise & hasMuscleAction.value(MuscleAction_Isometric)
        ]
        CompactSpaceExercise.equivalent_to = [
            StrengthExercise
            & requiredFloorAreaSqm.some(ConstrainedDatatype(float, max_inclusive=2.5))
            & requiredCeilingClearanceM.some(ConstrainedDatatype(float, max_inclusive=2.2))
            & hasImpactLevel.value(Level_Low)
            & hasNoiseLevel.value(Level_Low)
        ]
        HighImpactOrNoisyExercise.equivalent_to = [
            StrengthExercise & (hasImpactLevel.value(Level_High) | hasNoiseLevel.value(Level_High))
        ]
        FastingFriendlyExercise.equivalent_to = [
            StrengthExercise
            & hasHydrationRisk.value(Level_Low)
            & defaultRPE.some(ConstrainedDatatype(float, max_inclusive=7.0))
            & (hasMetabolicDemand.value(Level_Low) | hasMetabolicDemand.value(Level_Moderate))
        ]
        HighHydrationRiskExercise.equivalent_to = [
            StrengthExercise
            & (hasHydrationRisk.value(Level_High) | hasMetabolicDemand.value(Level_High))
        ]
        MultiConstraintSafeExercise.equivalent_to = [
            CompactSpaceExercise & FastingFriendlyExercise
        ]

        ConstrainedIndoorEnvironment.equivalent_to = [
            IndoorEnvironment & usableFloorAreaSqm.some(ConstrainedDatatype(float, max_inclusive=6.0))
        ]
        SpaciousIndoorEnvironment.equivalent_to = [
            IndoorEnvironment & usableFloorAreaSqm.some(ConstrainedDatatype(float, min_exclusive=6.0))
        ]
        FedPhysiologicalContext.equivalent_to = [
            PhysiologicalTemporalContext & isFastingState.value(False)
        ]
        FastingPhysiologicalContext.equivalent_to = [
            PhysiologicalTemporalContext & isFastingState.value(True)
        ]
        DryFastingDaytimeContext.equivalent_to = [
            PhysiologicalTemporalContext & isFastingState.value(True) & allowsFluidIntake.value(False)
        ]
        HydratedFastingContext.equivalent_to = [
            PhysiologicalTemporalContext & isFastingState.value(True) & allowsFluidIntake.value(True)
        ]
        HighSpatialConstraintContext.equivalent_to = [
            TrainingContext & hasSpatialContext.some(ConstrainedIndoorEnvironment)
        ]
        HighPhysiologicalConstraintContext.equivalent_to = [
            TrainingContext & hasPhysiologicalContext.some(DryFastingDaytimeContext)
        ]
        DualConstraintTrainingContext.equivalent_to = [
            HighSpatialConstraintContext & HighPhysiologicalConstraintContext
        ]

        # =====================================================================
        # 7. INDIVIDU ANATOMI (Regio Tubuh, Kelompok Otot, & Sendi)
        # =====================================================================
        Region_UpperBody = BodyRegion("Region_UpperBody")
        annotate(Region_UpperBody, "Upper Body Region", "Regio Tubuh Atas", "Meliputi dada, bahu, punggung atas, dan lengan.")

        Region_LowerBody = BodyRegion("Region_LowerBody")
        annotate(Region_LowerBody, "Lower Body Region", "Regio Tubuh Bawah", "Meliputi paha depan, paha belakang, gluteus, dan betis.")

        Region_Core = BodyRegion("Region_Core")
        annotate(Region_Core, "Core / Trunk Region", "Regio Inti / Batang Tubuh", "Meliputi dinding abdomen, oblik, dan stabilisator lumbal.")

        # Format tuple: (id, label_en, label_id, region, external_iri, match_type)
        # Catatan (T-10): Ketiga kepala deltoid dipetakan dengan skos:broadMatch ke NCIt C32447
        # ("Deltoid Muscle") alih-alih exactMatch agar ketiga individu tetap dibedakan secara semantik.
        muscles_spec = [
            ("Muscle_PectoralisMajor", "Pectoralis Major", "Otot Dada (Pectoralis Major)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33287", "exact"),
            ("Muscle_AnteriorDeltoid", "Anterior Deltoid", "Deltoid Anterior (Bahu Depan)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32447", "broad"),
            ("Muscle_LateralDeltoid", "Lateral Deltoid", "Deltoid Lateral (Bahu Samping)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32447", "broad"),
            ("Muscle_PosteriorDeltoid", "Posterior Deltoid", "Deltoid Posterior (Bahu Belakang)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32447", "broad"),
            ("Muscle_TricepsBrachii", "Triceps Brachii", "Otot Trisep (Triceps Brachii)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33814", "exact"),
            ("Muscle_BicepsBrachii", "Biceps Brachii", "Otot Bisep (Biceps Brachii)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32200", "exact"),
            ("Muscle_LatissimusDorsi", "Latissimus Dorsi", "Otot Punggung Lebar (Latissimus Dorsi)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32945", "exact"),
            ("Muscle_Rhomboids", "Rhomboids", "Otot Rhomboid (Punggung Tengah)", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33487", "exact"),
            ("Muscle_Trapezius", "Trapezius", "Otot Trapezius", Region_UpperBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33804", "exact"),
            ("Muscle_ForearmFlexors", "Forearm Flexors", "Otot Lengan Bawah (Forearm Flexors)", Region_UpperBody, "http://purl.obolibrary.org/obo/UBERON_0001482", "exact"),
            ("Muscle_ErectorSpinae", "Erector Spinae", "Otot Erector Spinae (Punggung Bawah)", Region_Core, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32533", "exact"),
            ("Muscle_RectusAbdominis", "Rectus Abdominis", "Otot Perut (Rectus Abdominis)", Region_Core, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33451", "exact"),
            ("Muscle_TransverseAbdominis", "Transverse Abdominis", "Otot Inti Dalam (Transverse Abdominis)", Region_Core, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33801", "exact"),
            ("Muscle_Obliques", "Abdominal Obliques", "Otot Perut Samping (Obliques)", Region_Core, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32559", "exact"),
            ("Muscle_GluteusMaximus", "Gluteus Maximus", "Otot Bokong (Gluteus Maximus)", Region_LowerBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32688", "exact"),
            ("Muscle_Quadriceps", "Quadriceps Femoris", "Otot Paha Depan (Quadriceps)", Region_LowerBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C33443", "exact"),
            ("Muscle_Hamstrings", "Hamstrings", "Otot Paha Belakang (Hamstrings)", Region_LowerBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32710", "exact"),
            ("Muscle_GastrocnemiusSoleus", "Gastrocnemius & Soleus", "Otot Betis (Gastrocnemius & Soleus)", Region_LowerBody, "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C32669", "exact"),
        ]
        muscles = {}
        for mid, en, id_, reg, ext_iri, match_kind in muscles_spec:
            m = MuscleGroup(mid)
            m.isPartOfBodyRegion = reg
            annotate(m, en, id_, f"Kelompok otot rangka {en} pada regio {reg.name}.")
            if match_kind == "broad":
                m.broadMatch.append(ext_iri)
            else:
                m.exactMatch.append(ext_iri)
            muscles[mid] = m

        joints_spec = [
            ("Joint_Shoulder", "Shoulder Joint (Glenohumeral)", "Sendi Bahu"),
            ("Joint_Elbow", "Elbow Joint", "Sendi Siku"),
            ("Joint_Wrist", "Wrist Joint", "Sendi Pergelangan Tangan"),
            ("Joint_LumbarSpine", "Lumbar Spine", "Tulang Belakang Lumbal (Punggung Bawah)"),
            ("Joint_Hip", "Hip Joint", "Sendi Pinggul"),
            ("Joint_Knee", "Knee Joint (Tibiofemoral/Patellofemoral)", "Sendi Lutut"),
            ("Joint_Ankle", "Ankle Joint", "Sendi Pergelangan Kaki"),
        ]
        joints = {}
        for jid, en, id_ in joints_spec:
            j = AnatomicalJoint(jid)
            annotate(j, en, id_, f"Struktur sendi biomekanis {en} yang menjadi titik evaluasi beban dan risiko cedera.")
            joints[jid] = j

        # =====================================================================
        # 8. INDIVIDU PERALATAN (Tanpa Alat, Portabel, hingga Kelas Gym)
        # =====================================================================
        Equip_None = NoEquipment("Equip_None")
        annotate(Equip_None, "No External Equipment (Bodyweight Only)", "Tanpa Alat Tambahan", "Tidak memerlukan peralatan eksternal.")

        Equip_ExerciseMat = BodyweightSupportGear("Equip_ExerciseMat")
        annotate(Equip_ExerciseMat, "Exercise / Yoga Mat", "Matras Latihan", "Alas latihan lipat hemat ruang dan peredam lantai.")

        Equip_SturdyChairOrBedEdge = BodyweightSupportGear("Equip_SturdyChairOrBedEdge")
        annotate(Equip_SturdyChairOrBedEdge, "Sturdy Chair or Elevated Surface", "Permukaan Elevasi Kokoh (Kursi/Tepi Kasur)", "Permukaan elevasi stabil di ruang domestik untuk variasi incline atau split squat.")

        Equip_DoorframePullUpBar = BodyweightSupportGear("Equip_DoorframePullUpBar")
        annotate(Equip_DoorframePullUpBar, "Doorframe Pull-Up Bar", "Palang Pull-Up Kusen Pintu", "Palang tarik portabel yang dipasang pada kusen pintu.")
        Equip_DoorframePullUpBar.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000231")

        Equip_ResistanceBand = ElasticResistanceEquipment("Equip_ResistanceBand")
        annotate(Equip_ResistanceBand, "Resistance Band", "Pita Resistensi (Resistance Band)", "Pita elastis portabel tanpa suara dan hampir tanpa jejak ruang.")
        Equip_ResistanceBand.exactMatch.append("http://purl.obolibrary.org/obo/EXMO_0000232")
        Equip_ResistanceBand.closeMatch.append("http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Elastic_band")

        Equip_AdjustableDumbbell = CompactFreeWeight("Equip_AdjustableDumbbell")
        annotate(Equip_AdjustableDumbbell, "Adjustable Dumbbell", "Dumbbell Dapat Disesuaikan", "Sepasang beban bebas kompak hemat ruang untuk latihan resistensi progresif.")
        Equip_AdjustableDumbbell.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000225")

        Equip_Kettlebell = CompactFreeWeight("Equip_Kettlebell")
        annotate(Equip_Kettlebell, "Kettlebell", "Kettlebell", "Beban besi portabel dengan pegangan tunggal.")
        Equip_Kettlebell.exactMatch.append("http://purl.obolibrary.org/obo/EXMO_0000228")

        Equip_BarbellAndRack = BarbellSystemEquipment("Equip_BarbellAndRack")
        annotate(Equip_BarbellAndRack, "Barbell & Squat Rack", "Barbel dan Rak Beban", "Sistem barbel standar 2.2 m beserta rak pengaman; memerlukan luas lantai besar.")
        Equip_BarbellAndRack.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000221")

        # Dinamai ulang dari Equip_FlatWeightBench (T-06) agar tidak ambigu:
        # memodelkan stasiun bench press utuh (bangku datar + barbel + penyangga rak).
        Equip_BenchPressStation = BarbellSystemEquipment("Equip_BenchPressStation")
        annotate(Equip_BenchPressStation, "Bench Press Station (Flat Bench, Barbell & Rack)", "Stasiun Bench Press (Bangku Datar, Barbel, dan Rak)", "Stasiun bench press standar gym yang terdiri atas bangku datar, batang barbel, dan penyangga rak.")
        Equip_BenchPressStation.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000222")

        Equip_PlyometricBox = BarbellSystemEquipment("Equip_PlyometricBox")
        annotate(Equip_PlyometricBox, "Plyometric Jump Box", "Kotak Lompat Pliometrik", "Kotak kokoh untuk latihan lompat berbenturan tinggi.")

        Equip_CableMachine = StationaryMachineEquipment("Equip_CableMachine")
        annotate(Equip_CableMachine, "Cable Pulley / Lat Pulldown Machine", "Mesin Kabel / Lat Pulldown", "Mesin beban stasioner bertumpuk (weight stack) khas pusat kebugaran.")
        Equip_CableMachine.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000235")

        Equip_LegPressMachine = StationaryMachineEquipment("Equip_LegPressMachine")
        annotate(Equip_LegPressMachine, "Leg Press Machine", "Mesin Leg Press", "Mesin stasioner dorongan tungkai berjejak besar.")
        Equip_LegPressMachine.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000235")

        # =====================================================================
        # 9. KATALOG LATIHAN KEKUATAN (30 Individu ExerciseType Terkalibrasi)
        #    Catatan Penting: Seluruh individu hanya diasersikan bertipe ExerciseType
        #    (BUKAN langsung StrengthExercise, CompactSpaceExercise, atau
        #    FastingFriendlyExercise) agar HermiT & Pellet membuktikan klasifikasi
        #    otomatis nyata lewat Defined Classes (`owl:equivalentClass`).
        # =====================================================================
        exercises_data = [
            # --- Latihan Gym Standar / Beban Berat / Eksplosif ---
            dict(
                id="Ex_BarbellBackSquat", en="Barbell Back Squat", id_lbl="Barbell Back Squat",
                desc="Squat beban barbel di punggung atas untuk kekuatan dan hipertrofi tungkai maksimal.",
                pattern="Pattern_SquatKneeDominant", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_BarbellAndRack, no_equip=False, diff=Difficulty_Intermediate,
                floor=6.5, ceil=2.4, noise=Level_Moderate, impact=Level_Moderate, rpe=8.5,
                metab=Level_High, hyd=Level_High,
                prim=["Muscle_Quadriceps", "Muscle_GluteusMaximus"], syn=["Muscle_Hamstrings", "Muscle_ErectorSpinae"],
                ant=["Muscle_RectusAbdominis"], stress=["Joint_Knee", "Joint_LumbarSpine"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy, Outcome_IncreasedBoneDensity],
            ),
            dict(
                id="Ex_ConventionalBarbellDeadlift", en="Conventional Barbell Deadlift", id_lbl="Deadlift Barbel Konvensional",
                desc="Engsel pinggul angkat barbel dari lantai untuk kekuatan rantai posterior menyeluruh.",
                pattern="Pattern_HipHinge", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_BarbellAndRack, no_equip=False, diff=Difficulty_Intermediate,
                floor=6.0, ceil=2.2, noise=Level_High, impact=Level_High, rpe=8.5,
                metab=Level_High, hyd=Level_High,
                prim=["Muscle_Hamstrings", "Muscle_GluteusMaximus"], syn=["Muscle_ErectorSpinae", "Muscle_ForearmFlexors", "Muscle_Trapezius"],
                ant=["Muscle_Quadriceps"], stress=["Joint_LumbarSpine"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_IncreasedBoneDensity],
            ),
            dict(
                id="Ex_BarbellBenchPress", en="Barbell Bench Press", id_lbl="Barbell Bench Press",
                desc="Dorongan horizontal barbel berbaring di bangku untuk dada, bahu depan, dan trisep.",
                pattern="Pattern_HorizontalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_BenchPressStation, no_equip=False, diff=Difficulty_Intermediate,
                floor=5.5, ceil=2.2, noise=Level_Moderate, impact=Level_Low, rpe=8.0,
                metab=Level_Moderate, hyd=Level_Moderate,
                prim=["Muscle_PectoralisMajor"], syn=["Muscle_AnteriorDeltoid", "Muscle_TricepsBrachii"],
                ant=["Muscle_LatissimusDorsi", "Muscle_Rhomboids"], stress=["Joint_Shoulder", "Joint_Wrist"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_StandingBarbellOverheadPress", en="Standing Barbell Overhead Press", id_lbl="Overhead Press Barbel Berdiri",
                desc="Dorongan vertikal barbel di atas kepala dari posisi berdiri; menuntut ruang vertikal tinggi.",
                pattern="Pattern_VerticalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_BarbellAndRack, no_equip=False, diff=Difficulty_Intermediate,
                floor=4.5, ceil=2.6, noise=Level_Low, impact=Level_Low, rpe=8.0,
                metab=Level_Moderate, hyd=Level_Moderate,
                prim=["Muscle_AnteriorDeltoid"], syn=["Muscle_TricepsBrachii", "Muscle_LateralDeltoid"],
                ant=["Muscle_LatissimusDorsi"], stress=["Joint_Shoulder", "Joint_LumbarSpine"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_BarbellBentOverRow", en="Barbell Bent-Over Row", id_lbl="Barbell Bent-Over Row",
                desc="Tarikan horizontal barbel pada posisi pinggul menekuk untuk ketebalan punggung.",
                pattern="Pattern_HorizontalPull", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_BarbellAndRack, no_equip=False, diff=Difficulty_Intermediate,
                floor=5.0, ceil=2.2, noise=Level_Moderate, impact=Level_Low, rpe=8.0,
                metab=Level_High, hyd=Level_Moderate,
                prim=["Muscle_LatissimusDorsi", "Muscle_Rhomboids"], syn=["Muscle_BicepsBrachii", "Muscle_ErectorSpinae"],
                ant=["Muscle_PectoralisMajor"], stress=["Joint_LumbarSpine"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_LatPulldownMachine", en="Cable Lat Pulldown", id_lbl="Lat Pulldown Mesin Kabel",
                desc="Tarikan vertikal terpandu menggunakan mesin kabel stasioner untuk otot latissimus dorsi.",
                pattern="Pattern_VerticalPull", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Machine, equip=Equip_CableMachine, no_equip=False, diff=Difficulty_Beginner,
                floor=4.0, ceil=2.5, noise=Level_Moderate, impact=Level_Low, rpe=7.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_LatissimusDorsi"], syn=["Muscle_BicepsBrachii", "Muscle_Rhomboids"],
                ant=["Muscle_AnteriorDeltoid"], stress=["Joint_Shoulder"],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_LegPressMachine", en="45-Degree Leg Press", id_lbl="Leg Press Mesin",
                desc="Dorongan tungkai menggunakan mesin stasioner tanpa pembebanan aksial tulang belakang.",
                pattern="Pattern_SquatKneeDominant", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Machine, equip=Equip_LegPressMachine, no_equip=False, diff=Difficulty_Beginner,
                floor=5.0, ceil=2.2, noise=Level_Moderate, impact=Level_Low, rpe=7.5,
                metab=Level_Moderate, hyd=Level_Moderate,
                prim=["Muscle_Quadriceps"], syn=["Muscle_GluteusMaximus", "Muscle_GastrocnemiusSoleus"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_PlyometricBoxJump", en="Plyometric Box Jump", id_lbl="Lompat Kotak Pliometrik (Box Jump)",
                desc="Lompatan eksplosif ke atas kotak pliometrik; benturan, kebisingan, dan beban metabolik tinggi.",
                pattern="Pattern_ExplosivePlyometric", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Plyometric, equip=Equip_PlyometricBox, no_equip=False, diff=Difficulty_Intermediate,
                floor=4.0, ceil=2.6, noise=Level_High, impact=Level_High, rpe=8.5,
                metab=Level_High, hyd=Level_High,
                prim=["Muscle_Quadriceps", "Muscle_GluteusMaximus"], syn=["Muscle_GastrocnemiusSoleus"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee", "Joint_Ankle"],
                goals=["Goal_ExplosivePower"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_IncreasedBoneDensity],
            ),
            dict(
                id="Ex_HighIntensityBurpee", en="High-Intensity Burpee", id_lbl="Burpee Intensitas Tinggi",
                desc="Rangkaian squat-pushup-lompat eksplosif; sangat tinggi kebutuhan metabolik, keringat, dan benturan.",
                pattern="Pattern_ExplosivePlyometric", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Plyometric, equip=Equip_None, no_equip=True, diff=Difficulty_Intermediate,
                floor=2.8, ceil=2.5, noise=Level_High, impact=Level_High, rpe=9.0,
                metab=Level_High, hyd=Level_High,
                prim=["Muscle_Quadriceps", "Muscle_PectoralisMajor"], syn=["Muscle_AnteriorDeltoid", "Muscle_RectusAbdominis"],
                ant=["Muscle_LatissimusDorsi"], stress=["Joint_Knee", "Joint_Wrist"],
                goals=["Goal_ExplosivePower", "Goal_MuscularEndurance"],
                outcomes=[Outcome_IncreasedMuscleStrength],
            ),
            dict(
                id="Ex_JumpSquat", en="Bodyweight Jump Squat", id_lbl="Jump Squat",
                desc="Squat eksplosif dengan lompatan vertikal; menghasilkan benturan lantai dan kebisingan tinggi.",
                pattern="Pattern_ExplosivePlyometric", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Plyometric, equip=Equip_None, no_equip=True, diff=Difficulty_Intermediate,
                floor=2.2, ceil=2.6, noise=Level_High, impact=Level_High, rpe=8.5,
                metab=Level_High, hyd=Level_High,
                prim=["Muscle_Quadriceps", "Muscle_GluteusMaximus"], syn=["Muscle_GastrocnemiusSoleus"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee", "Joint_Ankle"],
                goals=["Goal_ExplosivePower"],
                outcomes=[Outcome_IncreasedMuscleStrength],
            ),
            # --- Latihan Berat Badan & Isometrik Hemat Ruang ---
            dict(
                id="Ex_StandardPushUp", en="Standard Push-Up", id_lbl="Push-Up Standar",
                desc="Dorongan horizontal berat badan serbaguna, hening, hemat ruang, dan efektif melatih dada serta trisep.",
                pattern="Pattern_HorizontalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Beginner,
                floor=2.0, ceil=1.5, noise=Level_Low, impact=Level_Low, rpe=6.5,
                metab=Level_Moderate, hyd=Level_Low,
                prim=["Muscle_PectoralisMajor"], syn=["Muscle_TricepsBrachii", "Muscle_AnteriorDeltoid", "Muscle_RectusAbdominis"],
                ant=["Muscle_LatissimusDorsi", "Muscle_Rhomboids"], stress=["Joint_Wrist"],
                goals=["Goal_MuscleHypertrophy", "Goal_MuscularEndurance", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_InclinePushUp", en="Incline Push-Up (Elevated Surface)", id_lbl="Incline Push-Up (Tumpuan Elevasi)",
                desc="Variasi push-up dengan tangan pada permukaan elevasi kokoh; beban sendi ringan dan sangat ramah pemula/puasa.",
                pattern="Pattern_HorizontalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_SturdyChairOrBedEdge, no_equip=False, diff=Difficulty_Beginner,
                floor=1.8, ceil=1.8, noise=Level_Low, impact=Level_Low, rpe=5.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_PectoralisMajor"], syn=["Muscle_TricepsBrachii", "Muscle_AnteriorDeltoid"],
                ant=["Muscle_Rhomboids"], stress=[],
                goals=["Goal_MuscularEndurance", "Goal_StrengthMaintenance", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength],
            ),
            dict(
                id="Ex_PikePushUp", en="Pike Push-Up", id_lbl="Pike Push-Up",
                desc="Dorongan vertikal berbasis berat badan dengan pinggul terangkat; pengganti overhead press di ruang berplafon rendah.",
                pattern="Pattern_VerticalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Intermediate,
                floor=2.0, ceil=1.8, noise=Level_Low, impact=Level_Low, rpe=7.0,
                metab=Level_Moderate, hyd=Level_Low,
                prim=["Muscle_AnteriorDeltoid"], syn=["Muscle_TricepsBrachii", "Muscle_LateralDeltoid"],
                ant=["Muscle_LatissimusDorsi"], stress=["Joint_Shoulder", "Joint_Wrist"],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_BodyweightSquat", en="Tempo Bodyweight Squat", id_lbl="Bodyweight Squat Tempo Terkontrol",
                desc="Squat berat badan dengan tempo eksentrik terkontrol, tanpa benturan, hemat ruang, dan aman saat puasa.",
                pattern="Pattern_SquatKneeDominant", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Beginner,
                floor=1.5, ceil=2.1, noise=Level_Low, impact=Level_Low, rpe=6.0,
                metab=Level_Moderate, hyd=Level_Low,
                prim=["Muscle_Quadriceps", "Muscle_GluteusMaximus"], syn=["Muscle_ErectorSpinae", "Muscle_GastrocnemiusSoleus"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee"],
                goals=["Goal_MuscularEndurance", "Goal_StrengthMaintenance", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_IncreasedBoneDensity],
            ),
            dict(
                id="Ex_IsometricWallSit", en="Isometric Wall Sit", id_lbl="Wall Sit Isometrik",
                desc="Kontraksi isometrik statis kuadrisep bersandar pada dinding; sangat hening, ruang minimal 1.2 m2, dan rendah keringat.",
                pattern="Pattern_SquatKneeDominant", action=MuscleAction_Isometric, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Beginner,
                floor=1.2, ceil=2.0, noise=Level_Low, impact=Level_Low, rpe=6.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_Quadriceps"], syn=["Muscle_GluteusMaximus"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee"],
                goals=["Goal_MuscularEndurance", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength],
            ),
            dict(
                id="Ex_GluteBridge", en="Bodyweight Glute Bridge", id_lbl="Glute Bridge",
                desc="Ekstensi pinggul berbaring untuk gluteus dan hamstring; nol tekanan aksial lumbal, ramah cedera lutut/punggung, dan sangat tenang.",
                pattern="Pattern_HipHinge", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Beginner,
                floor=1.8, ceil=1.2, noise=Level_Low, impact=Level_Low, rpe=5.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_GluteusMaximus", "Muscle_Hamstrings"], syn=["Muscle_ErectorSpinae"],
                ant=["Muscle_Quadriceps"], stress=[],
                goals=["Goal_StrengthMaintenance", "Goal_MuscularEndurance", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_CoreStabilityEnhancement],
            ),
            dict(
                id="Ex_SingleLegGluteBridge", en="Single-Leg Glute Bridge", id_lbl="Single-Leg Glute Bridge",
                desc="Progresi unilateral hip hinge di lantai yang meningkatkan stimulus mekanis tanpa beban eksternal maupun beban geser lumbal.",
                pattern="Pattern_HipHinge", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Intermediate,
                floor=1.8, ceil=1.2, noise=Level_Low, impact=Level_Low, rpe=6.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_GluteusMaximus", "Muscle_Hamstrings"], syn=["Muscle_ErectorSpinae", "Muscle_Obliques"],
                ant=["Muscle_Quadriceps"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_BulgarianSplitSquat", en="Bulgarian Split Squat", id_lbl="Bulgarian Split Squat",
                desc="Squat unilateral dengan kaki belakang bertumpu pada kursi/tepi kasur; stimulus hipertrofi tinggi di ruang sempit.",
                pattern="Pattern_UnilateralLunge", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_SturdyChairOrBedEdge, no_equip=False, diff=Difficulty_Intermediate,
                floor=2.2, ceil=2.1, noise=Level_Low, impact=Level_Low, rpe=7.5,
                metab=Level_Moderate, hyd=Level_Moderate,
                prim=["Muscle_Quadriceps", "Muscle_GluteusMaximus"], syn=["Muscle_ErectorSpinae", "Muscle_GastrocnemiusSoleus"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee"],
                goals=["Goal_MuscleHypertrophy", "Goal_MaximalStrength"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_ForearmPlank", en="Forearm Plank", id_lbl="Plank Lengan Bawah (Isometrik)",
                desc="Latihan stabilisasi inti anti-ekstensi isometrik; rendah stres metabolik, hening, dan cocok di ruang sangat terbatas.",
                pattern="Pattern_CoreStability", action=MuscleAction_Isometric, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Beginner,
                floor=1.8, ceil=1.2, noise=Level_Low, impact=Level_Low, rpe=6.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_RectusAbdominis", "Muscle_TransverseAbdominis"], syn=["Muscle_Obliques", "Muscle_AnteriorDeltoid"],
                ant=["Muscle_ErectorSpinae"], stress=[],
                goals=["Goal_StrengthMaintenance", "Goal_MuscularEndurance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_CoreStabilityEnhancement],
            ),
            dict(
                id="Ex_DeadBugCoreHold", en="Dead Bug Isometric Hold", id_lbl="Dead Bug Hold (Anti-Ekstensi Inti)",
                desc="Stabilisasi inti terlentang yang menjaga tulang belakang lumbal netral; sangat aman bagi riwayat nyeri punggung bawah dan saat puasa.",
                pattern="Pattern_CoreStability", action=MuscleAction_Isometric, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_None, no_equip=True, diff=Difficulty_Beginner,
                floor=1.8, ceil=1.2, noise=Level_Low, impact=Level_Low, rpe=5.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_TransverseAbdominis", "Muscle_RectusAbdominis"], syn=["Muscle_Obliques"],
                ant=["Muscle_ErectorSpinae"], stress=[],
                goals=["Goal_StrengthMaintenance", "Goal_MuscularEndurance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_CoreStabilityEnhancement],
            ),
            dict(
                id="Ex_DoorframePullUp", en="Doorframe Pull-Up", id_lbl="Pull-Up Kusen Pintu",
                desc="Tarikan vertikal berat badan tingkat lanjut menggunakan palang kusen pintu; efektif tetapi menuntut intensitas tinggi.",
                pattern="Pattern_VerticalPull", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_Bodyweight, equip=Equip_DoorframePullUpBar, no_equip=False, diff=Difficulty_Advanced,
                floor=1.5, ceil=2.3, noise=Level_Low, impact=Level_Low, rpe=8.0,
                metab=Level_Moderate, hyd=Level_Moderate,
                prim=["Muscle_LatissimusDorsi"], syn=["Muscle_BicepsBrachii", "Muscle_ForearmFlexors"],
                ant=["Muscle_AnteriorDeltoid"], stress=["Joint_Shoulder", "Joint_Elbow"],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            # --- Latihan Alat Portabel Minimal (Resistance Band & Adjustable Dumbbell) ---
            dict(
                id="Ex_ResistanceBandSeatedRow", en="Resistance Band Seated Row", id_lbl="Seated Row Pita Resistensi",
                desc="Tarikan horizontal duduk memakai pita elastis di telapak kaki; tanpa benturan, hening, aman bagi punggung bawah, dan ramah puasa.",
                pattern="Pattern_HorizontalPull", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_ResistanceBand, equip=Equip_ResistanceBand, no_equip=False, diff=Difficulty_Beginner,
                floor=2.0, ceil=1.6, noise=Level_Low, impact=Level_Low, rpe=6.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_LatissimusDorsi", "Muscle_Rhomboids"], syn=["Muscle_BicepsBrachii", "Muscle_PosteriorDeltoid"],
                ant=["Muscle_PectoralisMajor"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance", "Goal_MuscularEndurance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_ResistanceBandChestPress", en="Resistance Band Chest Press", id_lbl="Chest Press Pita Resistensi",
                desc="Dorongan horizontal menggunakan pita elastis melingkari punggung atas; substitusi hening untuk bench press di ruang sempit.",
                pattern="Pattern_HorizontalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_ResistanceBand, equip=Equip_ResistanceBand, no_equip=False, diff=Difficulty_Beginner,
                floor=1.8, ceil=2.0, noise=Level_Low, impact=Level_Low, rpe=6.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_PectoralisMajor"], syn=["Muscle_AnteriorDeltoid", "Muscle_TricepsBrachii"],
                ant=["Muscle_Rhomboids"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance", "Goal_MuscularEndurance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_ResistanceBandRomanianDeadlift", en="Resistance Band Romanian Deadlift", id_lbl="Romanian Deadlift Pita Resistensi",
                desc="Engsel pinggul menggunakan pita elastis tanpa benturan lantai; substitusi aman untuk deadlift barbel di kamar kos.",
                pattern="Pattern_HipHinge", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_ResistanceBand, equip=Equip_ResistanceBand, no_equip=False, diff=Difficulty_Beginner,
                floor=1.6, ceil=2.1, noise=Level_Low, impact=Level_Low, rpe=6.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_Hamstrings", "Muscle_GluteusMaximus"], syn=["Muscle_ErectorSpinae"],
                ant=["Muscle_Quadriceps"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_ResistanceBandBicepsCurl", en="Resistance Band Biceps Curl", id_lbl="Biceps Curl Pita Resistensi",
                desc="Gerakan isolasi fleksi siku menggunakan pita elastis; kebutuhan ruang sangat kecil dan stres metabolik minimal.",
                pattern="Pattern_ArmIsolation", action=MuscleAction_Isotonic, comp=Complexity_SingleJoint,
                mod=Modality_ResistanceBand, equip=Equip_ResistanceBand, no_equip=False, diff=Difficulty_Beginner,
                floor=1.2, ceil=2.0, noise=Level_Low, impact=Level_Low, rpe=5.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_BicepsBrachii"], syn=["Muscle_ForearmFlexors"],
                ant=["Muscle_TricepsBrachii"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance", "Goal_MuscularEndurance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_HalfKneelingBandOverheadPress", en="Half-Kneeling Band Overhead Press", id_lbl="Overhead Press Pita Posisi Setengah Berlutut",
                desc="Dorongan vertikal dari posisi berlutut sehingga aman pada plafon rendah (<= 2.0 m) tanpa beban aksial berlebih.",
                pattern="Pattern_VerticalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_ResistanceBand, equip=Equip_ResistanceBand, no_equip=False, diff=Difficulty_Beginner,
                floor=1.6, ceil=2.0, noise=Level_Low, impact=Level_Low, rpe=6.0,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_AnteriorDeltoid"], syn=["Muscle_TricepsBrachii", "Muscle_LateralDeltoid"],
                ant=["Muscle_LatissimusDorsi"], stress=["Joint_Shoulder"],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_DumbbellGobletSquat", en="Dumbbell Goblet Squat", id_lbl="Goblet Squat Dumbbell",
                desc="Squat beban depan menggunakan satu dumbbell; postur tegak ramah punggung bawah dan sangat hemat ruang.",
                pattern="Pattern_SquatKneeDominant", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_AdjustableDumbbell, no_equip=False, diff=Difficulty_Beginner,
                floor=1.8, ceil=2.1, noise=Level_Low, impact=Level_Low, rpe=6.5,
                metab=Level_Moderate, hyd=Level_Low,
                prim=["Muscle_Quadriceps", "Muscle_GluteusMaximus"], syn=["Muscle_ErectorSpinae", "Muscle_RectusAbdominis"],
                ant=["Muscle_Hamstrings"], stress=["Joint_Knee"],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance", "Goal_MaximalStrength"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy, Outcome_IncreasedBoneDensity],
            ),
            dict(
                id="Ex_DumbbellFloorPress", en="Dumbbell Floor Press", id_lbl="Floor Press Dumbbell",
                desc="Dorongan horizontal berbaring di lantai tanpa bangku gym; lantai membatasi hiperekstensi bahu sehingga aman di kamar kos.",
                pattern="Pattern_HorizontalPush", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_AdjustableDumbbell, no_equip=False, diff=Difficulty_Beginner,
                floor=2.0, ceil=1.4, noise=Level_Low, impact=Level_Low, rpe=6.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_PectoralisMajor"], syn=["Muscle_TricepsBrachii", "Muscle_AnteriorDeltoid"],
                ant=["Muscle_Rhomboids"], stress=[],
                goals=["Goal_MaximalStrength", "Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_DumbbellHammerCurl", en="Standing Dumbbell Hammer Curl", id_lbl="Dumbbell Hammer Curl",
                desc="Isolasi fleksor siku dengan pegangan netral (selaras contoh kanonik ontologi LiFT); ruang minimal dan beban metabolik rendah.",
                pattern="Pattern_ArmIsolation", action=MuscleAction_Isotonic, comp=Complexity_SingleJoint,
                mod=Modality_FreeWeight, equip=Equip_AdjustableDumbbell, no_equip=False, diff=Difficulty_Beginner,
                floor=1.2, ceil=2.1, noise=Level_Low, impact=Level_Low, rpe=5.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_BicepsBrachii"], syn=["Muscle_ForearmFlexors"],
                ant=["Muscle_TricepsBrachii"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
            dict(
                id="Ex_DumbbellOneArmRow", en="Supported One-Arm Dumbbell Row", id_lbl="One-Arm Dumbbell Row Bertumpu",
                desc="Tarikan horizontal unilateral bertumpu pada kursi/tepi kasur; sangat stabil, ramah lumbal, hening, dan efisien ruang.",
                pattern="Pattern_HorizontalPull", action=MuscleAction_Isotonic, comp=Complexity_MultiJoint,
                mod=Modality_FreeWeight, equip=Equip_AdjustableDumbbell, no_equip=False, diff=Difficulty_Beginner,
                floor=2.0, ceil=1.8, noise=Level_Low, impact=Level_Low, rpe=6.5,
                metab=Level_Low, hyd=Level_Low,
                prim=["Muscle_LatissimusDorsi", "Muscle_Rhomboids"], syn=["Muscle_BicepsBrachii", "Muscle_PosteriorDeltoid"],
                ant=["Muscle_PectoralisMajor"], stress=[],
                goals=["Goal_MuscleHypertrophy", "Goal_StrengthMaintenance", "Goal_MaximalStrength"],
                outcomes=[Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy],
            ),
        ]

        exercises = {}
        for ex in exercises_data:
            ind = ExerciseType(ex["id"])
            annotate(ind, ex["en"], ex["id_lbl"], ex["desc"])
            ind.hasMovementPattern = patterns[ex["pattern"]]
            ind.hasMuscleAction = ex["action"]
            ind.hasMovementComplexity = ex["comp"]
            ind.hasModality = ex["mod"]
            ind.requiresPrimaryEquipment = ex["equip"]
            ind.requiresNoExternalEquipment = ex["no_equip"]
            ind.hasDifficultyLevel = ex["diff"]
            ind.requiredFloorAreaSqm = float(ex["floor"])
            ind.requiredCeilingClearanceM = float(ex["ceil"])
            ind.hasNoiseLevel = ex["noise"]
            ind.hasImpactLevel = ex["impact"]
            ind.defaultRPE = float(ex["rpe"])
            ind.hasMetabolicDemand = ex["metab"]
            ind.hasHydrationRisk = ex["hyd"]
            for m in ex["prim"]:
                ind.targetsPrimaryMuscle.append(muscles[m])
            for m in ex["syn"]:
                ind.targetsSynergistMuscle.append(muscles[m])
            for m in ex["ant"]:
                ind.targetsAntagonistMuscle.append(muscles[m])
            for j in ex["stress"]:
                ind.placesHighStressOnJoint.append(joints[j])
            for g in ex["goals"]:
                ind.supportsTrainingGoal.append(goals[g])
            for o in ex["outcomes"]:
                ind.hasIntendedOutcome.append(o)
            exercises[ex["id"]] = ind

        # Pemetaan eksternal langsung ke contoh utama LiFT serta contoh PACO/EXMO
        exercises["Ex_DumbbellHammerCurl"].exactMatch.append("https://purl.archive.org/domain/lift/DumbbellHammerCurl")
        exercises["Ex_StandardPushUp"].closeMatch.append("http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Push_up")
        exercises["Ex_DoorframePullUp"].closeMatch.append("http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Pull_up")

        # =====================================================================
        # 10. INDIVIDU KONTEKS (Spasial + Fisiologis-Temporal + Konteks Gabungan)
        # =====================================================================
        Env_CommercialGym = IndoorEnvironment("Env_CommercialGym")
        annotate(Env_CommercialGym, "Commercial Fitness Center", "Pusat Kebugaran Komersial (Gym)", "Fasilitas gym standar berluas besar dengan peralatan lengkap dan toleransi benturan/suara tinggi.")
        Env_CommercialGym.usableFloorAreaSqm = 80.0
        Env_CommercialGym.ceilingHeightM = 3.8
        Env_CommercialGym.maxAllowedNoiseRank = 3
        Env_CommercialGym.maxAllowedImpactRank = 3
        Env_CommercialGym.hasAvailableEquipment = [
            Equip_ExerciseMat, Equip_SturdyChairOrBedEdge, Equip_DoorframePullUpBar,
            Equip_ResistanceBand, Equip_AdjustableDumbbell, Equip_Kettlebell,
            Equip_BarbellAndRack, Equip_BenchPressStation, Equip_PlyometricBox,
            Equip_CableMachine, Equip_LegPressMachine,
        ]

        Env_HomeGymGarage = IndoorEnvironment("Env_HomeGymGarage")
        annotate(Env_HomeGymGarage, "Home Gym / Garage", "Home Gym Menengah", "Ruang latihan rumah ukuran sedang dengan peralatan bebas portabel tanpa stasiun barbel komersial.")
        Env_HomeGymGarage.usableFloorAreaSqm = 16.0
        Env_HomeGymGarage.ceilingHeightM = 2.8
        Env_HomeGymGarage.maxAllowedNoiseRank = 2
        Env_HomeGymGarage.maxAllowedImpactRank = 2
        Env_HomeGymGarage.hasAvailableEquipment = [
            Equip_ExerciseMat, Equip_SturdyChairOrBedEdge, Equip_DoorframePullUpBar,
            Equip_ResistanceBand, Equip_AdjustableDumbbell, Equip_Kettlebell,
        ]

        Env_BoardingRoom_Minimal = IndoorEnvironment("Env_BoardingRoom_Minimal")
        annotate(
            Env_BoardingRoom_Minimal,
            "Constrained Boarding Room (3x3m, Minimal Portable Gear)",
            "Kamar Kos 3x3 m (Alat Portabel Minimal)",
            "Contoh konkret ruang domestik terbatas (kamar kos) dengan ruang gerak efektif 2.5 m2, plafon 2.5 m, batas kebisingan & benturan rendah, serta pita resistensi dan adjustable dumbbell.",
        )
        Env_BoardingRoom_Minimal.usableFloorAreaSqm = 2.5
        Env_BoardingRoom_Minimal.ceilingHeightM = 2.5
        Env_BoardingRoom_Minimal.maxAllowedNoiseRank = 1
        Env_BoardingRoom_Minimal.maxAllowedImpactRank = 1
        Env_BoardingRoom_Minimal.hasAvailableEquipment = [
            Equip_ExerciseMat, Equip_SturdyChairOrBedEdge,
            Equip_ResistanceBand, Equip_AdjustableDumbbell,
        ]

        Env_BoardingRoom_BodyweightOnly = IndoorEnvironment("Env_BoardingRoom_BodyweightOnly")
        annotate(
            Env_BoardingRoom_BodyweightOnly,
            "Ultra-Compact Boarding Room (2.5x3m, Bodyweight Only)",
            "Kamar Kos Sangat Sempit (Tanpa Alat Beban)",
            "Kamar kos dengan ruang lantai efektif 2.0 m2, plafon 2.4 m, batas kebisingan & benturan rendah, hanya mengandalkan matras dan tepi kasur/kursi.",
        )
        Env_BoardingRoom_BodyweightOnly.usableFloorAreaSqm = 2.0
        Env_BoardingRoom_BodyweightOnly.ceilingHeightM = 2.4
        Env_BoardingRoom_BodyweightOnly.maxAllowedNoiseRank = 1
        Env_BoardingRoom_BodyweightOnly.maxAllowedImpactRank = 1
        Env_BoardingRoom_BodyweightOnly.hasAvailableEquipment = [
            Equip_ExerciseMat, Equip_SturdyChairOrBedEdge,
        ]

        Env_HotelRoom_Travel = IndoorEnvironment("Env_HotelRoom_Travel")
        annotate(
            Env_HotelRoom_Travel,
            "Compact Hotel Room (Travel Context)",
            "Kamar Hotel Sempit (Konteks Perjalanan)",
            "Bukti generalitas skema spasial: ruang kamar hotel berbatas luas efektif 2.4 m2 dengan resistance band.",
        )
        Env_HotelRoom_Travel.usableFloorAreaSqm = 2.4
        Env_HotelRoom_Travel.ceilingHeightM = 2.5
        Env_HotelRoom_Travel.maxAllowedNoiseRank = 1
        Env_HotelRoom_Travel.maxAllowedImpactRank = 1
        Env_HotelRoom_Travel.hasAvailableEquipment = [Equip_ResistanceBand]

        Env_OutdoorCalisthenicsPark = OutdoorEnvironment("Env_OutdoorCalisthenicsPark")
        annotate(
            Env_OutdoorCalisthenicsPark,
            "Outdoor Calisthenics Park",
            "Taman Kalistenik Terbuka",
            "Lingkungan ruang terbuka luas dengan palang pull-up publik dan toleransi akustik/benturan tinggi.",
        )
        Env_OutdoorCalisthenicsPark.usableFloorAreaSqm = 50.0
        Env_OutdoorCalisthenicsPark.ceilingHeightM = 10.0
        Env_OutdoorCalisthenicsPark.maxAllowedNoiseRank = 3
        Env_OutdoorCalisthenicsPark.maxAllowedImpactRank = 3
        Env_OutdoorCalisthenicsPark.hasAvailableEquipment = [
            Equip_DoorframePullUpBar, Equip_ResistanceBand,
        ]

        # Konteks Fisiologis-Temporal (Normal, Puasa Kering Siang, Pasca-Berbuka, IF)
        Phys_NormalFedHydrated = PhysiologicalTemporalContext("Phys_NormalFedHydrated")
        annotate(
            Phys_NormalFedHydrated,
            "Normal Fed & Euhydrated State",
            "Kondisi Normal Terhidrasi & Tidak Berpuasa",
            "Kondisi fisiologis standar dengan kecukupan glikogen dan akses hidrasi bebas selama sesi latihan.",
        )
        Phys_NormalFedHydrated.isFastingState = False
        Phys_NormalFedHydrated.allowsFluidIntake = True
        Phys_NormalFedHydrated.fastingDurationHours = 0.0
        Phys_NormalFedHydrated.hoursUntilRehydration = 0.0
        Phys_NormalFedHydrated.recommendedMaxRPE = 9.5
        Phys_NormalFedHydrated.maxAllowedHydrationRiskRank = 3
        Phys_NormalFedHydrated.recommendedMaxSessionDurationMin = 75

        Phys_RamadanDaytime_Midday = PhysiologicalTemporalContext("Phys_RamadanDaytime_Midday")
        annotate(
            Phys_RamadanDaytime_Midday,
            "Ramadan Daytime Dry Fasting (Midday Window)",
            "Puasa Siang Hari Ramadan (Tengah Hari)",
            "Puasa kering tanpa asupan cairan maupun kalori pada siang hari (sekitar 8.5 jam berpuasa, masih 5 jam menuju berbuka); memerlukan pembatasan RPE ketat (<= 6.5) dan risiko dehidrasi rendah.",
        )
        Phys_RamadanDaytime_Midday.isFastingState = True
        Phys_RamadanDaytime_Midday.allowsFluidIntake = False
        Phys_RamadanDaytime_Midday.fastingDurationHours = 8.5
        Phys_RamadanDaytime_Midday.hoursUntilRehydration = 5.0
        Phys_RamadanDaytime_Midday.recommendedMaxRPE = 6.5
        Phys_RamadanDaytime_Midday.maxAllowedHydrationRiskRank = 1
        Phys_RamadanDaytime_Midday.recommendedMaxSessionDurationMin = 35

        Phys_RamadanDaytime_PreIftar = PhysiologicalTemporalContext("Phys_RamadanDaytime_PreIftar")
        annotate(
            Phys_RamadanDaytime_PreIftar,
            "Ramadan Daytime Dry Fasting (Pre-Iftar Window)",
            "Puasa Sore Menjelang Berbuka Ramadan (Pre-Iftar)",
            "Puasa kering sekitar 1 jam menjelang berbuka (12.5 jam berpuasa); rehidrasi segera tersedia sehingga toleransi RPE moderat hingga 7.0 dengan risiko dehidrasi rendah.",
        )
        Phys_RamadanDaytime_PreIftar.isFastingState = True
        Phys_RamadanDaytime_PreIftar.allowsFluidIntake = False
        Phys_RamadanDaytime_PreIftar.fastingDurationHours = 12.5
        Phys_RamadanDaytime_PreIftar.hoursUntilRehydration = 1.0
        Phys_RamadanDaytime_PreIftar.recommendedMaxRPE = 7.0
        Phys_RamadanDaytime_PreIftar.maxAllowedHydrationRiskRank = 1
        Phys_RamadanDaytime_PreIftar.recommendedMaxSessionDurationMin = 40

        Phys_RamadanPostIftar_Evening = PhysiologicalTemporalContext("Phys_RamadanPostIftar_Evening")
        annotate(
            Phys_RamadanPostIftar_Evening,
            "Ramadan Post-Iftar Evening (Fed & Rehydrated)",
            "Malam Pasca-Berbuka Ramadan (Terhidrasi)",
            "Jendela malam 1-2 jam pasca berbuka dengan cairan dan karbohidrat telah dipulihkan; intensitas tinggi kembali dimungkinkan.",
        )
        Phys_RamadanPostIftar_Evening.isFastingState = False
        Phys_RamadanPostIftar_Evening.allowsFluidIntake = True
        Phys_RamadanPostIftar_Evening.fastingDurationHours = 0.0
        Phys_RamadanPostIftar_Evening.hoursUntilRehydration = 0.0
        Phys_RamadanPostIftar_Evening.recommendedMaxRPE = 8.5
        Phys_RamadanPostIftar_Evening.maxAllowedHydrationRiskRank = 3
        Phys_RamadanPostIftar_Evening.recommendedMaxSessionDurationMin = 60

        Phys_IntermittentFastingHydrated = PhysiologicalTemporalContext("Phys_IntermittentFastingHydrated")
        annotate(
            Phys_IntermittentFastingHydrated,
            "Hydrated Intermittent Fasting (16:8)",
            "Puasa Intermiten Terhidrasi (16:8)",
            "Bukti generalitas model fisiologis: puasa kalori dengan akses air/elektrolit tetap diperbolehkan.",
        )
        Phys_IntermittentFastingHydrated.isFastingState = True
        Phys_IntermittentFastingHydrated.allowsFluidIntake = True
        Phys_IntermittentFastingHydrated.fastingDurationHours = 14.0
        Phys_IntermittentFastingHydrated.hoursUntilRehydration = 0.0
        Phys_IntermittentFastingHydrated.recommendedMaxRPE = 8.0
        Phys_IntermittentFastingHydrated.maxAllowedHydrationRiskRank = 2
        Phys_IntermittentFastingHydrated.recommendedMaxSessionDurationMin = 50

        # Konteks Latihan Gabungan (Spasial x Fisiologis)
        Ctx_Gym_NormalFed = TrainingContext("Ctx_Gym_NormalFed")
        annotate(Ctx_Gym_NormalFed, "Commercial Gym — Normal Fed State", "Konteks Normal: Gym Komersial & Terhidrasi", "Konteks dasar latihan kekuatan di fasilitas gym lengkap tanpa kendala puasa.")
        Ctx_Gym_NormalFed.hasSpatialContext = Env_CommercialGym
        Ctx_Gym_NormalFed.hasPhysiologicalContext = Phys_NormalFedHydrated

        Ctx_BoardingRoom_NormalFed = TrainingContext("Ctx_BoardingRoom_NormalFed")
        annotate(Ctx_BoardingRoom_NormalFed, "Boarding Room — Normal Fed State", "Konteks Kamar Kos 3x3m — Kondisi Normal", "Latihan di kamar kos dengan alat portabel minimal pada kondisi fisiologis normal terhidrasi.")
        Ctx_BoardingRoom_NormalFed.hasSpatialContext = Env_BoardingRoom_Minimal
        Ctx_BoardingRoom_NormalFed.hasPhysiologicalContext = Phys_NormalFedHydrated

        Ctx_BoardingRoom_RamadanMidday = TrainingContext("Ctx_BoardingRoom_RamadanMidday")
        annotate(Ctx_BoardingRoom_RamadanMidday, "Boarding Room (Minimal Gear) — Ramadan Midday Dry Fasting", "Konteks Ganda: Kamar Kos 3x3m & Siang Hari Ramadan", "Konteks gabungan dua tantangan utama: ruang sempit 2.5 m2 beralat minimal sekaligus puasa kering tengah hari.")
        Ctx_BoardingRoom_RamadanMidday.hasSpatialContext = Env_BoardingRoom_Minimal
        Ctx_BoardingRoom_RamadanMidday.hasPhysiologicalContext = Phys_RamadanDaytime_Midday

        Ctx_BoardingRoomBodyweight_RamadanPreIftar = TrainingContext("Ctx_BoardingRoomBodyweight_RamadanPreIftar")
        annotate(Ctx_BoardingRoomBodyweight_RamadanPreIftar, "Ultra-Compact Boarding Room (Bodyweight) — Ramadan Pre-Iftar", "Konteks Ganda: Kamar Kos Tanpa Alat & Sore Pra-Berbuka Ramadan", "Konteks gabungan ruang sangat sempit 2.0 m2 tanpa alat beban pada jendela 1 jam menjelang berbuka.")
        Ctx_BoardingRoomBodyweight_RamadanPreIftar.hasSpatialContext = Env_BoardingRoom_BodyweightOnly
        Ctx_BoardingRoomBodyweight_RamadanPreIftar.hasPhysiologicalContext = Phys_RamadanDaytime_PreIftar

        Ctx_BoardingRoom_RamadanPostIftar = TrainingContext("Ctx_BoardingRoom_RamadanPostIftar")
        annotate(Ctx_BoardingRoom_RamadanPostIftar, "Boarding Room (Minimal Gear) — Ramadan Post-Iftar", "Konteks Kamar Kos 3x3m — Malam Pasca-Berbuka Ramadan", "Konteks pembanding pada ruang kamar kos yang sama setelah praktisi berbuka dan terhidrasi kembali.")
        Ctx_BoardingRoom_RamadanPostIftar.hasSpatialContext = Env_BoardingRoom_Minimal
        Ctx_BoardingRoom_RamadanPostIftar.hasPhysiologicalContext = Phys_RamadanPostIftar_Evening

        # Strategi Adaptasi Kontekstual (diinferensikan ke TrainingContext oleh SWRL R10a-R10f)
        adapt_specs = [
            ("Adapt_ReduceVolume30Pct", "Reduce Total Set Volume by 25-35%", "Pengurangan Volume Set 25-35%", "Mengurangi total set per sesi sekitar 30% untuk mencegah katabolisme otot dan kelelahan berlebih saat puasa kering."),
            ("Adapt_CapRPEAt7", "Cap Subjective Intensity at RPE <= 7.0 (3-4 RIR)", "Pembatasan Intensitas Maksimal RPE <= 7.0", "Menjaga 3-4 repetisi cadangan (RIR) dan menghindari kegagalan otot (muscular failure) untuk melindungi sistem saraf dan cairan tubuh."),
            ("Adapt_ExtendRestInterval120s", "Extend Inter-Set Rest to 120-180s", "Perpanjangan Istirahat Antarset 120-180 Detik", "Memperpanjang waktu jeda antarset guna menekan peningkatan suhu inti dan laju keringat selama puasa tanpa cairan."),
            ("Adapt_AvoidHighSweatMiddayWindow", "Avoid High-Glycolytic / High-Sweat Work (>3h Before Rehydration)", "Hindari Latihan Pemicu Keringat Tinggi (Jeda Berbuka > 3 Jam)", "Pada tengah hari puasa dengan jarak rehidrasi panjang, utamakan kontraksi isometrik dan tempo terkendali berbeban termal rendah."),
            ("Adapt_PreIftarModerateWindow", "Utilize Pre-Iftar Moderate Window (<=1.5h Before Rehydration)", "Pemanfaatan Jendela Moderat Pra-Berbuka (<= 1.5 Jam)", "Menjelang berbuka, sesi 30-40 menit berintensitas moderat dapat dilakukan karena rehidrasi dan protein segera tersedia saat Iftar."),
            ("Adapt_ControlledTempoLowNoise", "Enforce Controlled Eccentric Tempo (3-1-1) & Zero-Drop Acoustic Control", "Tempo Eksentrik Terkontrol (3-1-1) & Kendali Akustik Ruang Sempit", "Menggunakan tempo terkontrol tanpa lompatan atau bantingan beban guna memaksimalkan tegangan mekanis di ruang sempit tanpa menimbulkan kebisingan."),
        ]
        adaptations = []
        for aid, en, id_, desc in adapt_specs:
            a = AdaptationStrategy(aid)
            annotate(a, en, id_, desc)
            adaptations.append(a)

        # =====================================================================
        # 11. KONDISI CEDERA & PERSONA PRAKTISI
        # =====================================================================
        Injury_KneePatellofemoralPain = InjuryCondition("Injury_KneePatellofemoralPain")
        annotate(Injury_KneePatellofemoralPain, "Patellofemoral Knee Pain", "Nyeri Lutut Patellofemoral", "Kondisi sensitivitas sendi lutut yang memerlukan penghindaran fleksi lutut berbeban tinggi.")
        Injury_KneePatellofemoralPain.affectsAnatomicalJoint.append(joints["Joint_Knee"])

        Injury_LowerBackLumbarStrain = InjuryCondition("Injury_LowerBackLumbarStrain")
        annotate(Injury_LowerBackLumbarStrain, "Lumbar Lower Back Strain", "Cedera / Ketegangan Punggung Bawah (Lumbal)", "Kondisi punggung bawah yang mengontraindikasikan pembebanan aksial/geser tinggi pada tulang belakang lumbal.")
        Injury_LowerBackLumbarStrain.affectsAnatomicalJoint.append(joints["Joint_LumbarSpine"])
        Injury_LowerBackLumbarStrain.exactMatch.append("http://purl.obolibrary.org/obo/EXMO_0000365")

        Injury_ShoulderImpingement = InjuryCondition("Injury_ShoulderImpingement")
        annotate(Injury_ShoulderImpingement, "Shoulder Impingement Syndrome", "Sindrom Jepitan Bahu (Shoulder Impingement)", "Kondisi cedera rotator cuff/bahu yang mengontraindikasikan dorongan atas kepala atau beban bahu ekstrem.")
        Injury_ShoulderImpingement.affectsAnatomicalJoint.append(joints["Joint_Shoulder"])
        Injury_ShoulderImpingement.closeMatch.append("http://purl.obolibrary.org/obo/EXMO_0000361")

        Injury_WristTendonitis = InjuryCondition("Injury_WristTendonitis")
        annotate(Injury_WristTendonitis, "Wrist Tendonitis", "Tendonitis Pergelangan Tangan", "Iritasi tendon pergelangan tangan yang membatasi pembebanan hiperekstensi pergelangan.")
        Injury_WristTendonitis.affectsAnatomicalJoint.append(joints["Joint_Wrist"])

        # Individu Praktisi (4 persona uji yang mencakup kondisi normal hingga kendala ganda)
        Practitioner_Budi_GymNormal = Practitioner("Practitioner_Budi_GymNormal")
        annotate(Practitioner_Budi_GymNormal, "Budi (Intermediate Gym Practitioner, Normal State)", "Budi — Praktisi Gym Menengah (Kondisi Normal)", "Praktisi tingkat menengah dengan tujuan hipertrofi di gym komersial pada kondisi normal tanpa cedera.")
        Practitioner_Budi_GymNormal.hasExperienceLevel = Difficulty_Intermediate
        Practitioner_Budi_GymNormal.hasTrainingGoal.append(goals["Goal_MuscleHypertrophy"])
        Practitioner_Budi_GymNormal.operatesInContext = Ctx_Gym_NormalFed

        Practitioner_Rina_GymKneeInjury = Practitioner("Practitioner_Rina_GymKneeInjury")
        annotate(Practitioner_Rina_GymKneeInjury, "Rina (Beginner Gym Practitioner with Knee Pain)", "Rina — Praktisi Pemula dengan Riwayat Nyeri Lutut", "Praktisi pemula di gym komersial dengan tujuan pemeliharaan/kekuatan yang memiliki cedera lutut patellofemoral.")
        Practitioner_Rina_GymKneeInjury.hasExperienceLevel = Difficulty_Beginner
        Practitioner_Rina_GymKneeInjury.hasTrainingGoal.append(goals["Goal_StrengthMaintenance"])
        Practitioner_Rina_GymKneeInjury.hasInjuryCondition.append(Injury_KneePatellofemoralPain)
        Practitioner_Rina_GymKneeInjury.operatesInContext = Ctx_Gym_NormalFed

        Practitioner_Andi_KosRamadanMidday = Practitioner("Practitioner_Andi_KosRamadanMidday")
        annotate(Practitioner_Andi_KosRamadanMidday, "Andi (Student in 3x3m Boarding Room, Ramadan Midday, Lumbar Strain)", "Andi — Mahasiswa Kamar Kos 3x3m, Siang Ramadan, Riwayat Nyeri Punggung", "Praktisi pemula yang berlatih di kamar kos 3x3m beralat minimal pada siang hari Ramadan dengan tujuan pemeliharaan kekuatan dan riwayat ketegangan punggung bawah.")
        Practitioner_Andi_KosRamadanMidday.hasExperienceLevel = Difficulty_Beginner
        Practitioner_Andi_KosRamadanMidday.hasTrainingGoal.append(goals["Goal_StrengthMaintenance"])
        Practitioner_Andi_KosRamadanMidday.hasInjuryCondition.append(Injury_LowerBackLumbarStrain)
        Practitioner_Andi_KosRamadanMidday.operatesInContext = Ctx_BoardingRoom_RamadanMidday

        Practitioner_Fajar_KosRamadanPreIftar = Practitioner("Practitioner_Fajar_KosRamadanPreIftar")
        annotate(Practitioner_Fajar_KosRamadanPreIftar, "Fajar (Intermediate Student, Bodyweight Kos, Ramadan Pre-Iftar)", "Fajar — Praktisi Menengah Kamar Kos Tanpa Alat, Sore Pra-Berbuka Ramadan", "Praktisi menengah di kamar kos sangat sempit tanpa alat beban yang berlatih 1 jam menjelang berbuka untuk mempertahankan hipertrofi.")
        Practitioner_Fajar_KosRamadanPreIftar.hasExperienceLevel = Difficulty_Intermediate
        Practitioner_Fajar_KosRamadanPreIftar.hasTrainingGoal.append(goals["Goal_MuscleHypertrophy"])
        Practitioner_Fajar_KosRamadanPreIftar.operatesInContext = Ctx_BoardingRoomBodyweight_RamadanPreIftar

        # =====================================================================
        # 12. CONTOH PROGRAM, SESI, & RESEP FITT-VP
        # =====================================================================
        Program_GeneralFullBody_Normal = TrainingProgram("Program_GeneralFullBody_Normal")
        annotate(Program_GeneralFullBody_Normal, "General Full-Body Strength Program (Normal Fed)", "Program Latihan Kekuatan Full-Body Standar", "Program latihan kekuatan umum 3x/minggu berbasis prinsip progressive overload untuk kondisi normal.")
        Program_GeneralFullBody_Normal.hasWeeklyFrequency = 3

        Session_NormalGym_DayA = TrainingSession("Session_NormalGym_DayA")
        annotate(Session_NormalGym_DayA, "Normal Gym Session — Day A (Compound Focus)", "Sesi Gym Normal — Hari A", "Sesi latihan kekuatan standar 60 menit mencakup pola squat, dorongan horizontal, dan tarikan horizontal.")
        Session_NormalGym_DayA.designedForContext = Ctx_Gym_NormalFed
        Session_NormalGym_DayA.hasSessionDurationMin = 60
        Program_GeneralFullBody_Normal.hasTrainingSession.append(Session_NormalGym_DayA)

        def make_prescription(
            pid, label_en, label_id, ex_ind, sets, rmin, rmax, rpe, rest, tempo, hold_sec=None
        ):
            """
            Helper pembuat individu `ExercisePrescription` lengkap dengan parameter
            FITT-VP (sets, repetisi min/maks, target RPE, jeda istirahat, tempo, serta
            `hold_sec` opsional untuk latihan isometrik agar lolos kontrak SHACL T-08).
            """
            pr = ExercisePrescription(pid)
            hold_note = f", tahan isometrik {hold_sec} dtk" if hold_sec is not None else ""
            annotate(
                pr,
                label_en,
                label_id,
                f"Resep FITT-VP untuk {ex_ind.name}: {sets} set x {rmin}-{rmax} rep @ RPE {rpe}, "
                f"istirahat {rest} dtk, tempo {tempo}{hold_note}.",
            )
            pr.prescribesExerciseType = ex_ind
            pr.prescribedSets = sets
            pr.prescribedRepsMin = rmin
            pr.prescribedRepsMax = rmax
            pr.prescribedTargetRPE = float(rpe)
            pr.prescribedRestSec = rest
            pr.prescribedTempo = tempo
            if hold_sec is not None:
                pr.prescribedHoldDurationSec = int(hold_sec)
            return pr

        normal_prescriptions = [
            make_prescription("Rx_Normal_Squat", "Prescription: Barbell Back Squat (4x6-8)", "Resep: Barbell Back Squat", exercises["Ex_BarbellBackSquat"], 4, 6, 8, 8.0, 150, "2-0-1-0"),
            make_prescription("Rx_Normal_Bench", "Prescription: Barbell Bench Press (4x6-8)", "Resep: Barbell Bench Press", exercises["Ex_BarbellBenchPress"], 4, 6, 8, 8.0, 150, "2-1-1-0"),
            make_prescription("Rx_Normal_Row", "Prescription: Barbell Bent-Over Row (3x8-10)", "Resep: Barbell Bent-Over Row", exercises["Ex_BarbellBentOverRow"], 3, 8, 10, 7.5, 120, "2-0-1-1"),
        ]
        Session_NormalGym_DayA.hasPrescribedExercise = normal_prescriptions

        Program_KosRamadan_Maintenance = TrainingProgram("Program_KosRamadan_Maintenance")
        annotate(Program_KosRamadan_Maintenance, "Constrained-Space Ramadan Maintenance Program", "Program Pemeliharaan Kekuatan Ruang Sempit & Puasa Ramadan", "Program latihan adaptif 3x/minggu bervolume rendah (-30% set) dan tempo terkontrol untuk kamar kos saat siang Ramadan.")
        Program_KosRamadan_Maintenance.hasWeeklyFrequency = 3

        Session_KosRamadan_MiddayA = TrainingSession("Session_KosRamadan_MiddayA")
        annotate(Session_KosRamadan_MiddayA, "Boarding Room Ramadan Midday Maintenance Session", "Sesi Pemeliharaan Kamar Kos — Siang Ramadan", "Sesi 30 menit hening tanpa benturan dengan batas RPE <= 6.5 dan istirahat 120 detik.")
        Session_KosRamadan_MiddayA.designedForContext = Ctx_BoardingRoom_RamadanMidday
        Session_KosRamadan_MiddayA.hasSessionDurationMin = 30
        Program_KosRamadan_Maintenance.hasTrainingSession.append(Session_KosRamadan_MiddayA)

        # Catatan (T-08): Rx_KosRamadan_DeadBug diselaraskan ke rest=120 dtk (sesuai
        # Adapt_ExtendRestInterval120s), target RPE=5.0, serta prescribedHoldDurationSec=30.
        ramadan_prescriptions = [
            make_prescription("Rx_KosRamadan_FloorPress", "Prescription: Dumbbell Floor Press (2x8-10)", "Resep: Dumbbell Floor Press", exercises["Ex_DumbbellFloorPress"], 2, 8, 10, 6.5, 120, "3-1-1-0"),
            make_prescription("Rx_KosRamadan_BandRow", "Prescription: Resistance Band Seated Row (2x10-12)", "Resep: Resistance Band Seated Row", exercises["Ex_ResistanceBandSeatedRow"], 2, 10, 12, 6.0, 120, "3-1-1-1"),
            make_prescription("Rx_KosRamadan_GluteBridge", "Prescription: Glute Bridge (2x12-15)", "Resep: Glute Bridge", exercises["Ex_GluteBridge"], 2, 12, 15, 5.5, 120, "3-1-1-1"),
            make_prescription("Rx_KosRamadan_DeadBug", "Prescription: Dead Bug Isometric Hold (2x30s)", "Resep: Dead Bug Isometric Hold", exercises["Ex_DeadBugCoreHold"], 2, 1, 1, 5.0, 120, "isometric", hold_sec=30),
        ]
        Session_KosRamadan_MiddayA.hasPrescribedExercise = ramadan_prescriptions
        all_prescriptions = normal_prescriptions + ramadan_prescriptions

        # =====================================================================
        # 13. ANOTASI KELAS & PROPERTI + PENYELARASAN SKOS EKSTERNAL
        #     (Menjamin 0 pitfall OOPS! P08 & kelengkapan label dwibahasa KNF-04)
        # =====================================================================
        class_meta = [
            (ExerciseType, "Exercise Type", "Tipe Latihan", "Templat generik gerakan latihan fisik sebelum diresepkan menjadi kemunculan sesi (selaras LiFT:ExerciseType).", ["https://purl.archive.org/domain/lift/ExerciseType", "http://purl.obolibrary.org/obo/EXMO_0000017"]),
            (StrengthExercise, "Strength Exercise", "Latihan Kekuatan", "Kelas terdefinisi (defined class) untuk tipe latihan yang bertujuan meningkatkan kekuatan otot, hipertrofi, atau kepadatan tulang (selaras PACO:Strength_exercise & EXMO).", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Strength_exercise", "http://purl.obolibrary.org/obo/EXMO_0000396", "http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C154219"]),
            (BodyweightStrengthExercise, "Bodyweight Strength Exercise", "Latihan Kekuatan Berat Badan", "Kelas terdefinisi bagi latihan kekuatan yang tidak memerlukan alat eksternal.", ["http://purl.obolibrary.org/obo/EXMO_0000207"]),
            (EquipmentAssistedStrengthExercise, "Equipment-Assisted Strength Exercise", "Latihan Kekuatan Menggunakan Alat", "Kelas terdefinisi bagi latihan kekuatan yang memerlukan peralatan eksternal (beban, pita resistensi, mesin, maupun alat bantu berat badan).", []),
            (CompoundStrengthExercise, "Compound Strength Exercise", "Latihan Kekuatan Kompon (Multi-Sendi)", "Kelas terdefinisi bagi latihan kekuatan yang melibatkan dua atau lebih sendi utama.", []),
            (IsolationStrengthExercise, "Isolation Strength Exercise", "Latihan Kekuatan Isolasi (Sendi Tunggal)", "Kelas terdefinisi bagi latihan kekuatan yang memfokuskan kerja pada satu sendi utama.", []),
            (IsotonicStrengthExercise, "Isotonic Strength Exercise", "Latihan Kekuatan Isotonik", "Kelas terdefinisi bagi latihan kekuatan berkontraksi dinamis (konsentrik/eksentrik).", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Isotonic_Exercise"]),
            (IsometricStrengthExercise, "Isometric Strength Exercise", "Latihan Kekuatan Isometrik", "Kelas terdefinisi bagi latihan kekuatan berkontraksi statis tanpa perpindahan sendi.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Isometric_Exercise"]),
            (CompactSpaceExercise, "Compact Space Exercise", "Latihan Layak Ruang Terbatas", "Kelas terdefinisi OWL 2 DL untuk latihan kekuatan dengan luas lantai <= 2.5 m2, plafon <= 2.2 m, serta benturan dan kebisingan rendah.", []),
            (HighImpactOrNoisyExercise, "High-Impact or Noisy Exercise", "Latihan Berbenturan atau Bising Tinggi", "Kelas terdefinisi untuk latihan berbenturan lantai atau kebisingan tinggi yang tidak sesuai pada hunian padat.", []),
            (FastingFriendlyExercise, "Fasting-Friendly Exercise", "Latihan Ramah Puasa Kering", "Kelas terdefinisi OWL 2 DL untuk latihan kekuatan dengan RPE <= 7.0, risiko dehidrasi rendah, dan beban metabolik rendah-sedang.", []),
            (HighHydrationRiskExercise, "High Hydration-Risk Exercise", "Latihan Berisiko Dehidrasi Tinggi", "Kelas terdefinisi bagi latihan berbeban glikolitik atau risiko dehidrasi tinggi.", []),
            (MultiConstraintSafeExercise, "Multi-Constraint Safe Exercise", "Latihan Aman Multi-Kendala (Ruang Sempit & Puasa Kering)", "Irisan kelas terdefinisi CompactSpaceExercise dan FastingFriendlyExercise.", []),
            (AnatomicalStructure, "Anatomical Structure", "Struktur Anatomi", "Entitas sistem muskuloskeletal yang terlibat atau terdampak oleh latihan kekuatan.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Musculoskeletal_System_Part"]),
            (BodyRegion, "Body Region", "Regio Tubuh", "Pembagian wilayah anatomi tubuh (tubuh atas, tubuh bawah, inti).", ["https://purl.archive.org/domain/lift/BodyPart"]),
            (MuscleGroup, "Muscle or Muscle Group", "Otot atau Kelompok Otot", "Unit otot rangka yang berperan sebagai agonist, synergist, atau antagonist.", ["https://purl.archive.org/domain/lift/MuscleOrMuscleGroup", "http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Muscle"]),
            (AnatomicalJoint, "Anatomical Joint", "Sendi Anatomi", "Persendian yang menjadi titik evaluasi beban biomekanis dan kontraindikasi cedera.", []),
            (ExerciseEquipment, "Exercise Equipment", "Peralatan Latihan", "Peralatan fisik atau kategori ketiadaan alat yang digunakan untuk latihan kekuatan.", ["https://purl.archive.org/domain/lift/Equipment", "http://purl.obolibrary.org/obo/EXMO_0000013", "http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Exercise_equipment"]),
            (NoEquipment, "No Equipment", "Tanpa Alat", "Kategori latihan tanpa ketergantungan peralatan eksternal.", []),
            (PortableEquipment, "Portable Equipment", "Peralatan Portabel", "Peralatan berjejak kecil yang mudah disimpan dan digunakan di ruang domestik terbatas.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#PersonalGearEquipment"]),
            (BodyweightSupportGear, "Bodyweight Support Gear", "Perlengkapan Bantu Berat Badan", "Alat bantu ringan seperti matras, tepi elevasi, atau palang pintu.", []),
            (ElasticResistanceEquipment, "Elastic Resistance Equipment", "Peralatan Resistensi Elastis", "Pita atau tabung elastis hening tanpa beban gravitasi berisik.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Elastic_band"]),
            (CompactFreeWeight, "Compact Free Weight", "Beban Bebas Kompak", "Beban bebas berjejak ringkas seperti adjustable dumbbell dan kettlebell.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Free_weights"]),
            (HeavyOrStationaryEquipment, "Heavy or Stationary Equipment", "Peralatan Berat atau Stasioner", "Peralatan berjejak luas atau bertumpuk beban khas pusat kebugaran.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#StationaryMachineEquipment"]),
            (BarbellSystemEquipment, "Barbell & Rack Equipment", "Sistem Barbel dan Rak", "Peralatan barbel standar, bangku beban, dan kotak pliometrik.", []),
            (StationaryMachineEquipment, "Stationary Machine Equipment", "Mesin Latihan Stasioner", "Mesin beban terpandu permanen.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Weight_machine"]),
            (BiomechanicalAttribute, "Biomechanical & Qualitative Attribute", "Atribut Biomekanika & Kualitatif", "Skema nilai terkendali yang mengkualifikasi gerakan, intensitas, dan tujuan latihan.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Modifier"]),
            (MovementPattern, "Movement Pattern", "Pola Gerak Fundamental", "Klasifikasi kinematik pola gerak latihan kekuatan.", ["https://purl.archive.org/domain/lift/MovementPattern"]),
            (MuscleActionType, "Muscle Action Type", "Tipe Kontraksi Otot", "Jenis mekanisme kontraksi otot (isotonik, isometrik, isokinetik).", ["https://purl.archive.org/domain/lift/MuscleAction"]),
            (MovementComplexity, "Movement Complexity", "Kompleksitas Sendi Gerakan", "Pembedaan antara gerakan multi-sendi (compound) dan sendi tunggal (isolation).", ["https://purl.archive.org/domain/lift/ExerciseMovement"]),
            (ExerciseModality, "Exercise Modality", "Modalitas Latihan", "Kategori sumber resistensi utama suatu gerakan.", ["https://purl.archive.org/domain/lift/Modality"]),
            (DifficultyLevel, "Difficulty / Experience Level", "Tingkat Kesulitan / Pengalaman", "Skala ordinal kemahiran teknis gerakan dan praktisi.", ["https://purl.archive.org/domain/lift/Difficulty"]),
            (SeverityOrIntensityLevel, "Severity or Intensity Level", "Tingkat Intensitas / Risiko Ordinal", "Skala ordinal 3 tingkat (Low=1, Moderate=2, High=3) untuk kebisingan, benturan, metabolisme, dan risiko hidrasi.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Intensity"]),
            (TrainingGoal, "Training Goal", "Tujuan Latihan", "Sasaran adaptasi fisiologis utama yang dikejar praktisi.", []),
            (HealthOutcome, "Health Outcome", "Luaran Kesehatan & Kebugaran", "Efek fisiologis positif yang diharapkan dari aktivitas latihan.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#HealthOutcome", "http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Exercise_effect"]),
            (StrengthTrainingOutcome, "Strength Training Outcome", "Luaran Latihan Kekuatan", "Luaran spesifik berupa peningkatan kekuatan otot, hipertrofi, stabilitas inti, atau kepadatan tulang.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#StrengthFitnessHealthOutcome"]),
            (TrainingContextEntity, "Training Context Entity", "Entitas Konteks Latihan", "Lapisan abstraksi umum yang memisahkan kondisi lingkungan dan fisiologis dari definisi inti latihan.", []),
            (SpatialEnvironmentContext, "Spatial Environment Context", "Konteks Lingkungan Spasial", "Representasi umum ruang fisik latihan mencakup luas efektif, plafon, akustik, benturan, dan alat tersedia.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Location"]),
            (IndoorEnvironment, "Indoor Environment", "Lingkungan Dalam Ruangan", "Lingkungan latihan tertutup beratap dengan batasan dimensi ruang.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Indoor"]),
            (ConstrainedIndoorEnvironment, "Constrained Indoor Environment", "Lingkungan Dalam Ruangan Terbatas", "Kelas terdefinisi bagi ruang dalam ruangan dengan luas lantai efektif <= 6.0 m2 (mencakup kamar kos dan kamar hotel).", ["http://purl.obolibrary.org/obo/EXMO_0000091"]),
            (SpaciousIndoorEnvironment, "Spacious Indoor Environment", "Lingkungan Dalam Ruangan Luas", "Kelas terdefinisi bagi ruang dalam ruangan dengan luas lantai efektif > 6.0 m2.", []),
            (OutdoorEnvironment, "Outdoor Environment", "Lingkungan Luar Ruangan", "Lingkungan latihan di area terbuka.", ["http://www.semanticweb.org/hyk038/ontologies/2018/7/untitled-ontology-17#Outdoor"]),
            (PhysiologicalTemporalContext, "Physiological-Temporal Context", "Konteks Fisiologis-Temporal", "Representasi umum status metabolik, hidrasi, dan jendela waktu praktisi saat berlatih.", []),
            (FedPhysiologicalContext, "Fed Physiological Context", "Konteks Fisiologis Tidak Berpuasa (Fed)", "Kelas terdefinisi untuk kondisi tidak berpuasa.", []),
            (FastingPhysiologicalContext, "Fasting Physiological Context", "Konteks Fisiologis Berpuasa", "Kelas terdefinisi untuk kondisi berpuasa kalori.", []),
            (DryFastingDaytimeContext, "Dry Fasting Daytime Context", "Konteks Puasa Kering Siang Hari", "Kelas terdefinisi bagi kondisi puasa tanpa akses asupan cairan (mencakup puasa siang hari bulan Ramadan).", []),
            (HydratedFastingContext, "Hydrated Fasting Context", "Konteks Puasa Terhidrasi", "Kelas terdefinisi bagi puasa kalori yang tetap memperbolehkan asupan cairan.", []),
            (TrainingContext, "Composite Training Context", "Konteks Latihan Gabungan", "Situasi latihan menyeluruh yang menggabungkan konteks spasial dan konteks fisiologis-temporal.", []),
            (HighSpatialConstraintContext, "High Spatial-Constraint Context", "Konteks Berkendala Spasial Tinggi", "Kelas terdefinisi bagi konteks latihan yang terjadi pada ruang dalam ruangan terbatas.", []),
            (HighPhysiologicalConstraintContext, "High Physiological-Constraint Context", "Konteks Berkendala Fisiologis Tinggi", "Kelas terdefinisi bagi konteks latihan yang terjadi pada kondisi puasa kering.", []),
            (DualConstraintTrainingContext, "Dual-Constraint Training Context", "Konteks Berkendala Ganda (Spasial & Puasa Kering)", "Irisan kelas terdefinisi bagi konteks yang sekaligus memiliki keterbatasan ruang dan puasa kering.", []),
            (AdaptationStrategy, "FITT-VP Adaptation Strategy", "Strategi Adaptasi FITT-VP", "Modifikasi terstruktur terhadap volume, intensitas, istirahat, atau tempo akibat kendala konteks.", []),
            (PractitionerEntity, "Practitioner Entity", "Entitas Praktisi & Keselamatan", "Representasi pengguna latihan kekuatan beserta kondisi cedera muskuloskeletalnya.", []),
            (Practitioner, "Strength Training Practitioner", "Praktisi Latihan Kekuatan", "Individu yang menjalankan latihan kekuatan dengan profil pengalaman, tujuan, cedera, dan konteks aktif.", []),
            (InjuryCondition, "Musculoskeletal Injury Condition", "Kondisi Cedera Muskuloskeletal", "Kondisi cedera atau sensitivitas sendi yang memengaruhi keamanan pemilihan gerakan.", ["http://www.semanticweb.org/ontologies/2013/2/OPE.owl#Injury"]),
            (TrainingProgramEntity, "Training Program & Prescription Entity", "Entitas Program & Peresepan Latihan", "Struktur pemrograman FITT-VP terpadu untuk keterpakaian sistem rekomendasi.", ["https://purl.archive.org/domain/lift/Program", "http://purl.obolibrary.org/obo/EXMO_0000015"]),
            (TrainingProgram, "Training Program", "Program Latihan", "Rencana latihan kekuatan terstruktur dalam rentang mingguan.", ["https://purl.archive.org/domain/lift/Program", "http://purl.obolibrary.org/obo/EXMO_0000379"]),
            (TrainingSession, "Training Session", "Sesi Latihan", "Satu satuan pelaksanaan latihan dalam program yang dirancang untuk konteks tertentu.", ["https://purl.archive.org/domain/lift/Session"]),
            (ExercisePrescription, "Exercise Prescription", "Peresepan Latihan (FITT-VP)", "Spesifikasi operasional satu gerakan dalam sesi mencakup set, repetisi, RPE, istirahat, dan tempo.", ["http://purl.obolibrary.org/obo/EXMO_0000015"]),
        ]
        for cls, en, id_, desc, matches in class_meta:
            annotate(cls, en, id_, desc)
            for m_iri in matches:
                cls.closeMatch.append(m_iri)

        # Anotasi seluruh ObjectProperty & DataProperty (menjamin 0 OOPS! P08 pada properti)
        prop_meta = [
            (targetsMuscle, "targets muscle", "menargetkan otot", "Relasi umum antara latihan dan kelompok otot yang dilibatkan."),
            (targetsPrimaryMuscle, "targets primary muscle (agonist)", "menargetkan otot primer (agonist)", "Relasi ke kelompok otot penggerak utama suatu gerakan."),
            (targetsSynergistMuscle, "targets synergist muscle", "menargetkan otot sinergis", "Relasi ke kelompok otot pembantu gerak."),
            (targetsAntagonistMuscle, "targets antagonist muscle", "menargetkan otot antagonis", "Relasi ke kelompok otot penyeimbang berlawanan."),
            (isTargetedByExercise, "is targeted by exercise", "ditargetkan oleh latihan", "Relasi invers dari targetsMuscle."),
            (isPartOfBodyRegion, "is part of body region", "merupakan bagian dari regio tubuh", "Relasi mereologis otot terhadap regio anatomi tubuh."),
            (hasMuscleMember, "has muscle member", "memiliki anggota otot", "Relasi invers dari isPartOfBodyRegion."),
            (targetsBodyRegion, "targets body region", "menargetkan regio tubuh", "Relasi deduktif (property chain) dari latihan menuju regio anatomi tubuh."),
            (placesHighStressOnJoint, "places high stress on joint", "memberi beban tinggi pada sendi", "Menandai sendi yang menerima gaya tekan/geser signifikan saat gerakan dilakukan."),
            (isStressedByExercise, "is stressed by exercise", "dibebani oleh latihan", "Relasi invers dari placesHighStressOnJoint."),
            (hasMovementPattern, "has movement pattern", "memiliki pola gerak", "Menghubungkan latihan dengan pola gerak biomekanis fundamentalnya."),
            (hasMuscleAction, "has muscle action", "memiliki tipe kontraksi otot", "Menghubungkan latihan dengan mekanisme kontraksi (isotonik/isometrik/isokinetik)."),
            (hasMovementComplexity, "has movement complexity", "memiliki kompleksitas gerak", "Menghubungkan latihan dengan kompleksitas sendi (multi-sendi vs sendi tunggal)."),
            (hasModality, "has modality", "memiliki modalitas latihan", "Menghubungkan latihan dengan kategori sumber resistensi."),
            (hasDifficultyLevel, "has difficulty level", "memiliki tingkat kesulitan", "Menghubungkan latihan dengan tingkat kesulitan teknis minimal."),
            (hasImpactLevel, "has impact level", "memiliki tingkat benturan lantai", "Menilai intensitas gaya benturan gerakan terhadap lantai."),
            (hasNoiseLevel, "has noise level", "memiliki tingkat kebisingan", "Menilai potensi kebisingan gerakan pada hunian dalam ruangan."),
            (hasMetabolicDemand, "has metabolic demand", "memiliki tuntutan metabolik", "Menilai kebutuhan energi glikolitik dan laju metabolik sistemik."),
            (hasHydrationRisk, "has hydration risk", "memiliki risiko dehidrasi", "Menilai potensi kehilangan cairan melalui keringat dan beban termal."),
            (requiresPrimaryEquipment, "requires primary equipment", "memerlukan peralatan utama", "Menghubungkan latihan dengan peralatan utamanya (atau Equip_None)."),
            (isPrimaryEquipmentFor, "is primary equipment for", "merupakan peralatan utama bagi", "Relasi invers dari requiresPrimaryEquipment."),
            (supportsTrainingGoal, "supports training goal", "mendukung tujuan latihan", "Menghubungkan latihan dengan tujuan adaptasi yang didukung."),
            (hasIntendedOutcome, "has intended outcome", "memiliki luaran yang dituju", "Menghubungkan latihan dengan luaran kebugaran/kesehatan utamanya."),
            (hasAvailableEquipment, "has available equipment", "memiliki peralatan tersedia", "Daftar peralatan fisik yang tersedia pada suatu lingkungan latihan."),
            (hasSpatialContext, "has spatial context", "memiliki konteks spasial", "Menghubungkan konteks latihan gabungan dengan lingkungan fisiknya."),
            (hasPhysiologicalContext, "has physiological context", "memiliki konteks fisiologis", "Menghubungkan konteks latihan gabungan dengan status fisiologis-temporalnya."),
            (recommendsAdaptation, "recommends adaptation", "merekomendasikan strategi adaptasi", "Strategi adaptasi FITT-VP yang diinferensikan untuk konteks tertentu."),
            (satisfiesSpatialDimensionsOf, "satisfies spatial dimensions of", "memenuhi dimensi spasial dari", "Dinferensikan via SWRL R1 bila luas lantai & tinggi plafon memenuhi."),
            (satisfiesEquipmentOf, "satisfies equipment of", "memenuhi ketersediaan alat dari", "Dinferensikan via SWRL R2/R3 bila alat tersedia atau tanpa alat."),
            (satisfiesAcousticImpactOf, "satisfies acoustic and impact bounds of", "memenuhi batas akustik & benturan dari", "Dinferensikan via SWRL R4 bila kebisingan dan benturan dalam batas ruang."),
            (isSpatiallyCompatibleWith, "is spatially compatible with", "kompatibel secara spasial dengan", "Dinferensikan via SWRL R5 bila dimensi, alat, dan akustik/benturan terpenuhi."),
            (isSpatiallyIncompatibleWith, "is spatially incompatible with", "tidak kompatibel secara spasial dengan", "Diinferensikan via SWRL R6a–R6d (luas, benturan, plafon, kebisingan) serta pascapenalaran CWA untuk ketidaktersediaan peralatan."),
            (isPhysiologicallyCompatibleWith, "is physiologically compatible with", "kompatibel secara fisiologis dengan", "Dinferensikan via SWRL R7 bila RPE dan risiko hidrasi berada dalam ambang konteks."),
            (isPhysiologicallyContraindicatedIn, "is physiologically contraindicated in", "dikontraindikasikan secara fisiologis pada", "Dinferensikan via SWRL R8 bila risiko hidrasi atau intensitas melampaui batas puasa kering."),
            (isSuitableForContext, "is suitable for context", "layak untuk konteks", "Dinferensikan via SWRL R9 bila latihan kompatibel secara spasial sekaligus fisiologis."),
            (hasSuitableExercise, "has suitable exercise", "memiliki latihan yang layak", "Relasi invers dari isSuitableForContext."),
            (hasContextualSubstitute, "has contextual substitute", "memiliki substitusi kontekstual", "Dinferensikan via SWRL R11 menghubungkan latihan tak kompatibel ke pengganti aman berpola gerak & otot primer sama."),
            (isContextualSubstituteFor, "is contextual substitute for", "merupakan substitusi kontekstual bagi", "Relasi invers dari hasContextualSubstitute."),
            (hasExperienceLevel, "has experience level", "memiliki tingkat pengalaman", "Tingkat kemahiran latihan kekuatan praktisi."),
            (hasTrainingGoal, "has training goal", "memiliki tujuan latihan", "Sasaran latihan yang ingin dicapai praktisi."),
            (hasInjuryCondition, "has injury condition", "memiliki kondisi cedera", "Riwayat cedera muskuloskeletal aktif milik praktisi."),
            (affectsAnatomicalJoint, "affects anatomical joint", "memengaruhi sendi anatomi", "Menghubungkan kondisi cedera dengan sendi yang terdampak."),
            (operatesInContext, "operates in context", "berlatih pada konteks", "Konteks latihan gabungan tempat praktisi berada."),
            (isSkillAppropriateFor, "is skill-appropriate for", "sesuai tingkat kemahiran bagi", "Dinferensikan via SWRL R12 bila tingkat pengalaman praktisi >= tingkat kesulitan latihan."),
            (isContraindicatedForPractitioner, "is contraindicated for practitioner", "dikontraindikasikan bagi praktisi", "Dinferensikan via Property Chain & SWRL R13 bila latihan membebani sendi yang cedera."),
            (hasContraindicatedExercise, "has contraindicated exercise", "memiliki latihan terkontraindikasi", "Relasi invers dari isContraindicatedForPractitioner."),
            (isCandidateExerciseFor, "is candidate exercise for", "merupakan latihan kandidat bagi", "Diinferensikan via SWRL R14 (kandidat mentah OWA berdasarkan tujuan, kelayakan konteks, dan kemahiran sebelum penyaringan cedera)."),
            (hasCandidateExercise, "has candidate exercise", "memiliki latihan kandidat", "Relasi invers dari isCandidateExerciseFor (kandidat mentah OWA)."),
            (isRecommendedExerciseFor, "is recommended exercise for", "merupakan latihan direkomendasikan bagi", "Dimaterialisasi pascapenalaran (CWA SPARQL CONSTRUCT): latihan kandidat yang telah disaring dari seluruh kontraindikasi cedera untuk konsumsi langsung sistem rekomendasi Tahap 2."),
            (hasRecommendedExercise, "has recommended exercise", "memiliki latihan direkomendasikan", "Relasi invers dari isRecommendedExerciseFor (rekomendasi aman tersaring untuk Tahap 2)."),
            (hasTrainingSession, "has training session", "memiliki sesi latihan", "Menghubungkan program latihan dengan sesi-sesinya."),
            (isSessionOfProgram, "is session of program", "merupakan sesi dari program", "Relasi invers dari hasTrainingSession."),
            (hasPrescribedExercise, "has prescribed exercise", "memiliki resep gerakan", "Menghubungkan sesi latihan dengan daftar peresepan FITT-VP."),
            (prescribesExerciseType, "prescribes exercise type", "meresepkan tipe latihan", "Menghubungkan resep FITT-VP dengan tipe gerakan yang dijalankan."),
            (designedForContext, "designed for context", "dirancang untuk konteks", "Menghubungkan sesi latihan dengan konteks targetnya."),
            (sessionContainsExerciseType, "session contains exercise type", "sesi memuat tipe latihan", "Relasi deduktif (property chain) dari sesi menuju tipe gerakan."),
            # Properti data (Datatype properties)
            (requiredFloorAreaSqm, "required floor area (m2)", "kebutuhan luas lantai (m2)", "Luas lantai bebas minimum dalam meter persegi untuk melaksanakan gerakan dengan aman."),
            (requiredCeilingClearanceM, "required ceiling clearance (m)", "kebutuhan tinggi plafon (m)", "Tinggi ruang vertikal minimum dalam meter untuk gerakan."),
            (defaultRPE, "default RPE (1-10)", "RPE bawaan (1-10)", "Estimasi Rating of Perceived Exertion standar gerakan pada skala Borg CR-10."),
            (requiresNoExternalEquipment, "requires no external equipment", "tanpa peralatan eksternal", "Bernilai true bila gerakan murni berat badan tanpa peralatan eksternal."),
            (usableFloorAreaSqm, "usable floor area (m2)", "luas lantai efektif (m2)", "Luas lantai kosong bebas furnitur yang dapat dipakai berlatih dalam m2."),
            (ceilingHeightM, "ceiling height (m)", "tinggi langit-langit (m)", "Ketinggian plafon ruangan dalam meter."),
            (maxAllowedNoiseRank, "max allowed noise rank", "batas peringkat kebisingan", "Batas maksimum peringkat kebisingan ruang (1=Low, 2=Moderate, 3=High)."),
            (maxAllowedImpactRank, "max allowed impact rank", "batas peringkat benturan", "Batas maksimum peringkat benturan lantai ruang (1=Low, 2=Moderate, 3=High)."),
            (isFastingState, "is fasting state", "status berpuasa", "Bernilai true jika praktisi sedang dalam fase puasa kalori."),
            (allowsFluidIntake, "allows fluid intake", "memperbolehkan asupan cairan", "Bernilai false pada puasa kering seperti siang hari bulan Ramadan."),
            (fastingDurationHours, "fasting duration (hours)", "durasi puasa berjalan (jam)", "Lama jam puasa yang telah dijalani pada saat sesi latihan dimulai."),
            (hoursUntilRehydration, "hours until rehydration", "sisa jam menuju rehidrasi", "Sisa waktu dalam jam hingga praktisi dapat minum/berbuka kembali."),
            (recommendedMaxRPE, "recommended max RPE", "batas maksimal RPE anjuran", "Ambang batas intensitas RPE aman untuk konteks fisiologis tersebut."),
            (maxAllowedHydrationRiskRank, "max allowed hydration risk rank", "batas peringkat risiko dehidrasi", "Batas maksimum risiko dehidrasi yang diizinkan (1=Low, 2=Moderate, 3=High)."),
            (recommendedMaxSessionDurationMin, "recommended max session duration (min)", "durasi sesi maksimal anjuran (menit)", "Batas durasi sesi latihan aman dalam menit."),
            (hasSeverityRank, "has severity rank", "memiliki peringkat ordinal", "Nilai numerik ordinal (1-3) bagi tingkat keparahan/intensitas untuk perbandingan SWRL."),
            (hasLevelRank, "has level rank", "memiliki peringkat tingkat kesulitan", "Nilai numerik ordinal (1=Beginner, 2=Intermediate, 3=Advanced)."),
            (prescribedSets, "prescribed sets", "jumlah set diresepkan", "Jumlah set latihan yang diresepkan dalam sesi."),
            (prescribedRepsMin, "prescribed min repetitions", "batas bawah repetisi", "Jumlah repetisi minimum per set."),
            (prescribedRepsMax, "prescribed max repetitions", "batas atas repetisi", "Jumlah repetisi maksimum per set."),
            (prescribedTargetRPE, "prescribed target RPE", "target RPE diresepkan", "Target intensitas RPE untuk resep gerakan."),
            (prescribedRestSec, "prescribed rest interval (sec)", "interval istirahat (detik)", "Durasi jeda istirahat antarset dalam detik."),
            (prescribedTempo, "prescribed tempo", "tempo gerakan diresepkan", "Notasi tempo eksentrik-jeda-konsentrik-jeda (mis. 3-1-1-0) atau 'isometric' untuk kontraksi statis."),
            (prescribedHoldDurationSec, "prescribed isometric hold duration (sec)", "durasi tahan isometrik (detik)", "Durasi penahanan kontraksi statis dalam detik untuk preskripsi latihan isometrik."),
            (hasSessionDurationMin, "session duration (min)", "durasi sesi (menit)", "Total perkiraan durasi satu sesi latihan dalam menit."),
            (hasWeeklyFrequency, "weekly frequency", "frekuensi mingguan", "Jumlah sesi latihan per minggu dalam program."),
        ]
        for prop, en, id_, desc in prop_meta:
            annotate(prop, en, id_, desc)

        # =====================================================================
        # 14. AKSIOMA AllDifferent EKSPLISIT (Mengatasi Ketiadaan UNA di OWL)
        #     Karena OWL menganut No Unique Name Assumption (No-UNA), dua IRI
        #     berbeda bisa dianggap entitas sama oleh reasoner; AllDifferent
        #     memastikan FunctionalProperty benar-benar memicu kontradiksi jika
        #     terjadi nilai ganda.
        # =====================================================================
        AllDifferent(list(exercises.values()))
        AllDifferent(list(muscles.values()))
        AllDifferent(list(joints.values()))
        AllDifferent(list(patterns.values()))
        AllDifferent(list(goals.values()))
        AllDifferent([Region_UpperBody, Region_LowerBody, Region_Core])
        AllDifferent([Level_Low, Level_Moderate, Level_High])
        AllDifferent([Difficulty_Beginner, Difficulty_Intermediate, Difficulty_Advanced])
        AllDifferent([MuscleAction_Isotonic, MuscleAction_Isometric, MuscleAction_Isokinetic])
        AllDifferent([Complexity_MultiJoint, Complexity_SingleJoint])
        AllDifferent([
            Modality_Bodyweight, Modality_ResistanceBand, Modality_FreeWeight,
            Modality_Machine, Modality_Plyometric,
        ])
        AllDifferent([
            Equip_None, Equip_ExerciseMat, Equip_SturdyChairOrBedEdge,
            Equip_DoorframePullUpBar, Equip_ResistanceBand, Equip_AdjustableDumbbell,
            Equip_Kettlebell, Equip_BarbellAndRack, Equip_BenchPressStation,
            Equip_PlyometricBox, Equip_CableMachine, Equip_LegPressMachine,
        ])
        AllDifferent([
            Injury_KneePatellofemoralPain, Injury_LowerBackLumbarStrain,
            Injury_ShoulderImpingement, Injury_WristTendonitis,
        ])
        AllDifferent([
            Env_CommercialGym, Env_HomeGymGarage, Env_BoardingRoom_Minimal,
            Env_BoardingRoom_BodyweightOnly, Env_HotelRoom_Travel, Env_OutdoorCalisthenicsPark,
        ])
        AllDifferent([
            Phys_NormalFedHydrated, Phys_RamadanDaytime_Midday, Phys_RamadanDaytime_PreIftar,
            Phys_RamadanPostIftar_Evening, Phys_IntermittentFastingHydrated,
        ])
        AllDifferent([
            Ctx_Gym_NormalFed, Ctx_BoardingRoom_NormalFed, Ctx_BoardingRoom_RamadanMidday,
            Ctx_BoardingRoomBodyweight_RamadanPreIftar, Ctx_BoardingRoom_RamadanPostIftar,
        ])
        AllDifferent([
            Practitioner_Budi_GymNormal, Practitioner_Rina_GymKneeInjury,
            Practitioner_Andi_KosRamadanMidday, Practitioner_Fajar_KosRamadanPreIftar,
        ])
        # Kelompok individu ABox tambahan untuk cakupan penuh No-UNA (T-11)
        AllDifferent([
            Outcome_IncreasedMuscleStrength, Outcome_MuscleHypertrophy,
            Outcome_IncreasedBoneDensity, Outcome_CoreStabilityEnhancement,
        ])
        AllDifferent(adaptations)
        AllDifferent([Program_GeneralFullBody_Normal, Program_KosRamadan_Maintenance])
        AllDifferent([Session_NormalGym_DayA, Session_KosRamadan_MiddayA])
        AllDifferent(all_prescriptions)

    return world, onto


def export_ontology(world: World, onto, owl_path: Path, ttl_path: Path) -> None:
    """
    Menserialisasikan ontologi inti ke format RDF/XML (`.owl`) dan Turtle (`.ttl`).

    Proses:
      1. Mengekspor graf mentah via Owlready2 ke `.owl`.
      2. Mem-parse ulang dengan RDFLib lalu menjalankan `sanitize_blank_nodes`
         agar seluruh `rdf:nodeID` valid sebagai XML NCName (T-01).
      3. Mengikat prefix standar dan menyematkan `owl:versionIRI` demi kesetaraan
         round-trip `.owl` <-> `.ttl` (KNF-05) serta kelengkapan metadata FAIR.
    """
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    onto.save(file=str(owl_path), format="rdfxml")

    # Parse ulang dengan RDFLib, sanitasi blank node (T-01), ikat prefix, dan sematkan owl:versionIRI
    g_raw = Graph()
    g_raw.parse(str(owl_path), format="xml")
    g = sanitize_blank_nodes(g_raw)
    bind_standard_prefixes(g)

    for s in list(g.subjects(RDF.type, OWL.Ontology)):
        g.add((s, OWL.versionIRI, URIRef(VERSION_IRI)))

    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        g.serialize(destination=str(owl_path), format="pretty-xml")
    g.serialize(destination=str(ttl_path), format="turtle")


def main() -> None:
    """Membangun ontologi inti CASTO dan mengekspornya ke casto.owl serta casto.ttl."""
    world, onto = build_core_ontology()
    export_ontology(world, onto, CORE_OWL_PATH, CORE_TTL_PATH)
    print("[OK] Core CASTO OWL 2 DL ontology built:")
    print(f"     RDF/XML -> {CORE_OWL_PATH}")
    print(f"     Turtle  -> {CORE_TTL_PATH}")
    print(
        f"Classes={len(list(onto.classes()))}, "
        f"ObjProps={len(list(onto.object_properties()))}, "
        f"DataProps={len(list(onto.data_properties()))}, "
        f"Individuals={len(list(onto.individuals()))}"
    )


if __name__ == "__main__":
    main()
