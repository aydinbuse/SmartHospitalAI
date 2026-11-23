# Test ve entegrasyon planı — Rol 11 koordinasyonunda

Test framework (.NET test kütüphanesi) **henüz belirlenmedi**. Her test klasöründe beklenen davranışa ilişkin kontrol listesi bulunur; çalışır test projesi/`.csproj` henüz yoktur.

| Test grubu | Modül sorumluları | Örnek kapsam |
|---|---|---|
| `SmartHospital.Agent.Tests` | 2 | Graf doğruluğu, PEAS/ortam modeli |
| `SmartHospital.Search.Tests` | 3–4 | Tüm aramalar, yolsuz durumlar, maliyet/süre/düğüm metrikleri |
| `SmartHospital.Adversarial.Tests` | 5–6 | Aynı ağaçta Minimax/Alfa-Beta ve budama |
| `SmartHospital.Inference.Tests` | 7–8 | IF-THEN zincirleme, öncelik, açıklama |
| `SmartHospital.Fuzzy.Tests` | 9 | Üyelik, Mamdani, Centroid |
| `SmartHospital.Integration.Tests` | 11 ve ilgili roller | Veri uyumu, uçtan uca senaryo |

Şimdilik testleri kâğıt üzerinde planlayabilirsiniz. Framework seçilince rol 11 ile gerçek projeleri açın. Örnekler için `data/examples` içindeki **sentetik** girdileri kullanabilirsiniz. Başarılı test yapılmadan belgelerde 'geçti' yazılmamalı.
