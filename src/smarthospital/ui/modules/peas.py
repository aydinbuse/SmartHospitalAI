from __future__ import annotations

from typing import Any

from smarthospital.ui.modules._bridge import execute_scenario, get_application_graph


def _graph_summary_text() -> str:
    graf = get_application_graph()
    if graf is None:
        return "2 katlı hastane yerleşkesi (canlı graf)"
    node_count = len(graf.nodes)
    adjacency = getattr(graf, "_adjacency", None)
    if isinstance(adjacency, dict):
        pairs = {tuple(sorted((e.from_node.id, e.to_node.id))) for lst in adjacency.values() for e in lst}
    else:
        pairs = {tuple(sorted((e.from_node.id, e.to_node.id))) for nid in graf.nodes for e in graf.get_komsular(nid)}
    return f"2 katlı hastane yerleşkesi, {node_count} düğüm / {len(pairs)} çift yönlü bağlantı"


def get_peas_context(
    scenario: dict[str, Any],
    app_result: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Aktif senaryo ve Application (Rol 11) çıktısına göre Modül 1
    şablon verilerini döndürür.
    """
    result = app_result if app_result is not None else execute_scenario(scenario)
    patients = scenario.get("patients", [])
    lead_patient = patients[0] if patients else {}

    cases = result.get("cases") or []
    lead_case = next((c for c in cases if c.get("valid")), None)

    if lead_case:
        triage = lead_case.get("triage") or {}
        inference = lead_case.get("inference") or {}
        required_resource = (
            inference.get("required_resource")
            or triage.get("required_resource")
            or lead_patient.get("required_resource", "acil müdahale birimi")
        )
        urgency_score = triage.get("urgency_score", lead_patient.get("urgency_score", "-"))
        patient_id = lead_case.get("patient_id", lead_patient.get("patient_id", "-"))
    else:
        required_resource = lead_patient.get("required_resource", "acil müdahale birimi")
        urgency_score = lead_patient.get("urgency_score", "-")
        patient_id = lead_patient.get("patient_id", "-")

    coordinator_rows = [
        {
            "dimension": "Performance (Performans)",
            "focus": "Kritik vaka müdahale hızı, rota maliyeti, kaynak çakışmasız sevk",
            "detail": (
                f"Senaryo #{scenario.get('id')} ({lead_patient.get('case_type', 'acil')} vaka, "
                f"aciliyet: {urgency_score}) için hedefe hızlı ve doğru birim "
                f"({required_resource}) yönlendirmesi."
            ),
        },
        {
            "dimension": "Environment (Ortam)",
            "focus": _graph_summary_text(),
            "detail": (
                "Acil servis, triyaj, müdahale odaları, radyoloji, laboratuvar, "
                "yoğun bakım, ameliyathane, dinamik koridor/yatak durumu ve diğer ajanlar."
            ),
        },
        {
            "dimension": "Actuators (Eyleyiciler)",
            "focus": "Rota/yönlendirme komutu, kaynak rezervasyonu, triyaj sırası, alarm",
            "detail": (
                "Robot veya personele rota gönderme, yatak/ameliyathane/ekip tahsis önerisi, "
                "öncelik sırası oluşturma ve acil durum bildirimi."
            ),
        },
        {
            "dimension": "Sensors (Sensörler)",
            "focus": "HIS, klinik ölçümler, klinisyen ağrı girişi, HBS, personel ve konum",
            "detail": (
                "Yaş/geçmiş/ilaç, ateş/tansiyon/nabız, 0-10 ağrı skoru, yatak/ameliyathane "
                "müsaitliği, ekip durumu, ajan konumu ve diğer modül çıktıları."
            ),
        },
    ]

    robot_rows = [
        {
            "dimension": "Performance (Performans)",
            "focus": "Teslimat süresi, engelsiz geçiş, pil verimliliği, görev tamamlama",
            "detail": "İlaç veya sedye görevini engellere takılmadan ve enerjiyi verimli kullanarak tamamlama.",
        },
        {
            "dimension": "Environment (Ortam)",
            "focus": "Koridorlar, odalar, kat geçişleri, dinamik engeller, asansör kısıtı",
            "detail": "Hasta/personel/sedye trafiği ve geçici kapanan yollar; merdiven kullanımı fiziksel olarak kapalıdır.",
        },
        {
            "dimension": "Actuators (Eyleyiciler)",
            "focus": "Hareket motorları, asansör kullanımı, kapı açma, uyarı, durum bildirimi",
            "detail": "İleri/geri/sağ/sol sürüş, asansör çağırma/binme, kapı mekanizması, sesli/görsel uyarı ve koordinatöre dönüş.",
        },
        {
            "dimension": "Sensors (Sensörler)",
            "focus": "LIDAR/ultrasonik, kapı/konum/pil/yük sensörleri, koordinatör rotası",
            "detail": "Engel mesafesi, kapı durumu, mevcut düğüm/koridor, pil seviyesi, yük bilgisi ve atanan rota/hedef.",
        },
    ]

    environment_characteristics = [
        {
            "key": "Gözlemlenebilirlik",
            "value": "Kısmi Gözlemlenebilir",
            "reason": "Tüm odaların anlık doluluğu ve sınırlı sensör menzili nedeniyle ortamın tamamı anlık bilinmez.",
        },
        {
            "key": "Determinizm",
            "value": "Stokastik",
            "reason": "Koridor yoğunluğu, hasta akışı ve beklenmeyen engeller önceden kesin kestirilemez.",
        },
        {
            "key": "Zaman Yapısı",
            "value": "Ardışık (Sequential)",
            "reason": "Seçilen rota veya sevk kararı sonraki durumları ve kaynak/karar adımlarını doğrudan etkiler.",
        },
        {
            "key": "Dinamiklik",
            "value": "Dinamik",
            "reason": "Karar alma sırasında yeni hasta gelişi, koridor kapanması ve kaynak değişimleri yaşanabilir.",
        },
        {
            "key": "Süreklilik",
            "value": "Ayrık (Discrete)",
            "reason": "Durum uzayı düğümler ve geçiş adımları üzerinden ayrık yapıda modellenir.",
        },
        {
            "key": "Ajan Sayısı",
            "value": "Çoklu Ajan (Multi-Agent)",
            "reason": "Acil müdahale koordinatörü ve otonom robot(lar) ortak ortamda ve paylaşımlı kaynaklarda birlikte çalışır.",
        },
    ]

    return {
        "lead_patient_id": patient_id,
        "coordinator_rows": coordinator_rows,
        "robot_rows": robot_rows,
        "environment_characteristics": environment_characteristics,
    }