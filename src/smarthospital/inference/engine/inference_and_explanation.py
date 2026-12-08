"""
Role  8 - Inference Engine (Çıkarım Motoru) & Explanation Module (Açıklama Modülü)
ISE 315 - Smart Hospital & Triage AI
"""

from dataclasses import dataclass, field
from pathlib import Path
import sys
from typing import Any

_SRC_DIR = str(Path(__file__).resolve().parents[3])
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from smarthospital.inference.medical_knowledge_base import (
    INTERMEDIATE_FIELDS,
    MEDICAL_RULES,
    MedicalRule,
    PatientFacts,
    rank_matching_rules,
    resolve_rule_conflicts,
    validate_patient_facts,
    validate_rules,
)


@dataclass
class InferenceStep:
    step_number: int
    iteration: int
    rule_id: str
    conditions: list[tuple[str, str, Any]]
    result: tuple[str, Any]
    priority: int
    description: str


@dataclass
class InferenceResult:
    patient_id: str
    initial_facts: PatientFacts
    final_facts: PatientFacts
    matched_rules: list[MedicalRule] = field(default_factory=list)
    applied_rules: list[MedicalRule] = field(default_factory=list)
    trace: list[InferenceStep] = field(default_factory=list)
    validation_errors: list[str] = field(default_factory=list)


