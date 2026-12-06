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

CASE_TYPES = ["acil", "planlı"]

# Value ranges are the same as Fuzzy (Role 9).
# Inference accepts wider ranges, so both modules accept these values.
TEMPERATURE_RANGE = (32.0, 42.0)
PULSE_RANGE = (30, 180)
PAIN_RANGE = (0, 10)
SYSTOLIC_BP_RANGE = (60, 220)


def generate_patient(patient_id):
    """Creates one random patient as a dictionary."""
    # Vital signs and age
    temperature = round(random.uniform(TEMPERATURE_RANGE[0], TEMPERATURE_RANGE[1]), 1)
    pulse = random.randint(PULSE_RANGE[0], PULSE_RANGE[1])
    pain = random.randint(PAIN_RANGE[0], PAIN_RANGE[1])
    systolic_bp = random.randint(SYSTOLIC_BP_RANGE[0], SYSTOLIC_BP_RANGE[1])
    age = random.randint(0, 90)

    # Case type: emergency or planned
    case_type = random.choice(CASE_TYPES)

    # Symptoms: 0 to 3, no repeats
    symptom_count = random.randint(0, 3)
    symptoms = random.sample(SYMPTOMS, symptom_count)

    # Build the patient dictionary
    patient = {
        "patient_id": patient_id,
        "case_type": case_type,
        "age": age,
        "temperature": temperature,
        "pulse": pulse,
        "pain": pain,
        "systolic_bp": systolic_bp,
        "symptoms": symptoms,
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
    patients = generate_patients(3, 42)
    for p in patients:
        print(p)
