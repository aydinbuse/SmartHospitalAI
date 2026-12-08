class FuzzyRule:
    def __init__(self, temperature, pulse, pain, systolic_bp, urgency_output):
        self.temperature = temperature
        self.pulse = pulse
        self.pain = pain
        self.systolic_bp = systolic_bp
        self.urgency_output = urgency_output


class FuzzyRuleBase:
    def __init__(self):
        self.rules = []
        self._build_rules()

    def _build_rules(self):
        temperature_risk = {
            "Normal": 0, "MildFever": 1, "HighFever": 3, "Hypothermia": 3
        }
        pulse_risk = {
            "Normal": 0, "Low": 2, "High": 2
        }
        pain_risk = {
            "Mild": 0, "Moderate": 1, "Severe": 2
        }
        bp_risk = {
            "Normal": 0, "High": 2, "Low": 3
        }

        for t_label, t_risk in temperature_risk.items():
            for p_label, p_risk in pulse_risk.items():
                for pain_label, p_val in pain_risk.items():
                    for bp_label, bp_val in bp_risk.items():
                        total_risk = t_risk + p_risk + p_val + bp_val

                        if total_risk <= 1:
                            output = "Low"
                        elif total_risk <= 3:
                            output = "Medium"
                        elif total_risk <= 5:
                            output = "High"
                        else:
                            output = "Critical"

                        self.rules.append(
                            FuzzyRule(t_label, p_label, pain_label, bp_label, output)
                        )