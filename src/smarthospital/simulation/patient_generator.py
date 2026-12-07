import random

# Symptoms accepted by Inference (Role 7)
SYMPTOMS = [
    "severe_breathing_difficulty",
    "cyanosis",
    "severe_bleeding",
    "unresponsive",
    "active_seizure",
    "facial_droop",
    "one_sided_weakness",
    "speech_difficulty",
    "chest_pain",
]


PROFILES = {
    "mild": {
        "weight": 50,
        "temperature": (36.0, 37.8),
        "pulse": (60, 100),
        "pain": (0, 3),
        "systolic_bp": (100, 140),
        "symptom_count": (0, 0),
    },
    "moderate": {
        "weight": 30,
        "temperature": (37.5, 39.0),
        "pulse": (90, 125),
        "pain": (3, 6),
        "systolic_bp": (90, 160),
        "symptom_count": (0, 1),
    },
    "severe": {
        "weight": 20,
        "temperature": (38.5, 41.5),
        "pulse": (110, 170),
        "pain": (6, 10),
        "systolic_bp": (70, 200),
        "symptom_count": (1, 3),
    },
}

# Share of planned (scheduled surgery) patients
PLANNED_RATE = 0.2


def choose_profile():
    """Chooses a profile name using the weights."""
    names = list(PROFILES.keys())
    weights = []
    for name in names:
        weights.append(PROFILES[name]["weight"])
    return random.choices(names, weights=weights)[0]


def generate_patient(patient_id):
    """Creates one random but realistic patient as a dictionary."""
    # Planned patients come for a scheduled surgery and are usually stable
    if random.random() < PLANNED_RATE:
        case_type = "planlı"
        profile_name = "mild"
    else:
        case_type = "acil"
        profile_name = choose_profile()

    profile = PROFILES[profile_name]

    temperature = round(random.uniform(profile["temperature"][0], profile["temperature"][1]), 1)
    pulse = random.randint(profile["pulse"][0], profile["pulse"][1])
    pain = random.randint(profile["pain"][0], profile["pain"][1])
    systolic_bp = random.randint(profile["systolic_bp"][0], profile["systolic_bp"][1])
    age = random.randint(0, 90)

    symptom_count = random.randint(profile["symptom_count"][0], profile["symptom_count"][1])
    symptoms = random.sample(SYMPTOMS, symptom_count)

    patient = {
        "patient_id": patient_id,
        "case_type": case_type,
        "age": age,
        "temperature": temperature,
        "pulse": pulse,
        "pain": pain,
        "systolic_bp": systolic_bp,
        "symptoms": symptoms,
        "planned_surgery": case_type == "planlı",
    }
    return patient


def generate_patients(count, seed):
    """Creates a list of random patients. Same seed gives the same patients."""
    random.seed(seed)

    patients = []
    for i in range(count):
        patient_id = f"P{i + 1:03d}"
        patient = generate_patient(patient_id)
        patients.append(patient)

    return patients


if __name__ == "__main__":
    # Quick test: change the seed (42) to get different patients
    patients = generate_patients(5, 42)
    for p in patients:
        print(p)
