# Test ve entegrasyon planı — Rol 11 koordinasyonunda

## Test framework'ü: `unittest`

Projede Python'un standart kütüphanesindeki **`unittest`** kullanılacaktır.

**Neden?**
- Ek kurulum gerektirmez, Python ile birlikte gelir.
- Mevcut Fuzzy ve Search testleri zaten `unittest` ile yazılmıştır.

**Kurallar:**
- Test dosyaları `tests/` klasöründe olmalı.
- Dosya adları `test_` ile başlamalı (örnek: `test_a_star.py`).
- Test sınıfları `unittest.TestCase` sınıfından türetilmeli.

**Çalıştırma komutu:** Klasör/import yapısı kararından sonra buraya eklenecek.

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
