"""
Role 7 - Medical Knowledge Base
ISE 315 - Smart Hospital & Triage AI
"""

from dataclasses import dataclass
from math import isfinite
from numbers import Real
from typing import Any


Condition = tuple[str, str, Any]
RuleResult = tuple[str, Any]
PatientFacts = dict[str, Any]


@dataclass
class MedicalRule:
    id: str
    conditions: list[Condition]
    result: RuleResult
    priority: int
    description: str


SUPPORTED_OPERATORS = {"==", "!=", ">", "<", ">=", "<=", "contains"}

SUPPORTED_SYMPTOMS = {
    "severe_breathing_difficulty",
    "cyanosis",
    "severe_bleeding",
    "unresponsive",
    "active_seizure",
    "facial_droop",
    "one_sided_weakness",
    "speech_difficulty",
    "chest_pain",
}

CASE_TYPES = {"acil", "planlı"}

INPUT_RANGES = {
    "temperature": (25.0, 45.0),   # Celsius
    "pulse": (20.0, 250.0),        # beats per minute
    "pain": (0.0, 10.0),           # reported pain scale
    "systolic_bp": (40.0, 300.0),  # mmHg
}

REQUIRED_FACT_FIELDS = {
    "patient_id",
    "case_type",
    "symptoms",
    "temperature",
    "pulse",
    "pain",
    "systolic_bp",
}

OPTIONAL_FACT_FIELDS = {
    "age",
    "planned_surgery",
    "required_resource",
}

INTERMEDIATE_FIELDS = {
    "bleeding_sign",
    "respiratory_sign",
    "neuro_sign",
    "stroke_sign",
    "cardiac_sign",
    "possible_shock_warning",
    "cardiac_warning",
    "respiratory_warning",
    "stroke_warning",
}


RESOURCES = {
    "acil müdahale",
    "yoğun bakım yatağı",
    "ameliyathane",
}


# Layer 1: observed symptoms -> basic facts.
LAYER1_RULES = [
    MedicalRule("R001", [("symptoms", "contains", "severe_bleeding")],
                ("bleeding_sign", True), 20,
                "Şiddetli kanama belirtisi kaydedildi."),
    MedicalRule("R002", [("symptoms", "contains", "severe_breathing_difficulty")],
                ("respiratory_sign", True), 20,
                "Şiddetli solunum sıkıntısı belirtisi kaydedildi."),
    MedicalRule("R003", [("symptoms", "contains", "cyanosis")],
                ("respiratory_sign", True), 20,
                "Siyanoz solunum açısından uyarı işareti olarak kaydedildi."),
    MedicalRule("R004", [("symptoms", "contains", "unresponsive")],
                ("neuro_sign", True), 20,
                "Yanıtsız olma durumu nörolojik uyarı işareti olarak kaydedildi."),
    MedicalRule("R005", [("symptoms", "contains", "active_seizure")],
                ("neuro_sign", True), 20,
                "Aktif nöbet nörolojik uyarı işareti olarak kaydedildi."),
    MedicalRule("R006", [("symptoms", "contains", "facial_droop")],
                ("stroke_sign", True), 20,
                "Yüzde ani asimetri inme açısından uyarı işareti olarak kaydedildi."),
    MedicalRule("R007", [("symptoms", "contains", "one_sided_weakness")],
                ("stroke_sign", True), 20,
                "Tek taraflı güçsüzlük inme açısından uyarı işareti olarak kaydedildi."),
    MedicalRule("R008", [("symptoms", "contains", "speech_difficulty")],
                ("stroke_sign", True), 20,
                "Konuşma güçlüğü inme açısından uyarı işareti olarak kaydedildi."),
    MedicalRule("R009", [("symptoms", "contains", "chest_pain")],
                ("cardiac_sign", True), 20,
                "Göğüs ağrısı kardiyak değerlendirme gerektiren bir belirti olarak kaydedildi."),
]


