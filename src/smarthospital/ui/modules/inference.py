"""run_inference çıktısını UI şablonuna bağlar.
"""

from __future__ import annotations

from typing import Any

from smarthospital.ui.modules._bridge import execute_scenario


def _format_facts(facts: Any) -> list[dict[str, str]]:
    if not isinstance(facts, dict):
        return []
    formatted: list[dict[str, str]] = []
    for key, value in facts.items():
        if isinstance(value, (list, tuple)):
            val_text = ", ".join(str(v) for v in value) if value else "-"
        elif value is None:
            val_text = "Yok"
        else:
            val_text = str(value)
        formatted.append({"key": str(key), "value": val_text})
    return formatted


def get_inference_context(
    scenario: dict[str, Any],
    app_result: dict[str, Any] | None = None,
) -> dict[str, Any]:
    result = app_result if app_result is not None else execute_scenario(scenario)
    inference_cases: list[dict[str, Any]] = []
    all_steps: list[dict[str, Any]] = []

    for case in result.get("cases") or []:
        if not case.get("valid"):
            inference_cases.append({
                "patient_id": case.get("patient_id", "-"),
                "valid": False,
                "errors": list(case.get("errors") or []),
                "facts_list": [],
                "required_resource": None,
                "steps": [],
                "backward_proven": False,
                "explanation": "",
            })
            continue

        inf = case.get("inference") or {}
        steps = list(inf.get("steps") or [])
        patient_id = inf.get("patient_id") or case.get("patient_id", "-")
        for s in steps:
            all_steps.append({
                "patient_id": patient_id,
                "rule_id": s.get("rule_id", "-"),
                "if": s.get("if", "-"),
                "then": s.get("then", "-"),
                "priority": s.get("priority", "-"),
            })

        inference_cases.append({
            "patient_id": patient_id,
            "valid": True,
            "errors": [],
            "facts_list": _format_facts(inf.get("facts")),
            "required_resource": inf.get("required_resource"),
            "steps": steps,
            "backward_proven": bool(inf.get("backward_proven")),
            "explanation": inf.get("explanation") or "",
        })

    lead_inference = next((c for c in inference_cases if c["valid"]), inference_cases[0] if inference_cases else None)

    return {
        "application_connected": bool(result.get("connected")),
        "application_error": result.get("error"),
        "inference_cases": inference_cases,
        "lead_inference": lead_inference,
        "all_steps": all_steps,
    }