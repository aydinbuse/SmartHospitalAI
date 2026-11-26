SCENARIOS = {
    1: {
        "id": 1,
        "title": "Senaryo #1 — Standart Acil Vaka Akışı (Yer Tutucu)",
        "chart_values": [35, 58, 48, 76, 88],
    },
    2: {
        "id": 2,
        "title": "Senaryo #2 — Yoğun Bakım & Ameliyathane Çakışması (Yer Tutucu)",
        "chart_values": [65, 92, 85, 55, 72],
    },
    3: {
        "id": 3,
        "title": "Senaryo #3 — Kritik Çoklu Travma Triyajı (Yer Tutucu)",
        "chart_values": [84, 70, 95, 90, 62],
    },
}

CHART_LABELS = [
    "Acil Servis",
    "Yoğun Bakım",
    "Ameliyathane",
    "Kural / Triyaj Yükü",
    "Rota / Robot Trafiği",
]

CRITICAL_THRESHOLD = 75


def get_scenario(scenario_id: int) -> dict:
    return SCENARIOS.get(scenario_id, SCENARIOS[1])