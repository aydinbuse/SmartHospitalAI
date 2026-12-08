# smarthospital.ui — Rol 10 (Web Arayüzü)

**Amaç:** Hastane içi acil müdahale ve karar destek modüllerini (PEAS, Navigasyon, Minimax/Alfa-Beta, Kural Çıkarımı, Bulanık Triyaj) ortak senaryolar üzerinden görselleştirmek. UI katmanı alt algoritmaları doğrudan çağırmaz; tüm analiz ve harita verilerini `modules/_bridge.py` üzerinden `smarthospital.application.integration` katmanından alır.

## Çalıştırma

Proje ana dizininden (`PYTHONPATH` ile):

```powershell
$env:PYTHONPATH="src"; python -m smarthospital.ui.app
```

macOS / Linux:

```bash
export PYTHONPATH="$PWD/src"
python -m smarthospital.ui.app
```

İlk çalıştırmadan önce Flask bağımlılığını kurun:

```bash
python -m pip install -r src/smarthospital/ui/requirements.txt
```

Uygulama varsayılan olarak `http://127.0.0.1:5000` adresinde açılır.

## Klasör Yapısı

| Dosya / Klasör | Açıklama |
|---|---|
| `app.py` | Flask uygulaması, güvenlik başlıkları ve istek bazlı senaryo yürütme |
| `data/scenarios.py` | Ortak senaryolar (A, B, C, Uçtan Uca) ve rastgele hasta üretimi bağlantısı |
| `modules/_bridge.py` | `smarthospital.application.integration` (`run_scenario`, `get_map_data`, `compare_routes`) ve `smarthospital.simulation.patient_generator` güvenli köprü katmanı |
| `modules/peas.py` | Modül 1 (Ajan & PEAS) görünüm verisi |
| `modules/navigation.py` | Modül 2 (Harita ve 6 arama algoritması karşılaştırması) görünüm verisi |
| `modules/minimax.py` | Modül 3 (Kaynak paylaşımı ve Minimax / Alfa-Beta analizi) görünüm verisi |
| `modules/inference.py` | Modül 4 (IF-THEN kural çıkarımı ve açıklama) görünüm verisi |
| `modules/fuzzy.py` | Modül 5 (Bulanık triyaj puanı, üyelikler ve kural izi) görünüm verisi |
| `templates/` | Bootstrap 5 + Jinja2 arayüz şablonları |
| `static/` | Stil (`css/site.css`), grafik betiği (`js/modules/overview-chart.js`) ve görseller (`AkilliHastane.png`, `banner-hastane.jfif`, `kat-plani.jpg`) |

## Sayfa Rotaları

| Rota | Modül |
|---|---|
| `/` | Genel Bakış, Senaryo Seçici ve Aciliyet Grafiği |
| `/module1-peas` | Modül 1 — Ajan & PEAS ve Ortam Karakterizasyonu |
| `/module2-navigation` | Modül 2 — Hastane İçi Navigasyon & Rota Karşılaştırması |
| `/module3-resource` | Modül 3 — Kritik Kaynak Tahsisi & Minimax / Alfa-Beta |
| `/module4-inference` | Modül 4 — Klinik Kural Çıkarımı & Zincirleme Analizi |
| `/module5-fuzzy` | Modül 5 — Bulanık Triyaj & Aciliyet Değerlendirmesi |

Tüm sayfalar `?scenarioId=1..5` (Senaryo 5 için ek olarak `&seed=42`) sorgu parametreleriyle ortak senaryo bağlamını paylaşır.

## Application Entegrasyonu

`modules/_bridge.py` yalnızca şu dış fonksiyonları kullanır:
- `smarthospital.application.integration.run_scenario(patients, depth=4, agent_type="koordinator")`
- `smarthospital.application.integration.get_map_data()`
- `smarthospital.application.integration.compare_routes(start, goal, agent_type="koordinator")`