# Layer 2: combine basic facts and vital signs into warning facts.
LAYER2_RULES = [
    MedicalRule("R010", [("bleeding_sign", "==", True),
                         ("systolic_bp", "<", 90)],
                ("possible_shock_warning", True), 60,
                "Kanama belirtisi ve düşük sistolik tansiyon birlikte olduğundan olası dolaşım şoku açısından acil değerlendirme uyarısı oluşturuldu; tanı konulmaz."),
    MedicalRule("R011", [("cardiac_sign", "==", True),
                         ("pulse", ">", 100)],
                ("cardiac_warning", True), 50,
                "Göğüs ağrısı ve hızlı nabız birlikte olduğundan kardiyak değerlendirme uyarısı oluşturuldu."),
    MedicalRule("R012", [("cardiac_sign", "==", True),
                         ("systolic_bp", "<", 90)],
                ("cardiac_warning", True), 55,
                "Göğüs ağrısı ve düşük sistolik tansiyon birlikte olduğundan kardiyak değerlendirme uyarısı oluşturuldu."),
    MedicalRule("R013", [("respiratory_sign", "==", True),
                         ("pulse", ">", 110)],
                ("respiratory_warning", True), 55,
                "Solunum belirtisi ve hızlı nabız birlikte olduğundan acil solunum değerlendirme uyarısı oluşturuldu."),
    MedicalRule("R014", [("stroke_sign", "==", True)],
                ("stroke_warning", True), 60,
                "İnme ile ilişkili belirtilerden en az biri bulunduğundan acil nörolojik değerlendirme uyarısı oluşturuldu."),
]


# Layer 3: suggest a response resource. 
LAYER3_RESOURCE_RULES = [
    MedicalRule("R015", [("neuro_sign", "==", True)],
                ("required_resource", "acil müdahale"), 100,
                "Nörolojik uyarı işareti için acil müdahale ekibi önerildi."),
    MedicalRule("R016", [("possible_shock_warning", "==", True)],
                ("required_resource", "acil müdahale"), 95,
                "Olası şok uyarısında acil müdahale ekibi önerildi; bu kural ameliyat veya yoğun bakım yatışı kararı vermez."),
    MedicalRule("R017", [("cardiac_warning", "==", True)],
                ("required_resource", "acil müdahale"), 90,
                "Kardiyak uyarı için acil değerlendirme ekibi önerildi."),
    MedicalRule("R018", [("respiratory_warning", "==", True)],
                ("required_resource", "acil müdahale"), 90,
                "Solunum uyarısı için acil müdahale ekibi önerildi."),
    MedicalRule("R019", [("stroke_warning", "==", True)],
                ("required_resource", "acil müdahale"), 90,
                "İnme uyarısı için acil müdahale ekibi önerildi."),
    MedicalRule("R020", [("bleeding_sign", "==", True)],
                ("required_resource", "acil müdahale"), 70,
                "Kanama belirtisi için acil müdahale ekibi önerildi."),
    MedicalRule("R021", [("respiratory_sign", "==", True)],
                ("required_resource", "acil müdahale"), 70,
                "Solunum belirtisi için acil müdahale ekibi önerildi."),
    MedicalRule("R022", [("cardiac_sign", "==", True)],
                ("required_resource", "acil müdahale"), 70,
                "Göğüs ağrısı için acil değerlendirme ekibi önerildi."),
    MedicalRule("R023", [("systolic_bp", "<", 90)],
                ("required_resource", "acil müdahale"), 75,
                "Sistolik tansiyon 90 mmHg'nin altında olduğundan, kanama belirtisi olmasa da acil klinik değerlendirme ekibi önerildi; bu kural tek başına tanı koymaz."),
    MedicalRule("R024", [("planned_surgery", "==", True)],
                ("required_resource", "ameliyathane"), 40,
                "Planlanmış cerrahi işlem bilgisi bulunduğundan ameliyathane kaynağı önerildi."),
]


MEDICAL_RULES: list[MedicalRule] = (
    LAYER1_RULES + LAYER2_RULES + LAYER3_RESOURCE_RULES
)


def _is_finite_number(value: Any) -> bool:
    return (
        isinstance(value, Real)
        and not isinstance(value, bool)
        and isfinite(float(value))
    )


def rank_matching_rules(matching_rules: list[MedicalRule]) -> list[MedicalRule]:
    """Higher priority, then more specific conditions, then lower rule ID."""
    return sorted(
        matching_rules,
        key=lambda rule: (-rule.priority, -len(rule.conditions), rule.id),
    )


def resolve_rule_conflicts(matching_rules: list[MedicalRule]) -> list[MedicalRule]:
    """Keep the highest-ranked rule for each result field."""
    ranked = rank_matching_rules(matching_rules)
    selected: list[MedicalRule] = []
    winning_values: dict[str, Any] = {}

