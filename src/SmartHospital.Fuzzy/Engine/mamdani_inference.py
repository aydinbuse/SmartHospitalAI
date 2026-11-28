from membership.triage_variables import TriageVariables
from rules.fuzzy_rule_base import FuzzyRuleBase
from engine.fuzzifier import Fuzzifier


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

        for rule in self.rule_base.rules:
            u_t = t_mem[rule.temperature]
            u_p = p_mem[rule.pulse]
            u_pain = pain_mem[rule.pain]
            u_bp = bp_mem[rule.systolic_bp]

            firing_strength = min(u_t, u_p, u_pain, u_bp)

            if firing_strength > 0.0:
                clipped_outputs[rule.urgency_output] = max(clipped_outputs[rule.urgency_output], firing_strength)

        return clipped_outputs