from Engine.mamdani_inference import MamdaniInference
from Defuzzification.centroid_defuzzifier import CentroidDefuzzifier


class TriageResult:
    def __init__(
        self,
        patient_id,
        urgency_score,
        case_type,
        required_resource,
        urgency_level,
        triage_color,
        clipped_outputs,
        rule_trace,
        input_memberships=None,
    ):
        self.patient_id = patient_id
        self.urgency_score = urgency_score
        self.case_type = case_type
        self.required_resource = required_resource
        self.urgency_level = urgency_level
        self.triage_color = triage_color
        self.clipped_outputs = clipped_outputs
        self.rule_trace = rule_trace
        self.input_memberships = input_memberships

    def to_game_dict(self):
        """Rol 5 ve Rol 6 (Minimax / Alfa-Beta) icin sadece istenen 4 alan."""
        return {
            "patient_id": self.patient_id,
            "urgency_score": self.urgency_score,
            "case_type": self.case_type,
            "required_resource": self.required_resource,
        }

    def to_full_dict(self):
        """Rol 10 (GUI) ve Rol 11 (Entegrasyon) icin aciklamali tam cikti."""
        return {
            "patient_id": self.patient_id,
            "urgency_score": self.urgency_score,
            "urgency_level": self.urgency_level,
            "triage_color": self.triage_color,
            "case_type": self.case_type,
            "required_resource": self.required_resource,
            "input_memberships": self.input_memberships,
            "clipped_outputs": self.clipped_outputs,
            "rule_trace": self.rule_trace,
        }


class FuzzyTriageEngine:
    COLOR_MAP = {
        "Low": "Yeşil",
        "Medium": "Sarı",
        "High": "Turuncu",
        "Critical": "Kırmızı",
    }

    def __init__(self, resolution=1000):
        self.inference = MamdaniInference()
        self.defuzzifier = CentroidDefuzzifier(resolution=resolution)

    def _determine_urgency_level(self, score):
        if score < 25.0:
            return "Low"
        elif score < 50.0:
            return "Medium"
        elif score < 75.0:
            return "High"
        return "Critical"

    def evaluate(
        self,
        patient_id,
        case_type,
        required_resource,
        temperature,
        pulse,
        pain,
        systolic_bp,
    ):
        clipped_outputs, rule_trace, input_memberships = self.inference.infer(
            temperature, pulse, pain, systolic_bp
        )

        urgency_score = self.defuzzifier.defuzzify(
            self.inference.variables.urgency_score, clipped_outputs
        )

        urgency_level = self._determine_urgency_level(urgency_score)
        triage_color = self.COLOR_MAP[urgency_level]

        return TriageResult(
            patient_id=patient_id,
            urgency_score=urgency_score,
            case_type=case_type,
            required_resource=required_resource,
            urgency_level=urgency_level,
            triage_color=triage_color,
            clipped_outputs=clipped_outputs,
            rule_trace=rule_trace,
            input_memberships=input_memberships,
        )
