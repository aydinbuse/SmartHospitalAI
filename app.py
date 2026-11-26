from flask import Flask, render_template, request
from data.scenarios import CHART_LABELS, CRITICAL_THRESHOLD, SCENARIOS, get_scenario

app = Flask(__name__)


def get_active_scenario_id() -> int:
    raw_id = request.args.get("scenarioId", default=1, type=int)
    return raw_id if raw_id in SCENARIOS else 1


@app.route("/")
def index():
    scenario_id = get_active_scenario_id()
    scenario = get_scenario(scenario_id)
    return render_template(
        "index.html",
        active_scenario_id=scenario["id"],
        scenarios=SCENARIOS.values(),
        chart_labels=CHART_LABELS,
        chart_values=scenario["chart_values"],
        critical_threshold=CRITICAL_THRESHOLD,
    )


@app.route("/module1-peas")
def module1_peas():
    scenario_id = get_active_scenario_id()
    return render_template("module1_peas.html", active_scenario_id=scenario_id)


@app.route("/module2-navigation")
def module2_navigation():
    scenario_id = get_active_scenario_id()
    return render_template("module2_navigation.html", active_scenario_id=scenario_id)


@app.route("/module3-resource")
def module3_resource():
    scenario_id = get_active_scenario_id()
    return render_template("module3_resource.html", active_scenario_id=scenario_id)


@app.route("/module4-inference")
def module4_inference():
    scenario_id = get_active_scenario_id()
    return render_template("module4_inference.html", active_scenario_id=scenario_id)


@app.route("/module5-fuzzy")
def module5_fuzzy():
    scenario_id = get_active_scenario_id()
    return render_template("module5_fuzzy.html", active_scenario_id=scenario_id)


if __name__ == "__main__":
    app.run(debug=True)