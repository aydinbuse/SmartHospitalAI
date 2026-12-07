from __future__ import annotations

import copy
import random
from typing import Any

CRITICAL_THRESHOLD = 75

CHART_LABELS = [
    "Triyaj & Acil",
    "Yoğun Bakım",
    "Ameliyathane",
    "Acil Cerrahi Ekibi",
    "Kat / Koridor Hattı",
]

# Rol 7 (Inference) tarafından kabul edilen 9 geçerli belirti
VALID_SYMPTOMS: tuple[str, ...] = (
    "severe_breathing_difficulty",
    "cyanosis",
    "severe_bleeding",
    "unresponsive",
    "active_seizure",
    "facial_droop",
    "one_sided_weakness",
    "speech_difficulty",
    "chest_pain",
)

VALID_CASE_TYPES: tuple[str, ...] = ("acil", "planlı")

SCENARIOS: dict[int, dict[str, Any]] = {
    1: {
        "id": 1,
        "code": "A",
        "title": "Senaryo A: Triaj + Açıklama",
        "summary": "Bulanık triyaj (0–100 aciliyet puanı) ve kural tabanlı IF-THEN açıklama akışı.",
        "chart_values": [84, 66, 54, 78, 45],
        "patients": [
            {
                "patient_id": "H-101",
                "case_type": "acil",
                "age": 58,
                "required_resource": "acil müdahale",
                "temperature": 38.9,
                "pulse": 124,
                "pain": 9,
                "systolic_bp": 88,
                "urgency_score": 88,
                "symptoms": ["chest_pain"],
            },
            {
                "patient_id": "H-102",
                "case_type": "planlı",
                "age": 34,
                "required_resource": "ameliyathane",
                "temperature": 36.7,
                "pulse": 76,
                "pain": 3,
                "systolic_bp": 122,
                "urgency_score": 34,
                "symptoms": [],
            },
        ],
    },
    2: {
        "id": 2,
        "code": "B",
        "title": "Senaryo B: Kaynak Paylaşımı",
        "summary": "Yoğun bakım yatağı, ameliyathane ve acil cerrahi ekibi için rekabetçi kaynak tahsisi (Minimax / Alfa-Beta).",
        "chart_values": [78, 92, 86, 81, 52],
        "patients": [
            {
                "patient_id": "H-201",
                "case_type": "acil",
                "age": 67,
                "required_resource": "yoğun bakım yatağı",
                "temperature": 39.2,
                "pulse": 132,
                "pain": 8,
                "systolic_bp": 82,
                "urgency_score": 92,
                "symptoms": ["severe_breathing_difficulty"],
            },
            {
                "patient_id": "H-202",
                "case_type": "acil",
                "age": 61,
                "required_resource": "ameliyathane",
                "temperature": 38.4,
                "pulse": 118,
                "pain": 9,
                "systolic_bp": 94,
                "urgency_score": 84,
                "symptoms": ["chest_pain"],
            },
            {
                "patient_id": "H-203",
                "case_type": "planlı",
                "age": 42,
                "required_resource": "yoğun bakım yatağı",
                "temperature": 36.8,
                "pulse": 80,
                "pain": 4,
                "systolic_bp": 126,
                "urgency_score": 46,
                "symptoms": [],
            },
        ],
    },
    3: {
        "id": 3,
        "code": "C",
        "title": "Senaryo C: Rota Karşılaştırması",
        "summary": "Hastane içi kat/koridor grafında arama algoritmalarının maliyet, süre ve genişletilen düğüm karşılaştırması.",
        "chart_values": [72, 63, 71, 58, 85],
        "patients": [
            {
                "patient_id": "H-301",
                "case_type": "acil",
                "age": 49,
                "required_resource": "acil müdahale",
                "temperature": 37.6,
                "pulse": 114,
                "pain": 8,
                "systolic_bp": 96,
                "urgency_score": 79,
                "symptoms": ["severe_bleeding"],
            }
        ],
    },
    4: {
        "id": 4,
        "code": "E2E",
        "title": "Uçtan Uca Sistem Akışı",
        "summary": "Hasta/vaka girdisinden triyaj, kural açıklaması, rota seçimi ve kaynak kararına kadar tam akış.",
        "chart_values": [82, 74, 89, 77, 69],
        "patients": [
            {
                "patient_id": "H-401",
                "case_type": "acil",
                "age": 64,
                "required_resource": "ameliyathane",
                "temperature": 38.5,
                "pulse": 120,
                "pain": 9,
                "systolic_bp": 90,
                "urgency_score": 85,
                "symptoms": ["chest_pain", "severe_breathing_difficulty"],
            },
            {
                "patient_id": "H-402",
                "case_type": "acil",
                "age": 53,
                "required_resource": "acil müdahale",
                "temperature": 37.9,
                "pulse": 112,
                "pain": 7,
                "systolic_bp": 98,
                "urgency_score": 74,
                "symptoms": ["severe_bleeding"],
            },
        ],
    },
    5: {
        "id": 5,
        "code": "RND",
        "title": "Rastgele Hasta Simülasyonu (Sentetik Veri)",
        "summary": "SmartHospital.Simulation (patient_generator.py) tarafından rastgele üretilen sentetik hastalarla canlı uçtan uca sistem testi.",
        "chart_values": [70, 68, 65, 72, 60],
        "is_random": True,
        "default_seed": 42,
        "patients": [],
    },
}


def _fallback_generate_patients(count: int = 6, seed: int = 42) -> list[dict[str, Any]]:
    rng = random.Random(seed)
    patients: list[dict[str, Any]] = []
    for i in range(count):
        symptom_count = rng.randint(0, 3)
        patients.append({
            "patient_id": f"P{i + 1:03d}",
            "case_type": rng.choice(VALID_CASE_TYPES),
            "age": rng.randint(0, 90),
            "temperature": round(rng.uniform(32.0, 42.0), 1),
            "pulse": rng.randint(30, 180),
            "pain": rng.randint(0, 10),
            "systolic_bp": rng.randint(60, 220),
            "symptoms": rng.sample(VALID_SYMPTOMS, symptom_count),
        })
    return patients


def generate_random_patients(count: int = 6, seed: int = 42) -> list[dict[str, Any]]:
    """Varsa smarthospital.simulation.patient_generator kullanır, yoksa aynı aralıklarla üretir."""
    safe_count = max(1, min(12, int(count)))
    safe_seed = max(1, min(99999, int(seed)))
    try:
        from smarthospital.ui.modules._bridge import import_patient_generator

        generator = import_patient_generator()
        if generator is not None:
            return generator(safe_count, safe_seed)
    except Exception:
        pass
    return _fallback_generate_patients(safe_count, safe_seed)


def get_scenario(scenario_id: int, seed: int | None = None) -> dict[str, Any]:
    base = SCENARIOS.get(scenario_id, SCENARIOS[1])
    scenario = copy.deepcopy(base)
    if scenario.get("is_random"):
        effective_seed = seed if seed is not None else int(scenario.get("default_seed", 42))
        scenario["seed"] = max(1, min(99999, int(effective_seed)))
        scenario["patients"] = generate_random_patients(count=6, seed=scenario["seed"])
    return scenario
