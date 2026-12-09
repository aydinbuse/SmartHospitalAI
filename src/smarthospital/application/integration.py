import time

from smarthospital.inference.engine.inference_and_explanation import InferenceEngine, ExplanationModule
from smarthospital.fuzzy.engine.fuzzy_triage_engine import FuzzyTriageEngine
from smarthospital.adversarial.game.hasta_adaptor import hastalardan_kaynak_uret
from smarthospital.adversarial.evaluation.senaryo_ve_gui import gui_icin_karar_analizi
from smarthospital.agent.graph.hospital_graph import HastaneGraf
from smarthospital.search.informed.a_star import a_star_search
from smarthospital.search.informed.greedy_best_first import greedy_best_first_search
from smarthospital.search.uninformed.uninformed_search import run_all_uninformed

inference_engine = InferenceEngine()
fuzzy_engine = FuzzyTriageEngine()
hospital_graph = HastaneGraf()

# Every patient starts from the triage room (same as UI navigation.py)
ROUTE_START = "triyaj"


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


def run_resource_game(patients, depth=4):
    """Patients who need a resource compete for it with Minimax / Alpha-Beta (Roles 5-6)."""
    competitors = []
    for patient in patients:
        inference = run_inference(patient)
        if not inference["valid"]:
            continue
        # A patient who needs no special resource does not compete
        if inference["required_resource"] is None:
            continue

        triage = run_triage(patient, inference["required_resource"])
        competitors.append({
            "patient_id": triage["patient_id"],
            "urgency_score": triage["urgency_score"],
            "required_resource": triage["required_resource"],
        })

    # A game needs at least 2 competitors
    if len(competitors) < 2:
        return {
            "competition": False,
            "message": "Kaynak için yarışan en az 2 hasta yok, oyun çalıştırılmadı.",
            "competitors": competitors,
        }

    # Role 5 turns patients into resources, Role 6 runs Minimax and Alpha-Beta
    resources = hastalardan_kaynak_uret(competitors)
    resource_list = []
    for resource in resources:
        resource_list.append({"isim": resource.isim, "deger": resource.deger})

    analysis = gui_icin_karar_analizi(resource_list, derinlik=depth)
    analysis["optimal_fayda_puani"] = round(analysis["optimal_fayda_puani"], 2)
    analysis["competition"] = True
    analysis["competitors"] = competitors
    return analysis


def find_destination(required_resource, triage_color):
    """Chooses the map node for the patient. Returns (node id, display name)."""
    # 1) A resource from Inference decides first (same rules as UI navigation.py)
    if required_resource is not None:
        resource = required_resource.lower()
        if "yoğun bakım" in resource or "ybu" in resource:
            return "ybu", "Yoğun Bakım"
        if "ameliyat" in resource:
            return "ameliyat1", "Ameliyathane"
        return "mudahale1", "Kırmızı Alan"

    # 2) No special resource: the fuzzy triage color decides the zone
    if triage_color in ("Kırmızı", "Turuncu"):
        return "mudahale1", "Kırmızı Alan"
    if triage_color == "Sarı":
        return "mudahale2", "Sarı Alan"
    return "bekleme", "Yeşil Alan"


def run_route(required_resource, triage_color, agent_type="koordinator"):
    """Finds the route from the triage room to the patient's destination with A* (Roles 2 and 4)."""
    goal_id, goal_label = find_destination(required_resource, triage_color)
    result = a_star_search(hospital_graph, ROUTE_START, goal_id, ajan_turu=agent_type)

    return {
        "start": ROUTE_START,
        "goal": goal_id,
        "goal_label": goal_label,
        "agent_type": agent_type,
        "found": result.bulundu,
        "route": result.rota,
        "cost": round(result.toplam_maliyet, 2),
        "expanded_nodes": result.genisletilen_dugum_sayisi,
        "time_ms": result.islem_suresi_ms,
    }


def run_case(patient, agent_type="koordinator"):
    """Runs one patient through all modules and returns one combined result for the UI."""
    inference = run_inference(patient)

    # Invalid patient data: stop before Fuzzy and the route
    if not inference["valid"]:
        return {
            "patient_id": inference["patient_id"],
            "valid": False,
            "errors": inference["errors"],
        }

    triage = run_triage(patient, inference["required_resource"])
    route = run_route(inference["required_resource"], triage["triage_color"], agent_type)

    return {
        "patient_id": inference["patient_id"],
        "valid": True,
        "errors": [],
        "inference": inference,
        "triage": triage,
        "route": route,
    }


