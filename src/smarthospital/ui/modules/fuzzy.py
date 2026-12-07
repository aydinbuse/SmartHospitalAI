"""run_triage (Rol 9 to_full_dict) çıktısını UI şablonuna bağlar.
"""
from __future__ import annotations

from typing import Any

from smarthospital.ui.modules._bridge import execute_scenario


def _format_memberships(raw_memberships: Any) -> list[dict[str, str]]:
    if not isinstance(raw_memberships, dict):
        return []
    rows: list[dict[str, str]] = []
    for metric, sets in raw_memberships.items():
        if isinstance(sets, dict):
            active = [f"{k}: {v:.2f}" if isinstance(v, (int, float)) else f"{k}: {v}" for k, v in sets.items() if v]
            summary = ", ".join(active) if active else "-"
        else:
            summary = str(sets)
        rows.append({"metric": str(metric), "summary": summary})
    return rows


def _format_rule_trace(raw_trace: Any) -> list[str]:
    if not isinstance(raw_trace, list):
        return []
    formatted: list[str] = []
    for item in raw_trace:
        if isinstance(item, dict):
            rule_id = item.get("rule_id") or item.get("rule") or ""
            strength = item.get("strength") or item.get("weight") or item.get("activation")
            label = item.get("output") or item.get("then") or item.get("description") or str(item)
            part = f"{rule_id}: {label}" if rule_id else str(label)
            if isinstance(strength, (int, float)):
                part = f"{part} ({strength:.2f})"
            formatted.append(part)
        else:
            formatted.append(str(item))
    return formatted


def get_fuzzy_context(
    scenario: dict[str, Any],
    app_result: dict[str, Any] | None = None,
) -> dict[str, Any]:
    result = app_result if app_result is not None else execute_scenario(scenario)
    triage_cases: list[dict[str, Any]] = []

    for case in result.get("cases") or []:
        if not case.get("valid"):
            triage_cases.append({
                "patient_id": case.get("patient_id", "-"),
                "valid": False,
                "errors": list(case.get("errors") or []),
            })
            continue

        triage = case.get("triage") or {}
        triage_cases.append({
            "patient_id": triage.get("patient_id") or case.get("patient_id", "-"),
            "valid": True,
            "errors": [],
            "urgency_score": triage.get("urgency_score", "-"),
            "urgency_level": triage.get("urgency_level", "-"),
            "triage_color": triage.get("triage_color", "-"),
            "case_type": triage.get("case_type", "-"),
            "required_resource": triage.get("required_resource") or "Genel Takip",
            "memberships": _format_memberships(triage.get("input_memberships")),
            "rule_trace": _format_rule_trace(triage.get("rule_trace")),
            "clipped_outputs": triage.get("clipped_outputs") or {},
        })

    lead_triage = next((c for c in triage_cases if c.get("valid")), triage_cases[0] if triage_cases else None)

    return {
        "application_connected": bool(result.get("connected")),
        "application_error": result.get("error"),
        "triage_cases": triage_cases,
        "lead_triage": lead_triage,
    }
