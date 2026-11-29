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


