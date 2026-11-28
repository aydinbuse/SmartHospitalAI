CRITICAL_THRESHOLD = 75

CHART_LABELS = [
    "Triyaj & Acil",
    "Yoğun Bakım",
    "Ameliyathane",
    "Acil Cerrahi Ekibi",
    "Kat / Koridor Hattı",
]

SCENARIOS = {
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
                "required_resource": "acil cerrahi ekibi",
                "temperature": 38.9,
                "pulse": 124,
                "pain": 9,
                "systolic_bp": 88,
                "urgency_score": 88,
                "symptoms": ["şiddetli ağrı", "taşikardi", "ateş"],
            },
            {
                "patient_id": "H-102",
                "case_type": "planlı",
                "required_resource": "ameliyathane",
                "temperature": 36.7,
                "pulse": 76,
                "pain": 3,
                "systolic_bp": 122,
                "urgency_score": 34,
                "symptoms": ["hafif rahatsızlık"],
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
                "required_resource": "yoğun bakım yatağı",
                "temperature": 39.2,
                "pulse": 132,
                "pain": 8,
                "systolic_bp": 82,
                "urgency_score": 92,
                "symptoms": ["hipotansiyon", "yüksek ateş", "solunum sıkıntısı"],
            },
            {
                "patient_id": "H-202",
                "case_type": "planlı",
                "required_resource": "yoğun bakım yatağı",
                "temperature": 36.8,
                "pulse": 80,
                "pain": 4,
                "systolic_bp": 126,
                "urgency_score": 46,
                "symptoms": ["operasyon sonrası takip"],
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
                "required_resource": "acil cerrahi ekibi",
                "temperature": 37.6,
                "pulse": 114,
                "pain": 8,
                "systolic_bp": 96,
                "urgency_score": 79,
                "symptoms": ["akut ağrı", "hızlı nakil ihtiyacı"],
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
                "required_resource": "ameliyathane",
                "temperature": 38.5,
                "pulse": 120,
                "pain": 9,
                "systolic_bp": 90,
                "urgency_score": 85,
                "symptoms": ["şiddetli ağrı", "taşikardi"],
            }
        ],
    },
}


def get_scenario(scenario_id: int) -> dict:
    return SCENARIOS.get(scenario_id, SCENARIOS[1])