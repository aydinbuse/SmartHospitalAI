"""(integration.py) üzerindeki canlı hospital_graph
ve A* rota çıktısını UI şablonu için biçimlendirir.
"""

from __future__ import annotations

from typing import Any

from smarthospital.ui.modules._bridge import (
    compare_routes,
    execute_scenario,
    get_map_data,
)


def _format_time(raw_time: Any) -> float | str:
    return round(float(raw_time), 4) if isinstance(raw_time, (int, float)) else "-"


def _fallback_astar_row(route_data: dict[str, Any]) -> dict[str, Any]:
    if not route_data:
        return {
            "name": "A* (SLD)",
            "route": "Application katmanı bekleniyor",
            "cost": "-",
            "expanded": "-",
            "time_ms": "-",
            "optimal": False,
            "is_lead": True,
        }
    found = bool(route_data.get("found"))
    route_nodes = list(route_data.get("route") or [])
    return {
        "name": "A* (SLD)",
        "route": " -> ".join(route_nodes) if found else "Rota bulunamadı",
        "cost": route_data.get("cost", "-") if found else "-",
        "expanded": route_data.get("expanded_nodes", "-"),
        "time_ms": _format_time(route_data.get("time_ms")),
        "optimal": found,
        "is_lead": True,
    }


def _fallback_rows(route_data: dict[str, Any]) -> list[dict[str, Any]]:
    rows = [_fallback_astar_row(route_data)]
    for name in ("BFS", "DFS", "IDS", "UCS", "Greedy"):
        rows.append({
            "name": name,
            "route": "Karşılaştırma bekleniyor",
            "cost": "-",
            "expanded": "-",
            "time_ms": "-",
            "optimal": False,
            "is_lead": False,
        })
    return rows


def _build_algorithm_rows(
    comparison: dict[str, Any] | None,
    route_data: dict[str, Any],
) -> list[dict[str, Any]]:
    raw_algorithms = (comparison or {}).get("algorithms") or []
    if not raw_algorithms:
        return _fallback_rows(route_data)

    rows: list[dict[str, Any]] = []
    for item in raw_algorithms:
        if not isinstance(item, dict):
            continue
        algo_name = str(item.get("algorithm") or "-")
        found = bool(item.get("found"))
        route_nodes = item.get("route") or []
        rows.append({
            "name": algo_name,
            "route": " -> ".join(route_nodes) if found else "Rota bulunamadı",
            "cost": item.get("cost", "-") if found else "-",
            "expanded": item.get("expanded_nodes", "-"),
            "time_ms": _format_time(item.get("time_ms")),
            "optimal": bool(item.get("optimal")),
            "is_lead": algo_name.lower().startswith("a*"),
        })
    if not rows:
        return _fallback_rows(route_data)
    # A* ilk satırda kalır; sayfadaki dolaşılan öğeler özeti ilk/A* satırını çizer (PR #30 uyumu)
    rows.sort(key=lambda row: not row["is_lead"])
    return rows


def get_navigation_context(
    scenario: dict[str, Any],
    app_result: dict[str, Any] | None = None,
) -> dict[str, Any]:
    result = app_result if app_result is not None else execute_scenario(scenario)
    map_data = get_map_data()

    patients = scenario.get("patients", [])
    lead_patient = patients[0] if patients else {}
    cases = result.get("cases") or []
    lead_case = next((c for c in cases if c.get("valid") and c.get("route")), None)
    selected_pid = (lead_case or {}).get("patient_id")
    route_data = (lead_case or {}).get("route") or {}

    if not map_data:
        return {
            "lead_patient_id": selected_pid or lead_patient.get("patient_id", "-"),
            "goal_display_label": route_data.get("goal_label") or "-",
            "start_label": "Application bekleniyor",
            "goal_label": "Application bekleniyor",
            "sld_distance": "-",
            "manhattan_distance": "-",
            "total_nodes": 0,
            "physical_edges": 0,
            "floor_0_count": 0,
            "floor_1_count": 0,
            "algorithms": _fallback_rows(route_data),
            "nodes_summary": [],
            "edges_summary": [],
            "vertical_edges": [],
        }

    nodes_summary = [n for n in (map_data.get("nodes") or []) if isinstance(n, dict)]
    node_lookup = {n.get("id"): n for n in nodes_summary if n.get("id")}
    default_start = next(iter(node_lookup), "triyaj")

    start_id = route_data.get("start") if route_data.get("start") in node_lookup else default_start
    goal_id = route_data.get("goal") if route_data.get("goal") in node_lookup else start_id

    comparison = (
        compare_routes(
            start_id,
            goal_id,
            agent_type=str(route_data.get("agent_type") or "koordinator"),
        )
        if start_id in node_lookup and goal_id in node_lookup
        else None
    )

    edges_summary: list[dict[str, Any]] = []
    vertical_edges: list[dict[str, Any]] = []
    for e in (map_data.get("edges") or []):
        if not isinstance(e, dict):
            continue
        item = {
            "from_id": e.get("from_id"),
            "to_id": e.get("to_id"),
            "cost": round(float(e.get("cost", 0.0)), 1),
        }
        if e.get("is_vertical"):
            vertical_edges.append(item)
        else:
            item["floor"] = e.get("from_floor", 0)
            edges_summary.append(item)

    start_info = (comparison or {}).get("start") or node_lookup.get(start_id) or {}
    goal_info = (comparison or {}).get("goal") or node_lookup.get(goal_id) or {}

    return {
        "lead_patient_id": selected_pid or lead_patient.get("patient_id", "-"),
        "goal_display_label": route_data.get("goal_label") or goal_info.get("name", "-"),
        "start_label": f"{start_info.get('name', start_id)} (Kat {start_info.get('floor', '-')})",
        "goal_label": f"{goal_info.get('name', goal_id)} (Kat {goal_info.get('floor', '-')})",
        "sld_distance": (comparison or {}).get("sld_distance", "-"),
        "manhattan_distance": (comparison or {}).get("manhattan_distance", "-"),
        "total_nodes": len(nodes_summary),
        "physical_edges": len(edges_summary) + len(vertical_edges),
        "floor_0_count": map_data.get(
            "floor_0_count",
            sum(1 for n in nodes_summary if n.get("floor") == 0),
        ),
        "floor_1_count": map_data.get(
            "floor_1_count",
            sum(1 for n in nodes_summary if n.get("floor") == 1),
        ),
        "algorithms": _build_algorithm_rows(comparison, route_data),
        "nodes_summary": nodes_summary,
        "edges_summary": edges_summary,
        "vertical_edges": vertical_edges,
    }