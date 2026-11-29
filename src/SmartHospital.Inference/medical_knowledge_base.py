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

