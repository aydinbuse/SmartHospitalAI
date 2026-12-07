import os

from flask import Flask, g, render_template, request

from smarthospital.ui.data.scenarios import CHART_LABELS, CRITICAL_THRESHOLD, SCENARIOS, get_scenario
from smarthospital.ui.modules._bridge import execute_scenario
from smarthospital.ui.modules.fuzzy import get_fuzzy_context
from smarthospital.ui.modules.inference import get_inference_context
from smarthospital.ui.modules.minimax import get_minimax_context
from smarthospital.ui.modules.navigation import get_navigation_context
from smarthospital.ui.modules.peas import get_peas_context

app = Flask(__name__)


def get_active_scenario_id() -> int:
    raw_id = request.args.get("scenarioId", default=1, type=int)
    return raw_id if raw_id in SCENARIOS else 1


def get_active_seed() -> int | None:
    raw_seed = request.args.get("seed", default=None, type=int)
    if raw_seed is None:
        return None
    return max(1, min(99999, raw_seed))


def _enrich_patients_from_cases(scenario: dict, app_result: dict) -> None:
    by_id = {
        c.get("patient_id"): c
        for c in (app_result.get("cases") or [])
        if c.get("valid") and c.get("patient_id")
    }
    for p in scenario.get("patients") or []:
        case = by_id.get(p.get("patient_id"))
        if not case:
            continue
        triage = case.get("triage") or {}
        inference = case.get("inference") or {}
        if triage.get("urgency_score") is not None:
            p["urgency_score"] = triage.get("urgency_score")
        resource = inference.get("required_resource") or triage.get("required_resource")
        if resource:
            p["required_resource"] = resource


def get_request_execution() -> tuple[dict, dict]:
    if not hasattr(g, "_scenario_ctx"):
        scenario_id = get_active_scenario_id()
        seed = get_active_seed()
        scenario = get_scenario(scenario_id, seed=seed)
        app_result = execute_scenario(scenario)
        if app_result.get("connected"):
            _enrich_patients_from_cases(scenario, app_result)
        g._scenario_ctx = (scenario, app_result)
    return g._scenario_ctx


@app.after_request
def add_security_headers(response):
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    return response


@app.context_processor
def inject_scenario_context():
    scenario, _ = get_request_execution()
    return {
        "active_scenario_id": scenario["id"],
        "active_seed": scenario.get("seed"),
        "active_scenario": scenario,
    }


def _compute_chart_values(scenario: dict, app_result: dict) -> list[int]:
    if not app_result.get("connected"):
        return list(scenario.get("chart_values") or [0, 0, 0, 0, 0])

    cases = [c for c in (app_result.get("cases") or []) if c.get("valid")]
    if not cases:
        return list(scenario.get("chart_values") or [0, 0, 0, 0, 0])

    scores = [int(round((c.get("triage") or {}).get("urgency_score", 0))) for c in cases]
    max_score = max(scores)
    avg_score = round(sum(scores) / len(scores))

    def _unit_score(keyword: str, fallback: int) -> int:
        matched = [
            int(round((c.get("triage") or {}).get("urgency_score", 0)))
            for c in cases
            if keyword in str((c.get("inference") or {}).get("required_resource") or "").lower()
        ]
        return max(matched) if matched else fallback

    route_costs = [
        min(100, int(round(float((c.get("route") or {}).get("cost", 0)) * 1.4)))
        for c in cases
        if (c.get("route") or {}).get("found")
    ]
    base = scenario.get("chart_values") or [avg_score, avg_score, avg_score, avg_score, 50]
    return [
        max_score,
        _unit_score("yoğun bakım", int(base[1])),
        _unit_score("ameliyat", int(base[2])),
        _unit_score("acil", int(base[3])),
        max(route_costs) if route_costs else int(base[4]),
    ]


@app.route("/")
def index():
    scenario, app_result = get_request_execution()
    return render_template(
        "index.html",
        scenarios=SCENARIOS.values(),
        chart_labels=CHART_LABELS,
        chart_values=_compute_chart_values(scenario, app_result),
        critical_threshold=CRITICAL_THRESHOLD,
    )


@app.route("/module1-peas")
def module1_peas():
    scenario, app_result = get_request_execution()
    peas_data = get_peas_context(scenario, app_result=app_result)
    return render_template("module1_peas.html", **peas_data)


@app.route("/module2-navigation")
def module2_navigation():
    scenario, app_result = get_request_execution()
    nav_data = get_navigation_context(scenario, app_result=app_result)
    return render_template("module2_navigation.html", **nav_data)


@app.route("/module3-resource")
def module3_resource():
    scenario, app_result = get_request_execution()
    minimax_data = get_minimax_context(scenario, app_result=app_result)
    return render_template("module3_resource.html", **minimax_data)


@app.route("/module4-inference")
def module4_inference():
    scenario, app_result = get_request_execution()
    inference_data = get_inference_context(scenario, app_result=app_result)
    return render_template("module4_inference.html", **inference_data)


@app.route("/module5-fuzzy")
def module5_fuzzy():
    scenario, app_result = get_request_execution()
    fuzzy_data = get_fuzzy_context(scenario, app_result=app_result)
    return render_template("module5_fuzzy.html", **fuzzy_data)


if __name__ == "__main__":
    is_debug = os.environ.get("FLASK_DEBUG", "").strip().lower() in {"1", "true", "yes"}
    app.run(debug=is_debug)
