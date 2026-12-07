# Test ve entegrasyon planı — Rol 11 koordinasyonunda

## Test yöntemleri

Projede unittest, assert tabanlı testler ve gerektiğinde pytest kullanılmaktadır.

**Neden?**
- unittest Python ile birlikte gelir; pytest ayrı kurulum gerektirebilir.
- Fuzzy ve bilgisiz arama testlerinde unittest kullanılır.

**Kurallar:**
- Testler tests/ veya ilgili modülün test alanında bulunabilir.
- Dosya adları `test_` ile başlamalı (örnek: `test_a_star.py`).
- Testler kullanılan test yöntemine uygun yazılmalıdır.

## Çalıştırma

Proje ana dizininden PYTHONPATH=src ayarlanmalıdır.
İşletim sistemine uygun ayar için [ana README](../README.md) dosyasına bakın.

```bash
python -m pytest src/smarthospital/agent/tests/test_hospital_graph.py -v
python tests/SmartHospital.Search.Tests/test_uninformed_search.py
python tests/SmartHospital.Search.Tests/test_informed_search.py
python tests/SmartHospital.Fuzzy.Tests/test_fuzzy_triage.py
python -m smarthospital.adversarial.game.test_minimax
```

Entegrasyon testleri Rol 11 tarafından yeni mimaride doğrulanacaktır.

## Test grupları

| Test grubu | Modül sorumluları | Örnek kapsam |
|---|---|---|
| `SmartHospital.Agent.Tests` | 2 | Graf doğruluğu, PEAS/ortam modeli |
| `SmartHospital.Search.Tests` | 3–4 | Tüm aramalar, yolsuz durumlar, maliyet/süre/düğüm metrikleri |
| `SmartHospital.Adversarial.Tests` | 5–6 | Aynı ağaçta Minimax/Alfa-Beta ve budama |
| `SmartHospital.Inference.Tests` | 7–8 | IF-THEN zincirleme, öncelik, açıklama |
| `SmartHospital.Fuzzy.Tests` | 9 | Üyelik, Mamdani, Centroid |
| `SmartHospital.Integration.Tests` | 11 ve ilgili roller | Veri uyumu, uçtan uca senaryo |

Örnekler için `data/examples` içindeki **sentetik** girdileri kullanabilirsiniz. Başarılı test yapılmadan belgelerde 'geçti' yazılmamalı.
