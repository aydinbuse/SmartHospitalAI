
import sys
from pathlib import Path

# Add the source directory to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SOURCE_PATH = PROJECT_ROOT / "src" / "SmartHospital.Inference"
sys.path.insert(0, str(SOURCE_PATH))

from medical_knowledge_base import (
    MEDICAL_RULES,
    validate_rules,
    MedicalRule,
    validate_patient_facts,
    rank_matching_rules,
    resolve_rule_conflicts,
)


# --------------------------------------------------
# 1. Medical Rules Definition and Validation
# --------------------------------------------------

def test_medical_rules_are_defined():
    # Verify that the medical knowledge base contains rules.
    assert len(MEDICAL_RULES) > 0


def test_all_medical_rules_are_valid():
    # Verify that all predefined medical rules pass validation.
    errors = validate_rules()
    assert errors == [], f"Rule validation errors: {errors}"


def test_rule_ids_are_unique():
    # Ensure that every medical rule has a unique ID.
    rule_ids = [rule.id for rule in MEDICAL_RULES]
    assert len(rule_ids) == len(set(rule_ids))


def test_rule_priorities_are_in_valid_range():
    # Ensure that every rule priority is between 0 and 100.
    for rule in MEDICAL_RULES:
        assert 0 <= rule.priority <= 100


# --------------------------------------------------
# 2. Patient Facts Validation
# --------------------------------------------------

def valid_patient():
    # Return a valid patient example for validation tests.
    return {
        "patient_id": "P001",
        "case_type": "acil",
        "symptoms": ["severe_bleeding"],
        "temperature": 37,
        "pulse": 80,
        "pain": 5,
        "systolic_bp": 120,
    }


def test_valid_patient_facts_are_accepted():
    # Verify that valid patient data is accepted.
    errors = validate_patient_facts(valid_patient())
    assert errors == []


def test_missing_required_field_is_rejected():
    # Verify that missing required patient information is rejected.
    facts = valid_patient()
    del facts["temperature"]

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_unsupported_symptom_is_rejected():
    # Verify that symptoms not included in SUPPORTED_SYMPTOMS are rejected.
    facts = valid_patient()
    facts["symptoms"] = ["unknown_symptom"]

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_out_of_range_pulse_is_rejected():
    # Verify that pulse values outside the allowed range are rejected.
    facts = valid_patient()
    facts["pulse"] = 300

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_invalid_case_type_is_rejected():
    # Verify that unsupported case types are rejected.
    facts = valid_patient()
    facts["case_type"] = "unknown"

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_symptoms_must_be_a_list():
    # Verify that symptoms must be provided as a list.
    facts = valid_patient()
    facts["symptoms"] = "severe_bleeding"

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_duplicate_symptoms_are_rejected():
    # Verify that duplicate symptoms are not accepted.
    facts = valid_patient()
    facts["symptoms"] = ["chest_pain", "chest_pain"]

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_planned_surgery_must_be_boolean():
    # Verify that planned_surgery accepts only Boolean values.
    facts = valid_patient()
    facts["planned_surgery"] = "yes"

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


def test_invalid_required_resource_is_rejected():
    # Verify that unsupported required_resource values are rejected.
    facts = valid_patient()
    facts["required_resource"] = "unknown_resource"

    errors = validate_patient_facts(facts)
    assert len(errors) > 0


# --------------------------------------------------
# 3. Rule Ranking
# --------------------------------------------------

def test_higher_priority_rule_is_ranked_first():
    # Verify that a rule with higher priority is ranked first.
    rule_low = MedicalRule(
        id="R_LOW",
        conditions=[("pulse", ">", 100)],
        result=("cardiac_warning", True),
        priority=50,
        description="Low priority rule",
    )

    rule_high = MedicalRule(
        id="R_HIGH",
        conditions=[("pulse", ">", 100)],
        result=("cardiac_warning", True),
        priority=90,
        description="High priority rule",
    )

    ranked = rank_matching_rules([rule_low, rule_high])

    assert ranked[0].id == "R_HIGH"


def test_more_specific_rule_is_ranked_first():
    # When priorities are equal, verify that the rule
    # with more conditions is ranked first.
    rule_general = MedicalRule(
        id="R_GENERAL",
        conditions=[("pulse", ">", 100)],
        result=("cardiac_warning", True),
        priority=80,
        description="General rule",
    )

    rule_specific = MedicalRule(
        id="R_SPECIFIC",
        conditions=[
            ("pulse", ">", 100),
            ("chest_pain", "==", True),
        ],
        result=("cardiac_warning", True),
        priority=80,
        description="Specific rule",
    )

    ranked = rank_matching_rules([rule_general, rule_specific])
    assert ranked[0].id == "R_SPECIFIC"


def test_rule_id_breaks_ties():
    # When priority and number of conditions are equal,
    # verify that rule ID determines the order.
    rule_b = MedicalRule(
        id="R_B",
        conditions=[("pulse", ">", 100)],
        result=("cardiac_warning", True),
        priority=80,
        description="Rule B",
    )

    rule_a = MedicalRule(
        id="R_A",
        conditions=[("pulse", ">", 100)],
        result=("cardiac_warning", True),
        priority=80,
        description="Rule A",
    )

    ranked = rank_matching_rules([rule_b, rule_a])

    assert ranked[0].id == "R_A"


# --------------------------------------------------
# 4. Rule Conflict Resolution
# --------------------------------------------------

def test_conflict_resolution_keeps_highest_priority():
    # Verify that the higher-priority rule wins
    # when two rules produce different values for the same field.
    rule_low = MedicalRule(
        id="R_LOW",
        conditions=[("pulse", ">", 100)],
        result=("required_resource", "acil müdahale"),
        priority=50,
        description="Low priority rule",
    )

    rule_high = MedicalRule(
        id="R_HIGH",
        conditions=[("pulse", ">", 100)],
        result=("required_resource", "yoğun bakım yatağı"),
        priority=90,
        description="High priority rule",
    )

    resolved = resolve_rule_conflicts([rule_low, rule_high])

    assert len(resolved) == 1
    assert resolved[0].result == (
        "required_resource",
        "yoğun bakım yatağı",
    )


def test_conflict_resolution_keeps_different_result_fields():
    # Verify that rules producing results for different fields
    # can both be retained.
    rule_resource = MedicalRule(
        id="R_RESOURCE",
        conditions=[("pulse", ">", 100)],
        result=("required_resource", "acil müdahale"),
        priority=90,
        description="Resource rule",
    )

    rule_warning = MedicalRule(
        id="R_WARNING",
        conditions=[("pulse", ">", 100)],
        result=("cardiac_warning", True),
        priority=80,
        description="Warning rule",
    )

    resolved = resolve_rule_conflicts([rule_resource, rule_warning])

    result_fields = {rule.result[0] for rule in resolved}

    assert "required_resource" in result_fields
    assert "cardiac_warning" in result_fields
    assert len(resolved) == 2
