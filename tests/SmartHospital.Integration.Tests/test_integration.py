import os
import sys
import unittest

# This file is in tests/SmartHospital.Integration.Tests/, so we go two folders up to reach the project
PROJECT_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(PROJECT_FOLDER, "src", "SmartHospital.Application"))
sys.path.insert(0, os.path.join(PROJECT_FOLDER, "src", "SmartHospital.Simulation"))

from integration import run_case, run_scenario, run_resource_game, find_destination, hospital_graph
from patient_generator import generate_patients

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


if __name__ == "__main__":
    unittest.main()