class InferenceEngine:
    """
    Role 8 Çıkarım Motoru:
    - İleri Zincirleme (Forward Chaining)
    - Geri Zincirleme (Backward Chaining)
    - Çakışma Çözümü (Conflict Resolution via Role 7 priority/specificity policy)
    - Açıklama Modülü (Explanation Module)
    """

    def __init__(self, rules: list[MedicalRule] | None = None) -> None:
        self.rules: list[MedicalRule] = (
            list(rules) if rules is not None else list(MEDICAL_RULES)
        )
        rule_errors = validate_rules(self.rules)
        if rule_errors:
            raise ValueError(f"Kural tabanı doğrulama hataları: {rule_errors}")

    @staticmethod
    def _evaluate_condition(
        condition: tuple[str, str, Any],
        working_memory: PatientFacts,
    ) -> bool:
        """Evaluate a single (field, operator, value) condition against working memory."""
        field_name, operator, expected_value = condition

        if field_name not in working_memory:
            return False

        actual_value = working_memory[field_name]

        if operator == "contains":
            return isinstance(actual_value, list) and expected_value in actual_value
        if operator == "==":
            return actual_value == expected_value
        if operator == "!=":
            return actual_value != expected_value

        # Numeric comparisons (<, >, <=, >=)
        if isinstance(actual_value, bool) or not isinstance(actual_value, (int, float)):
            return False
        if isinstance(expected_value, bool) or not isinstance(
            expected_value, (int, float)
        ):
            return False

        if operator == ">":
            return actual_value > expected_value
        if operator == "<":
            return actual_value < expected_value
        if operator == ">=":
            return actual_value >= expected_value
        if operator == "<=":
            return actual_value <= expected_value

        return False

    def _rule_matches(self, rule: MedicalRule, working_memory: PatientFacts) -> bool:
        """Return True if all conditions of the rule are satisfied."""
        return all(
            self._evaluate_condition(cond, working_memory)
            for cond in rule.conditions
        )

    def forward_chain(
        self,
        patient_facts: PatientFacts,
        validate_input: bool = True,
    ) -> InferenceResult:
        """
        İleri Zincirleme (Forward Chaining):
        Başlangıç gerçeklerinden yola çıkarak kuralları katmanlar halinde tetikler,
        çakışmaları çözer ve yeni çıkarımları çalışma belleğine ekler.
        """
        patient_id = str(patient_facts.get("patient_id", "UNKNOWN"))
        initial_copy: PatientFacts = dict(patient_facts)
        if "symptoms" in initial_copy and isinstance(initial_copy["symptoms"], list):
            initial_copy["symptoms"] = list(initial_copy["symptoms"])

        if validate_input:
            errors = validate_patient_facts(initial_copy)
            if errors:
                return InferenceResult(
                    patient_id=patient_id,
                    initial_facts=initial_copy,
                    final_facts=dict(initial_copy),
                    validation_errors=errors,
                )

        working_memory: PatientFacts = dict(initial_copy)
        fired_rule_ids: set[str] = set()
        field_ranks: dict[str, tuple[int, int, str]] = {}
        all_matched: list[MedicalRule] = []
        all_applied: list[MedicalRule] = []
        trace: list[InferenceStep] = []

        iteration = 0
        step_counter = 0

        while True:
            iteration += 1
            matching_in_round = [
                rule
                for rule in self.rules
                if rule.id not in fired_rule_ids
                and self._rule_matches(rule, working_memory)
            ]

            if not matching_in_round:
                break

            all_matched.extend(matching_in_round)

            # Conflict Resolution
            resolved_rules = resolve_rule_conflicts(matching_in_round)

            new_fact_added = False
            seen_results_in_round: set[tuple[str, Any]] = set()

            for rule in resolved_rules:
                fired_rule_ids.add(rule.id)
                result_field, result_value = rule.result

                if (result_field, result_value) in seen_results_in_round:
                    continue
                seen_results_in_round.add((result_field, result_value))

                rule_rank = (-rule.priority, -len(rule.conditions), rule.id)

                # Overwrite only if the new rule has higher rank than the previous one
                if result_field in working_memory:
                    if working_memory[result_field] == result_value:
                        continue
                    if (
                        result_field in field_ranks
                        and rule_rank >= field_ranks[result_field]
                    ):
                        continue

                working_memory[result_field] = result_value
                field_ranks[result_field] = rule_rank
                all_applied.append(rule)
                new_fact_added = True

                step_counter += 1
                trace.append(
                    InferenceStep(
                        step_number=step_counter,
                        iteration=iteration,
                        rule_id=rule.id,
                        conditions=list(rule.conditions),
                        result=rule.result,
                        priority=rule.priority,
                        description=rule.description,
                    )
                )

            for rule in matching_in_round:
                fired_rule_ids.add(rule.id)

            if not new_fact_added:
                break

        return InferenceResult(
            patient_id=patient_id,
            initial_facts=initial_copy,
            final_facts=working_memory,
            matched_rules=all_matched,
            applied_rules=all_applied,
            trace=trace,
        )

    def backward_chain(
        self,
        goal: tuple[str, Any],
        patient_facts: PatientFacts,
        visited_goals: set[tuple[str, Any]] | None = None,
    ) -> tuple[bool, list[MedicalRule]]:
        """
        Geri Zincirleme (Backward Chaining):
        Belirli bir hedefin (ör. ('required_resource', 'acil müdahale'))
        verilen hasta gerçekleriyle kanıtlanıp kanıtlanamayacağını kontrol eder.
        """
        if visited_goals is None:
            visited_goals = set()

        goal_field, goal_value = goal

        if goal_field in patient_facts and patient_facts[goal_field] == goal_value:
            return True, []

        if goal in visited_goals:
            return False, []
        visited_goals.add(goal)

        candidate_rules = rank_matching_rules(
            [rule for rule in self.rules if rule.result == goal]
        )

        for rule in candidate_rules:
            supporting_rules: list[MedicalRule] = []
            all_conditions_proven = True

            for cond_field, cond_op, cond_val in rule.conditions:
                if self._evaluate_condition(
                    (cond_field, cond_op, cond_val), patient_facts
                ):
                    continue

                if cond_op == "==":
                    proven, sub_rules = self.backward_chain(
                        (cond_field, cond_val),
                        patient_facts,
                        visited_goals=set(visited_goals),
                    )
                    if proven:
                        supporting_rules.extend(sub_rules)
                    else:
                        all_conditions_proven = False
                        break
                else:
                    all_conditions_proven = False
                    break

            if all_conditions_proven:
                return True, supporting_rules + [rule]

        return False, []


