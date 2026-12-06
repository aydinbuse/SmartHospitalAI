import os
import sys

# This file is in src/SmartHospital.Application/, so we go one folder up to reach src/
SRC_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Inference (Roles 7-8)
sys.path.insert(0, os.path.join(SRC_FOLDER, "SmartHospital.Inference", "Engine"))
from inference_and_explanation import InferenceEngine, ExplanationModule

# Fuzzy (Role 9)
sys.path.insert(0, os.path.join(SRC_FOLDER, "SmartHospital.Fuzzy"))
from Engine.fuzzy_triage_engine import FuzzyTriageEngine

inference_engine = InferenceEngine()
fuzzy_engine = FuzzyTriageEngine()


def run_inference(patient):
    """Runs forward chaining, then checks the result with backward chaining."""
    result = inference_engine.forward_chain(patient)

    # Invalid patient data: return the errors and stop
    if result.validation_errors:
        return {
            "patient_id": result.patient_id,
            "valid": False,
            "errors": result.validation_errors,
        }

    # Fired rules, as simple text for the UI
    steps = []
    for step in result.trace:
        conditions = []
        for field_name, operator, value in step.conditions:
            conditions.append(f"{field_name} {operator} {value}")
        steps.append({
            "rule_id": step.rule_id,
            "if": " AND ".join(conditions),
            "then": f"{step.result[0]} = {step.result[1]}",
            "priority": step.priority,
        })

    required_resource = result.final_facts.get("required_resource")

    # Backward chaining: can we prove the same result from the other direction?
    backward_proven = False
    if required_resource is not None:
        goal = ("required_resource", required_resource)
        backward_proven, proof_rules = inference_engine.backward_chain(goal, patient)

    return {
        "patient_id": result.patient_id,
        "valid": True,
        "errors": [],
        "facts": result.final_facts,
        "required_resource": required_resource,
        "steps": steps,
        "backward_proven": backward_proven,
        "explanation": ExplanationModule.generate_explanation(result),
    }


def run_triage(patient, required_resource):
    """Calculates the fuzzy urgency score of a patient (Role 9)."""
    result = fuzzy_engine.evaluate(
        patient["patient_id"],
        patient["case_type"],
        required_resource,
        patient["temperature"],
        patient["pulse"],
        patient["pain"],
        patient["systolic_bp"],
    )
    return result.to_full_dict()


if __name__ == "__main__":
    test_patient = {
        "patient_id": "P001",
        "case_type": "acil",
        "age": 60,
        "temperature": 38.5,
        "pulse": 120,
        "pain": 8,
        "systolic_bp": 150,
        "symptoms": ["chest_pain"],
    }

    inference = run_inference(test_patient)
    print("Required resource:", inference["required_resource"])
    print("Backward proven:", inference["backward_proven"])

    triage = run_triage(test_patient, inference["required_resource"])
    print("Urgency score:", triage["urgency_score"])
    print("Urgency level:", triage["urgency_level"])
    print("Triage color:", triage["triage_color"])
    for rule in triage["rule_trace"]:
        print("Fuzzy rule:", rule["rule"], "| strength:", rule["firing_strength"])
