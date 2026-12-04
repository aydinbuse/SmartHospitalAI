# Test ve entegrasyon planı — Rol 11 koordinasyonunda

Python test framework'ü henüz kesinleştirilmedi. Test klasörleri, ilgili modüllerin beklenen davranışlarını doğrulamak için ayrılmıştır. Testler geliştirildikçe bu bölüm güncellenecektir.

| Test grubu | Modül sorumluları | Örnek kapsam |
|---|---|---|
| `SmartHospital.Agent.Tests` | 2 | Graf doğruluğu, PEAS/ortam modeli |
| `SmartHospital.Search.Tests` | 3–4 | Tüm aramalar, yolsuz durumlar, maliyet/süre/düğüm metrikleri |
| `SmartHospital.Adversarial.Tests` | 5–6 | Aynı ağaçta Minimax/Alfa-Beta ve budama |
| `SmartHospital.Inference.Tests` | 7–8 | IF-THEN zincirleme, öncelik, açıklama |
| `SmartHospital.Fuzzy.Tests` | 9 | Üyelik, Mamdani, Centroid |
| `SmartHospital.Integration.Tests` | 11 ve ilgili roller | Veri uyumu, uçtan uca senaryo |

Şimdilik testleri kâğıt üzerinde planlayabilirsiniz. Test framework'ü belirlendiğinde Rol 11 koordinasyonunda Python testleri hazırlanacaktır. Örnekler için `data/examples` içindeki **sentetik** girdileri kullanabilirsiniz. Başarılı test yapılmadan belgelerde 'geçti' yazılmamalı.
