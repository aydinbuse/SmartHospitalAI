from smarthospital.fuzzy.membership.triage_variables import TriageVariables
from smarthospital.fuzzy.rules.fuzzy_rule_base import FuzzyRuleBase
from smarthospital.fuzzy.engine.fuzzifier import Fuzzifier


class MamdaniInference:
    def __init__(self):
        self.variables = TriageVariables()
        self.fuzzifier = Fuzzifier(self.variables)
        self.rule_base = FuzzyRuleBase()

    def infer(self, temperature, pulse, pain, systolic_bp):
        memberships = self.fuzzifier.fuzzify(temperature, pulse, pain, systolic_bp)

        t_mem = memberships["temperature"]
        p_mem = memberships["pulse"]
        pain_mem = memberships["pain"]
        bp_mem = memberships["systolic_bp"]

        clipped_outputs = {
            "Low": 0.0,
            "Medium": 0.0,
            "High": 0.0,
            "Critical": 0.0,
        }

        rule_trace = []

        for rule in self.rule_base.rules:
            u_t = t_mem[rule.temperature]
            u_p = p_mem[rule.pulse]
            u_pain = pain_mem[rule.pain]
            u_bp = bp_mem[rule.systolic_bp]

            firing_strength = min(u_t, u_p, u_pain, u_bp)

            if firing_strength > 0.0:
                clipped_outputs[rule.urgency_output] = max(
                    clipped_outputs[rule.urgency_output], firing_strength
                )

                rule_trace.append({
                    "rule": (
                        f"IF Temp={rule.temperature} AND Pulse={rule.pulse} "
                        f"AND Pain={rule.pain} AND SystolicBP={rule.systolic_bp} "
                        f"THEN Urgency={rule.urgency_output}"
                    ),
                    "output": rule.urgency_output,
                    "firing_strength": round(firing_strength, 4),
                })

        rounded_memberships = {
            var: {label: round(val, 4) for label, val in sets.items()}
            for var, sets in memberships.items()
        }
        return clipped_outputs, rule_trace, rounded_memberships