def run_scenario(patients, depth=4, agent_type="koordinator"):
    """Runs a whole scenario: every patient one by one, then the resource game between them."""
    cases = []
    for patient in patients:
        cases.append(run_case(patient, agent_type))

    game = run_resource_game(patients, depth)

    return {
        "patient_count": len(patients),
        "cases": cases,
        "resource_game": game,
    }


def get_map_data():
    """Returns the hospital map (Role 2) as one dict for the UI."""
    nodes = []
    floor_0_count = 0
    floor_1_count = 0
    for node in hospital_graph.nodes.values():
        nodes.append({
            "id": node.id,
            "name": node.name,
            "floor": node.floor,
            "x": node.x,
            "y": node.y,
        })
        if node.floor == 0:
            floor_0_count += 1
        else:
            floor_1_count += 1

    # Each connection is stored in both directions, so we keep only one of them
    edges = []
    seen = set()
    for node_id in hospital_graph.nodes:
        for edge in hospital_graph.get_komsular(node_id):
            pair = tuple(sorted([edge.from_node.id, edge.to_node.id]))
            if pair in seen:
                continue
            seen.add(pair)
            edges.append({
                "from_id": edge.from_node.id,
                "to_id": edge.to_node.id,
                "cost": round(edge.cost, 2),
                "from_floor": edge.from_node.floor,
                "to_floor": edge.to_node.floor,
                "is_vertical": edge.from_node.floor != edge.to_node.floor,
                "is_elevator": edge.is_elevator,
            })

    return {
        "nodes": nodes,
        "edges": edges,
        "blocked_edges": hospital_graph.kapali_baglantilar(),
        "floor_0_count": floor_0_count,
        "floor_1_count": floor_1_count,
    }


def compare_routes(start, goal, agent_type="koordinator", timing_runs=1000):
    """Runs all six search algorithms (Roles 3 and 4) on the same start and goal."""
    algorithms = []

    # Role 3 (BFS, DFS, IDS, UCS) returns dicts; its time is already the average of 1000 runs
    for result in run_all_uninformed(hospital_graph, start, goal, ajan_turu=agent_type):
        algorithms.append({
            "algorithm": result["algoritma_adi"],
            "found": result["bulundu"],
            "route": result["rota"],
            "cost": round(result["toplam_maliyet"], 2),
            "expanded_nodes": result["genisletilen_dugum_sayisi"],
            "time_ms": round(result["islem_suresi_ms"], 4),
        })

    # Role 4 (Greedy, A*) returns RouteResult objects; we measure it the same way as Role 3
    for search_function in (greedy_best_first_search, a_star_search):
        start_time = time.perf_counter()
        for _ in range(timing_runs):
            result = search_function(hospital_graph, start, goal, ajan_turu=agent_type)
        average_ms = (time.perf_counter() - start_time) * 1000 / timing_runs
        algorithms.append({
            "algorithm": result.algoritma_adi,
            "found": result.bulundu,
            "route": result.rota,
            "cost": round(result.toplam_maliyet, 2),
            "expanded_nodes": result.genisletilen_dugum_sayisi,
            "time_ms": round(average_ms, 4),
        })

    # Algorithms that found the cheapest route are optimal
    found_costs = []
    for item in algorithms:
        if item["found"]:
            found_costs.append(item["cost"])
    for item in algorithms:
        item["optimal"] = bool(found_costs) and item["found"] and item["cost"] == min(found_costs)

    start_node = hospital_graph.get_node(start)
    goal_node = hospital_graph.get_node(goal)
    return {
        "start": {"id": start, "name": start_node.name, "floor": start_node.floor},
        "goal": {"id": goal, "name": goal_node.name, "floor": goal_node.floor},
        "agent_type": agent_type,
        "sld_distance": round(hospital_graph.sld(start, goal), 2),
        "manhattan_distance": round(hospital_graph.manhattan(start, goal), 2),
        "algorithms": algorithms,
    }


if __name__ == "__main__":
    from smarthospital.simulation.patient_generator import generate_patients

    scenario = run_scenario(generate_patients(6, 42))

    print("Patients:", scenario["patient_count"])
    for case in scenario["cases"]:
        if not case["valid"]:
            print(case["patient_id"], "| invalid:", case["errors"])
            continue
        print(
            case["patient_id"], "|",
            case["triage"]["triage_color"], "|",
            case["route"]["goal_label"], "|",
            " -> ".join(case["route"]["route"]),
        )

    game = scenario["resource_game"]
    print()
    print("Competition:", game["competition"])
    if game["competition"]:
        print("Recommended:", game["onerilen_kaynak"])
        print("Saving: %", game["arama_tasarrufu_yuzde"])
    else:
        print(game["message"])
