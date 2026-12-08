# Integration testleri — Rol 11

**Dosya:** `test_integration.py` (`unittest`)

**Çalıştırma** (proje ana dizininden):

Windows PowerShell:

    $env:PYTHONPATH = "$PWD/src"
    python tests/SmartHospital.Integration.Tests/test_integration.py -v

macOS / Linux:

    export PYTHONPATH="$PWD/src"
    python tests/SmartHospital.Integration.Tests/test_integration.py -v

## Plandaki kontroller

- [x] Aynı sentetik hasta IDsi tüm ilgili modüllerde eşleşiyor mu? → `test_same_patient_id_in_all_modules`
- [x] Haritadaki hedef ile Search çıktısı uyuşuyor mu? → `test_route_goal_exists_in_map` (50 rastgele hasta: hedef haritada var, rota `triyaj` ile başlıyor ve hedefte bitiyor)
- [x] UI yokken en azından sonuçlar birleştirilebiliyor mu? → `test_scenario_works_without_ui`
- [x] Geçersiz senaryo ve yetersiz kaynak sonucu açıklanıyor mu? → `test_invalid_patient_returns_errors` ve `test_game_needs_two_competitors`

## Entegrasyon sırasında bulunan sorunlar için eklenen testler

- `test_minimax_and_alphabeta_agree`: Minimax ve Alfa-Beta aynı değeri buluyor ve Alfa-Beta daha az veya eşit düğüm ziyaret ediyor. (İki farklı `degerlendirme.py` dosyası yüzünden sonuçların farklı çıktığı sorun bir daha oluşmasın diye.)
- `test_generated_patients_are_accepted`: Rastgele üretilen 200 hastanın hepsi Inference doğrulamasından geçiyor. (`planli` / `planlı` gibi veri uyuşmazlıkları için.)
- `test_resource_decides_before_color`: Inference kaynak bulduysa hedefi kaynak belirliyor; yeşil renkli ama acil müdahale gereken hasta bekleme salonuna gönderilmiyor.

## UI için eklenen fonksiyonların testleri

- `test_map_data_matches_graph`: `get_map_data` haritadaki tüm düğümleri döndürüyor ve her bağlantı var olan iki düğümü birleştiriyor.
- `test_compare_routes_has_six_algorithms`: `compare_routes` altı algoritmanın hepsini çalıştırıyor; UCS ve A* her zaman en düşük maliyetli rotayı buluyor.

Son çalıştırma (refactor/python-package-structure, yeni paket yapısı): 10 test, hepsi geçti.