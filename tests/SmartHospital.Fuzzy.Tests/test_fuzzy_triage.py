import unittest

from smarthospital.fuzzy.membership.fuzzy_set import FuzzySet
from smarthospital.fuzzy.membership.triage_variables import TriageVariables
from smarthospital.fuzzy.rules.fuzzy_rule_base import FuzzyRuleBase
from smarthospital.fuzzy.defuzzification.centroid_defuzzifier import CentroidDefuzzifier
from smarthospital.fuzzy.engine.fuzzy_triage_engine import FuzzyTriageEngine


class TestMembershipFunctions(unittest.TestCase):
    def test_trapezoid_membership_points(self):
        fs = FuzzySet("Test", 10.0, 20.0, 30.0, 40.0)
        self.assertEqual(fs.calculate_membership(5.0), 0.0)
        self.assertEqual(fs.calculate_membership(10.0), 0.0)
        self.assertAlmostEqual(fs.calculate_membership(15.0), 0.5)
        self.assertEqual(fs.calculate_membership(20.0), 1.0)
        self.assertEqual(fs.calculate_membership(25.0), 1.0)
        self.assertEqual(fs.calculate_membership(30.0), 1.0)
        self.assertAlmostEqual(fs.calculate_membership(35.0), 0.5)
        self.assertEqual(fs.calculate_membership(40.0), 0.0)
        self.assertEqual(fs.calculate_membership(45.0), 0.0)

    def test_left_shoulder_boundary(self):
        fs = FuzzySet("Low", 0.0, 0.0, 15.0, 30.0)
        self.assertEqual(fs.calculate_membership(0.0), 1.0)
        self.assertAlmostEqual(fs.calculate_membership(22.5), 0.5)
        self.assertEqual(fs.calculate_membership(30.0), 0.0)

    def test_out_of_range_clamping(self):
        variables = TriageVariables()

        low_temp = variables.body_temperature.fuzzify(25.0)
        self.assertEqual(low_temp["Hypothermia"], 1.0)
        self.assertEqual(low_temp["Normal"], 0.0)

        high_temp = variables.body_temperature.fuzzify(45.0)
        self.assertEqual(high_temp["HighFever"], 1.0)
        self.assertEqual(high_temp["Normal"], 0.0)


class TestRuleBaseAndDefuzzification(unittest.TestCase):
    def test_rule_base_completeness(self):
        rule_base = FuzzyRuleBase()
        self.assertEqual(len(rule_base.rules), 108)
        valid_outputs = {"Low", "Medium", "High", "Critical"}
        for rule in rule_base.rules:
            self.assertIn(rule.urgency_output, valid_outputs)

    def test_centroid_zero_membership_safety(self):
        variables = TriageVariables()
        defuzzifier = CentroidDefuzzifier()
        empty_clips = {"Low": 0.0, "Medium": 0.0, "High": 0.0, "Critical": 0.0}
        self.assertEqual(
            defuzzifier.defuzzify(variables.urgency_score, empty_clips), 0.0
        )


class TestFuzzyTriageEngine(unittest.TestCase):
    def setUp(self):
        self.engine = FuzzyTriageEngine()

    def test_reference_high_urgency_case(self):
        result = self.engine.evaluate(
            patient_id="P-001",
            case_type="acil",
            required_resource="yoğun bakım yatağı",
            temperature=38.5,
            pulse=105,
            pain=5,
            systolic_bp=132,
        )

        self.assertEqual(result.urgency_score, 71.33)
        self.assertEqual(result.urgency_level, "High")
        self.assertEqual(result.triage_color, "Turuncu")
        self.assertEqual(len(result.rule_trace), 2)
        self.assertAlmostEqual(result.clipped_outputs["High"], 0.3)
        self.assertAlmostEqual(result.clipped_outputs["Critical"], 0.1)

    def test_planned_low_urgency_case(self):
        result = self.engine.evaluate(
            patient_id="P-002",
            case_type="planlı",
            required_resource="ameliyathane",
            temperature=36.7,
            pulse=76,
            pain=2,
            systolic_bp=118,
        )

        self.assertEqual(result.urgency_score, 11.64)
        self.assertEqual(result.urgency_level, "Low")
        self.assertEqual(result.triage_color, "Yeşil")

    def test_medium_urgency_case(self):
        result = self.engine.evaluate(
            patient_id="P-003",
            case_type="acil",
            required_resource="acil müdahale",
            temperature=38.5,
            pulse=75,
            pain=5,
            systolic_bp=115,
        )

        self.assertAlmostEqual(result.urgency_score, 40.0)
        self.assertEqual(result.urgency_level, "Medium")
        self.assertEqual(result.triage_color, "Sarı")

    def test_critical_urgency_case(self):
        result = self.engine.evaluate(
            patient_id="P-004",
            case_type="acil",
            required_resource="yoğun bakım yatağı",
            temperature=40.5,
            pulse=145,
            pain=9,
            systolic_bp=75,
        )

        self.assertGreaterEqual(result.urgency_score, 75.0)
        self.assertEqual(result.urgency_level, "Critical")
        self.assertEqual(result.triage_color, "Kırmızı")

    def test_output_contracts(self):
        result = self.engine.evaluate(
            patient_id="P-005",
            case_type="acil",
            required_resource="ameliyathane",
            temperature=38.5,
            pulse=105,
            pain=5,
            systolic_bp=132,
        )

        game_dict = result.to_game_dict()
        self.assertEqual(
            set(game_dict.keys()),
            {"patient_id", "urgency_score", "case_type", "required_resource"},
        )

        full_dict = result.to_full_dict()
        self.assertEqual(
            set(full_dict.keys()),
            {
                "patient_id",
                "urgency_score",
                "urgency_level",
                "triage_color",
                "case_type",
                "required_resource",
                "input_memberships",
                "clipped_outputs",
                "rule_trace",
            },
        )
        self.assertEqual(
            set(full_dict["input_memberships"].keys()),
            {"temperature", "pulse", "pain", "systolic_bp"},
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
