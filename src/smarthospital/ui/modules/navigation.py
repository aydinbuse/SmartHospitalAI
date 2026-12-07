"""(integration.py) üzerindeki canlı hospital_graph
ve A* rota çıktısını UI şablonu için biçimlendirir.
"""

from __future__ import annotations

import logging
from typing import Any

from smarthospital.ui.modules._bridge import (
    _ensure_application_module,
    execute_scenario,
    get_application_graph,
    get_unique_graph_edges,
)

_logger = logging.getLogger(__name__)


def _comparison_rows(start_id: Any, goal_id: Any, agent_type: str) -> list[dict[str, Any]] | None:
    """Runs compare_routes (Rol 11) and turns the six algorithm results into table rows."""
    app_mod = _ensure_application_module()
    compare_routes = getattr(app_mod, "compare_routes", None) if app_mod is not None else None
    if compare_routes is None or not start_id or not goal_id:
        return None

    try:
        comparison = compare_routes(start_id, goal_id, agent_type=agent_type)
    except Exception as exc:
        _logger.warning("compare_routes calistirilamadi (%s): %s", type(exc).__name__, exc)
        return None

    rows = []
    for item in comparison["algorithms"]:
        rows.append({
            "name": item["algorithm"],
            "route": " -> ".join(item["route"]) if item["found"] else "Rota bulunamadı",
            "cost": item["cost"] if item["found"] else "-",
            "expanded": item["expanded_nodes"],
            "time_ms": item["time_ms"],
        })

    # A* must stay in the first row: the page draws the first row's route on the map
    rows.sort(key=lambda row: not row["name"].startswith("A*"))
    return rows


def get_navigation_context(
    scenario: dict[str, Any],
    app_result: dict[str, Any] | None = None,
) -> dict[str, Any]:
    result = app_result if app_result is not None else execute_scenario(scenario)
    graf = get_application_graph()

    patients = scenario.get("patients", [])
    lead_patient = patients[0] if patients else {}
    cases = result.get("cases") or []
    lead_case = next((c for c in cases if c.get("valid") and c.get("route")), None)
    selected_pid = (lead_case or {}).get("patient_id")
    route_data = (lead_case or {}).get("route") or {}
    route_nodes: list[str] = list(route_data.get("route") or [])

    raw_time = route_data.get("time_ms")
    formatted_time = round(float(raw_time), 4) if isinstance(raw_time, (int, float)) else "-"

    if route_data and route_data.get("found"):
        astar_row = {
            "name": "A*",
            "route": " -> ".join(route_nodes),
            "cost": route_data.get("cost", "-"),
            "expanded": route_data.get("expanded_nodes", "-"),
            "time_ms": formatted_time,
        }
    elif route_data:
        astar_row = {
            "name": "A*",
            "route": "Rota bulunamadı",
            "cost": "-",
            "expanded": route_data.get("expanded_nodes", "-"),
            "time_ms": formatted_time,
        }
    else:
        astar_row = {
            "name": "A*",
            "route": "Application katmanı bekleniyor",
            "cost": "-",
            "expanded": "-",
            "time_ms": "-",
        }

    algorithms = _comparison_rows(
        route_data.get("start"),
        route_data.get("goal"),
        route_data.get("agent_type") or "koordinator",
    )
    if algorithms is None:
        # compare_routes could not run: keep the A* row and show the others as waiting
        algorithms = [astar_row]
        for name in ("BFS", "DFS", "IDS", "UCS", "Greedy"):
            algorithms.append({"name": name, "route": "Karşılaştırma bekleniyor", "cost": "-", "expanded": "-", "time_ms": "-"})

    if graf is None:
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
            "algorithms": algorithms,
            "nodes_summary": [],
            "edges_summary": [],
            "vertical_edges": [],
        }

    start_id = route_data.get("start") if route_data.get("start") in graf.nodes else next(iter(graf.nodes), "triyaj")
    goal_id = route_data.get("goal") if route_data.get("goal") in graf.nodes else start_id
    start_node = graf.get_node(start_id)
    goal_node = graf.get_node(goal_id)

    nodes_summary = [
        {"id": n.id, "name": n.name, "floor": n.floor, "x": n.x, "y": n.y}
        for n in graf.nodes.values()
    ]

    edges_summary: list[dict[str, Any]] = []
    vertical_edges: list[dict[str, Any]] = []

    for e in get_unique_graph_edges(graf):
        item = {
            "from_id": e.from_node.id,
            "to_id": e.to_node.id,
            "cost": round(e.cost, 1),
        }
        if e.from_node.floor == e.to_node.floor:
            item["floor"] = e.from_node.floor
            edges_summary.append(item)
        else:
            vertical_edges.append(item)

    return {
        "lead_patient_id": selected_pid or lead_patient.get("patient_id", "-"),
        "goal_display_label": route_data.get("goal_label") or goal_node.name,
        "start_label": f"{start_node.name} (Kat {start_node.floor})",
        "goal_label": f"{goal_node.name} (Kat {goal_node.floor})",
        "sld_distance": round(graf.sld(start_id, goal_id), 2),
        "manhattan_distance": round(graf.manhattan(start_id, goal_id), 2),
        "total_nodes": len(graf.nodes),
        "physical_edges": len(edges_summary) + len(vertical_edges),
        "floor_0_count": sum(1 for n in graf.nodes.values() if n.floor == 0),
        "floor_1_count": sum(1 for n in graf.nodes.values() if n.floor == 1),
        "algorithms": algorithms,
        "nodes_summary": nodes_summary,
        "edges_summary": edges_summary,
        "vertical_edges": vertical_edges,
    }