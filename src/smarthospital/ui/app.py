import os

from flask import Flask, render_template, request
from data.scenarios import CHART_LABELS, CRITICAL_THRESHOLD, SCENARIOS, get_scenario
from modules.peas import get_peas_context
from modules.navigation import get_navigation_context

app = Flask(__name__)


def get_active_scenario_id() -> int:
    raw_id = request.args.get("scenarioId", default=1, type=int)
    return raw_id if raw_id in SCENARIOS else 1


@app.context_processor
def inject_scenario_context():
    scenario_id = get_active_scenario_id()
    scenario = get_scenario(scenario_id)
    return {
        "active_scenario_id": scenario["id"],
        "active_scenario": scenario,
    }


@app.route("/")
def index():
    scenario = get_scenario(get_active_scenario_id())
    return render_template(
        "index.html",
        scenarios=SCENARIOS.values(),
        chart_labels=CHART_LABELS,
        chart_values=scenario["chart_values"],
        critical_threshold=CRITICAL_THRESHOLD,
    )


@app.route("/module1-peas")
def module1_peas():
    scenario = get_scenario(get_active_scenario_id())
    peas_data = get_peas_context(scenario)
    return render_template("module1_peas.html", **peas_data)


@app.route("/module2-navigation")
def module2_navigation():
    scenario = get_scenario(get_active_scenario_id())
    nav_data = get_navigation_context(scenario)
    return render_template("module2_navigation.html", **nav_data)


@app.route("/module3-resource")
def module3_resource():
    return render_template("module3_resource.html")


@app.route("/module4-inference")
def module4_inference():
    return render_template("module4_inference.html")


@app.route("/module5-fuzzy")
def module5_fuzzy():
    return render_template("module5_fuzzy.html")


if __name__ == "__main__":
    is_debug = os.environ.get("FLASK_DEBUG", "").strip().lower() in {"1", "true", "yes"}
    app.run(debug=is_debug)