class Fuzzifier:
    def __init__(self, variables):
        self.variables = variables

    def fuzzify(self, temperature, pulse, pain, systolic_bp):
        return {
            "temperature": self.variables.body_temperature.fuzzify(temperature),
            "pulse": self.variables.pulse.fuzzify(pulse),
            "pain": self.variables.pain_level.fuzzify(pain),
            "systolic_bp": self.variables.systolic_bp.fuzzify(systolic_bp),
        }