class ExplanationModule:
    """
    Role 8 Açıklama Modülü (Explanation Module):
    Çıkarım motorunun kararlarını hem özet hem de adım adım rapora dönüştürür.
    """

    @staticmethod
    def _filter_display_trace(trace: list[InferenceStep]) -> list[InferenceStep]:
        """Deduplicate repeated (result_field, result_value) entries in display trace."""
        displayed: list[InferenceStep] = []
        seen_results: set[tuple[str, Any]] = set()

        for step in trace:
            if step.result in seen_results:
                continue
            seen_results.add(step.result)
            displayed.append(step)

        return displayed

    @staticmethod
    def generate_explanation(
        inference_result: InferenceResult,
        detailed: bool = True,
    ) -> str:
        lines: list[str] = [
            "==================================================",
            f"AÇIKLAMA MODÜLÜ RAPORU | Hasta ID: {inference_result.patient_id}",
            "==================================================",
        ]

        if inference_result.validation_errors:
            lines.append("Giriş Verisi Doğrulama Hataları:")
            for err in inference_result.validation_errors:
                lines.append(f"  - {err}")
            return "\n".join(lines)

        if not inference_result.trace:
            lines.append("Bu hasta verileri için hiçbir kural tetiklenmedi.")
            return "\n".join(lines)

        final_resource = inference_result.final_facts.get(
            "required_resource", "Belirlenemedi (Standart değerlendirme)"
        )
        active_findings = [
            key
            for key in sorted(INTERMEDIATE_FIELDS)
            if inference_result.final_facts.get(key) is True
        ]

        lines.append("\n1. Kısa Özet:")
        lines.append(f"  - Önerilen Kaynak (required_resource): {final_resource}")
        lines.append(
            "  - Tespit Edilen Bulgular/Uyarılar: "
            + (", ".join(active_findings) if active_findings else "Yok")
        )
        lines.append(
            f"  - Uygulanan Kural Sayısı: {len(inference_result.applied_rules)}"
        )

        display_steps = ExplanationModule._filter_display_trace(inference_result.trace)
        lines.append("\n2. Çıkarım Adımları:")
        for idx, step in enumerate(display_steps, start=1):
            res_field, res_val = step.result
            if detailed:
                cond_str = " VE ".join(
                    f"{f} {op} {v}" for f, op, v in step.conditions
                )
                lines.append(
                    f"  Adım {idx} [{step.rule_id} | Öncelik: {step.priority}]: "
                    f"{res_field} = {res_val}"
                )
                lines.append(f"    Koşul   : {cond_str}")
                lines.append(f"    Gerekçe : {step.description}")
            else:
                lines.append(
                    f"  Adım {idx} [{step.rule_id}]: {step.description} -> {res_val}"
                )

        lines.append("==================================================")
        return "\n".join(lines)

    @staticmethod
    def explain_backward_goal(
        goal: tuple[str, Any],
        proven: bool,
        proof_rules: list[MedicalRule],
    ) -> str:
        goal_str = f"{goal[0]} == {goal[1]}"
        if not proven:
            return f"Geri Zincirleme: '{goal_str}' hedefi kanıtlanamadı."

        lines = [f"Geri Zincirleme: '{goal_str}' hedefi KANITLANDI."]
        if not proof_rules:
            lines.append("  - Doğrudan başlangıç hasta verilerinde mevcut.")
        else:
            for idx, rule in enumerate(proof_rules, start=1):
                lines.append(f"  {idx}. [{rule.id}] {rule.description} -> {rule.result}")
        return "\n".join(lines)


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

    engine = InferenceEngine()

    result = engine.forward_chain(sample_patient)
    print(ExplanationModule.generate_explanation(result, detailed=True))

    goal_to_check = ("required_resource", "acil müdahale")
    is_proven, chain = engine.backward_chain(goal_to_check, sample_patient)
    print(
        "\n"
        + ExplanationModule.explain_backward_goal(goal_to_check, is_proven, chain)
    )
