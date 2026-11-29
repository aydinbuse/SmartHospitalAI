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

    for rule in ranked:
        if not isinstance(rule.result, tuple) or len(rule.result) != 2:
            continue
        result_field, result_value = rule.result
        if not isinstance(result_field, str):
            continue

        if result_field not in winning_values:
            winning_values[result_field] = result_value
            selected.append(rule)
        elif result_value == winning_values[result_field]:
            selected.append(rule)

    return selected


def validate_patient_facts(facts: PatientFacts) -> list[str]:
    """Return input errors; an empty list means the facts pass validation."""
    if not isinstance(facts, dict):
        return ["Hasta verileri dict (sözlük) olmalıdır."]

    errors: list[str] = []

    for field in sorted(REQUIRED_FACT_FIELDS - facts.keys()):
        errors.append(f"Zorunlu alan eksik: {field}")

    patient_id = facts.get("patient_id")
    if "patient_id" in facts and (
        not isinstance(patient_id, str) or not patient_id.strip()
    ):
        errors.append("patient_id boş olmayan bir metin olmalıdır.")

    case_type = facts.get("case_type")
    if "case_type" in facts and (
        not isinstance(case_type, str) or case_type not in CASE_TYPES
    ):
        errors.append("case_type 'acil' veya 'planlı' olmalıdır.")

    if "age" in facts:
        age = facts["age"]
        if isinstance(age, bool) or not isinstance(age, int) or age < 0:
            errors.append("age negatif olmayan bir tam sayı olmalıdır.")

    if "symptoms" in facts:
        symptoms = facts["symptoms"]
        if not isinstance(symptoms, list):
            errors.append("symptoms bir list olmalıdır.")
        else:
            valid_names = [item for item in symptoms if isinstance(item, str)]
            if len(valid_names) != len(set(valid_names)):
                errors.append("symptoms içinde yinelenen belirti olmamalıdır.")
            for symptom in symptoms:
                if not isinstance(symptom, str):
                    errors.append(f"Belirti adı metin olmalıdır: {symptom!r}")
                elif symptom not in SUPPORTED_SYMPTOMS:
                    errors.append(f"Desteklenmeyen belirti: {symptom}")

    for field, (low, high) in INPUT_RANGES.items():
        if field not in facts:
            continue
        value = facts[field]
        if not _is_finite_number(value):
            errors.append(f"{field} sonlu bir sayı olmalıdır.")
        elif not low <= float(value) <= high:
            errors.append(f"{field} {low} ile {high} arasında olmalıdır.")

    if "planned_surgery" in facts and not isinstance(facts["planned_surgery"], bool):
        errors.append("planned_surgery True veya False olmalıdır.")

    if "required_resource" in facts:
        resource = facts["required_resource"]
        if not isinstance(resource, str) or resource not in RESOURCES:
            errors.append("required_resource tanımlı kaynak değerlerinden biri olmalıdır.")

    return errors


def validate_rules(rules: list[MedicalRule] | None = None) -> list[str]:
    """Check rule structure, condition fields, and supported operators."""
    if rules is None:
        rules = MEDICAL_RULES
    if not isinstance(rules, list):
        return ["Kural listesi list türünde olmalıdır."]

    errors: list[str] = []
    seen_ids: set[str] = set()
    known_condition_fields = (
        REQUIRED_FACT_FIELDS | OPTIONAL_FACT_FIELDS | INTERMEDIATE_FIELDS
    )

    for rule in rules:
        if not isinstance(rule, MedicalRule):
            errors.append("Her kural MedicalRule nesnesi olmalıdır.")
            continue

        rule_id = rule.id if isinstance(rule.id, str) else "<invalid-id>"
        if not isinstance(rule.id, str) or not rule.id.strip():
            errors.append("Her kuralın boş olmayan bir id değeri olmalıdır.")
        elif rule.id in seen_ids:
            errors.append(f"Yinelenen kural ID: {rule.id}")
        else:
            seen_ids.add(rule.id)

        if not isinstance(rule.conditions, list) or not rule.conditions:
            errors.append(f"{rule_id}: conditions boş olmayan bir list olmalıdır.")
        else:
            for condition in rule.conditions:
                if not isinstance(condition, tuple) or len(condition) != 3:
                    errors.append(f"{rule_id}: koşul (field, operator, value) tuple olmalıdır.")
                    continue

                field, operator, value = condition
                if not isinstance(field, str) or field not in known_condition_fields:
                    errors.append(f"{rule_id}: bilinmeyen koşul alanı.")
                    continue
                if not isinstance(operator, str) or operator not in SUPPORTED_OPERATORS:
                    errors.append(f"{rule_id}: desteklenmeyen operator.")
                    continue
                if operator == "contains":
                    if field != "symptoms" or not isinstance(value, str) or value not in SUPPORTED_SYMPTOMS:
                        errors.append(f"{rule_id}: contains yalnızca desteklenen symptoms değerleriyle kullanılmalıdır.")

        if not isinstance(rule.result, tuple) or len(rule.result) != 2:
            errors.append(f"{rule_id}: result (field, value) tuple olmalıdır.")
        else:
            result_field, result_value = rule.result
            if not isinstance(result_field, str):
                errors.append(f"{rule_id}: sonuç alanı metin olmalıdır.")
            elif result_field != "required_resource" and result_field not in INTERMEDIATE_FIELDS:
                errors.append(f"{rule_id}: bilinmeyen sonuç alanı.")
            elif result_field == "required_resource":
                if not isinstance(result_value, str) or result_value not in RESOURCES:
                    errors.append(f"{rule_id}: tanımsız required_resource değeri.")

            if (
                isinstance(result_field, str)
                and result_field in INTERMEDIATE_FIELDS
                and result_value is not True
            ):
                errors.append(f"{rule_id}: ara uyarı sonucu True olmalıdır.")

        if isinstance(rule.priority, bool) or not isinstance(rule.priority, int) or not 0 <= rule.priority <= 100:
            errors.append(f"{rule_id}: priority 0-100 arasında tam sayı olmalıdır.")

        if not isinstance(rule.description, str) or not rule.description.strip():
            errors.append(f"{rule_id}: description boş olmayan metin olmalıdır.")

    return errors


if __name__ == "__main__":
    sample_patient: PatientFacts = {
        "patient_id": "P-TEST-01",
        "case_type": "acil",
        "age": 35,
        "temperature": 38.2,
        "pulse": 105,
        "pain": 8,
        "systolic_bp": 118,
        "symptoms": ["chest_pain", "severe_breathing_difficulty"],
    }
# test  
    print("Role 7 - Medical Knowledge Base")
    print("--------------------------------")
    print(f"Number of medical rules: {len(MEDICAL_RULES)}")
    print("Rule validation:", "OK" if not validate_rules() else validate_rules())
    print("Patient facts validation:",
          "OK" if not validate_patient_facts(sample_patient)
          else validate_patient_facts(sample_patient))

