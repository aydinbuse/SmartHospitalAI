from __future__ import annotations

from typing import Any

from smarthospital.ui.modules._bridge import execute_scenario, get_application_graph


def _collect_edges(graf: Any) -> list[Any]:
    adjacency = getattr(graf, "_adjacency", None)
    if isinstance(adjacency, dict):
        return [e for edge_list in adjacency.values() for e in edge_list]
    collected: list[Any] = []
    for node_id in graf.nodes:
        collected.extend(graf.get_komsular(node_id))
    return collected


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

    algorithms = [
        astar_row,
        {"name": "BFS", "route": "Rol 3 dosya yerleşimi bekleniyor", "cost": "-", "expanded": "-", "time_ms": "-"},
        {"name": "DFS / IDS", "route": "Rol 3 dosya yerleşimi bekleniyor", "cost": "-", "expanded": "-", "time_ms": "-"},
        {"name": "UCS", "route": "Rol 3 dosya yerleşimi bekleniyor", "cost": "-", "expanded": "-", "time_ms": "-"},
        {"name": "Greedy", "route": "Rol 3 dosya yerleşimi bekleniyor", "cost": "-", "expanded": "-", "time_ms": "-"},
    ]

    if graf is None:
        return {
            "application_connected": bool(result.get("connected")),
            "live_graph_active": False,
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
        {
            "id": n.id,
            "name": n.name,
            "floor": n.floor,
            "x": n.x,
            "y": n.y,
            "type_label": n.node_type.value,
        }
        for n in graf.nodes.values()
    ]

    seen_edges: set[tuple[str, str]] = set()
    edges_summary: list[dict[str, Any]] = []
    vertical_edges: list[dict[str, Any]] = []

    for e in _collect_edges(graf):
        from_id = e.from_node.id
        to_id = e.to_node.id
        pair = tuple(sorted((from_id, to_id)))
        if pair in seen_edges:
            continue
        seen_edges.add(pair)

        item = {
            "from_id": from_id,
            "to_id": to_id,
            "cost": round(e.cost, 1),
        }
        if e.from_node.floor == e.to_node.floor:
            item["floor"] = e.from_node.floor
            edges_summary.append(item)
        else:
            vertical_edges.append(item)

    return {
        "application_connected": bool(result.get("connected")),
        "live_graph_active": True,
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