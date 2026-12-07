import unittest

from smarthospital.application.integration import (
    run_case, run_scenario, run_resource_game, find_destination, hospital_graph,
    get_map_data, compare_routes,
)
from smarthospital.simulation.patient_generator import generate_patients

CHEST_PAIN_PATIENT = {
    "patient_id": "T001",
    "case_type": "acil",
    "age": 60,
    "temperature": 38.5,
    "pulse": 120,
    "pain": 8,
    "systolic_bp": 150,
    "symptoms": ["chest_pain"],
}


class TestIntegration(unittest.TestCase):

    def test_same_patient_id_in_all_modules(self):
        case = run_case(CHEST_PAIN_PATIENT)
        self.assertEqual(case["patient_id"], "T001")
        self.assertEqual(case["inference"]["patient_id"], "T001")
        self.assertEqual(case["triage"]["patient_id"], "T001")

    def test_route_goal_exists_in_map(self):
        for patient in generate_patients(50, 1):
            case = run_case(patient)
            route = case["route"]
            self.assertIn(route["goal"], hospital_graph.nodes)
            self.assertTrue(route["found"])
            self.assertEqual(route["route"][0], "triyaj")
            self.assertEqual(route["route"][-1], route["goal"])

    def test_scenario_works_without_ui(self):
        scenario = run_scenario(generate_patients(6, 42))
        self.assertEqual(scenario["patient_count"], 6)
        self.assertEqual(len(scenario["cases"]), 6)
        self.assertIn("resource_game", scenario)

    def test_invalid_patient_returns_errors(self):
        bad_patient = {"patient_id": "BAD", "case_type": "acil", "temperature": 38.0}
        case = run_case(bad_patient)
        self.assertFalse(case["valid"])
        self.assertTrue(len(case["errors"]) > 0)

    def test_game_needs_two_competitors(self):
        game = run_resource_game([CHEST_PAIN_PATIENT])
        self.assertFalse(game["competition"])
        self.assertIn("message", game)

    def test_minimax_and_alphabeta_agree(self):
        game = run_resource_game(generate_patients(6, 42))
        self.assertTrue(game["competition"])
        self.assertTrue(game["tutarli_mi"])
        self.assertLessEqual(game["alpha_beta_dugum_sayisi"], game["minimax_dugum_sayisi"])

    def test_generated_patients_are_accepted(self):
        for patient in generate_patients(200, 7):
            case = run_case(patient)
            self.assertTrue(case["valid"], case.get("errors"))

    def test_resource_decides_before_color(self):
        goal, label = find_destination("acil müdahale", "Yeşil")
        self.assertEqual(goal, "mudahale1")
        goal, label = find_destination(None, "Yeşil")
        self.assertEqual(goal, "bekleme")

    def test_map_data_matches_graph(self):
        map_data = get_map_data()
        self.assertEqual(len(map_data["nodes"]), len(hospital_graph.nodes))
        self.assertEqual(map_data["floor_0_count"] + map_data["floor_1_count"], len(map_data["nodes"]))
        for edge in map_data["edges"]:
            self.assertIn(edge["from_id"], hospital_graph.nodes)
            self.assertIn(edge["to_id"], hospital_graph.nodes)

    def test_compare_routes_has_six_algorithms(self):
        comparison = compare_routes("giris", "hasta_oda2", timing_runs=10)
        self.assertEqual(len(comparison["algorithms"]), 6)
        for item in comparison["algorithms"]:
            self.assertTrue(item["found"])
            if item["algorithm"].startswith(("UCS", "A*")):
                self.assertTrue(item["optimal"])


if __name__ == "__main__":
    unittest.main()