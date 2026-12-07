from smarthospital.fuzzy.membership.fuzzy_set import FuzzySet
from smarthospital.fuzzy.membership.fuzzy_variable import FuzzyVariable


class TriageVariables:
    def __init__(self):
        self.body_temperature = FuzzyVariable("BodyTemperature", 32.0, 42.0)
        self.body_temperature.add_set(FuzzySet("Hypothermia", 32.0, 32.0, 35.0, 36.0))
        self.body_temperature.add_set(FuzzySet("Normal", 35.0, 36.0, 37.5, 38.0))
        self.body_temperature.add_set(FuzzySet("MildFever", 37.5, 38.0, 39.0, 39.5))
        self.body_temperature.add_set(FuzzySet("HighFever", 39.0, 39.5, 42.0, 42.0))

        self.pulse = FuzzyVariable("Pulse", 30.0, 180.0)
        self.pulse.add_set(FuzzySet("Low", 30.0, 30.0, 50.0, 65.0))
        self.pulse.add_set(FuzzySet("Normal", 55.0, 65.0, 85.0, 100.0))
        self.pulse.add_set(FuzzySet("High", 95.0, 115.0, 180.0, 180.0))

        self.pain_level = FuzzyVariable("PainLevel", 0.0, 10.0)
        self.pain_level.add_set(FuzzySet("Mild", 0.0, 0.0, 2.0, 4.0))
        self.pain_level.add_set(FuzzySet("Moderate", 3.0, 4.5, 5.5, 7.0))
        self.pain_level.add_set(FuzzySet("Severe", 6.0, 8.0, 10.0, 10.0))

        self.systolic_bp = FuzzyVariable("SystolicBP", 60.0, 220.0)
        self.systolic_bp.add_set(FuzzySet("Low", 60.0, 60.0, 85.0, 100.0))
        self.systolic_bp.add_set(FuzzySet("Normal", 90.0, 105.0, 125.0, 135.0))
        self.systolic_bp.add_set(FuzzySet("High", 130.0, 150.0, 220.0, 220.0))

        self.urgency_score = FuzzyVariable("UrgencyScore", 0.0, 100.0)
        self.urgency_score.add_set(FuzzySet("Low", 0.0, 0.0, 15.0, 30.0))
        self.urgency_score.add_set(FuzzySet("Medium", 20.0, 35.0, 45.0, 60.0))
        self.urgency_score.add_set(FuzzySet("High", 50.0, 65.0, 75.0, 85.0))
        self.urgency_score.add_set(FuzzySet("Critical", 75.0, 90.0, 100.0, 100.0))
