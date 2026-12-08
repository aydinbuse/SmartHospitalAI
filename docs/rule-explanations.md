# Kural tabanlı karar izleri — Roller 7 ve 8

## Hasta olguları ve kural listesi

Kural tabanı `src/smarthospital/inference/medical_knowledge_base.py`, çıkarım ve açıklama motoru `src/smarthospital/inference/engine/inference_and_explanation.py` içindedir. Hasta kimliği, vaka türü, yaş, ateş, nabız, ağrı, sistolik tansiyon ve belirtiler değerlendirilir. Kurallar kimlik, koşullar, sonuç, öncelik ve açıklama içerir.

## IF-THEN ve Modus Ponens

Bir kuralın tüm koşulları çalışma belleğindeki olgularla eşleşirse sonucu üretilebilir. İleri zincirleme yeni olgular ekleyerek devam eder; geri zincirleme hedef bir sonucu mevcut olgulardan ve kurallardan kanıtlamaya çalışır.

## Çakışma önceliği

`rank_matching_rules` kuralları öncelik değeri azalan, koşul sayısı azalan ve kural kimliği artan sırayla sıralar. `resolve_rule_conflicts` aynı sonuç alanına farklı değerler önerildiğinde en üst sıradaki sonucu korur. Çıkarım motoru önceki sonucu yalnızca daha yüksek sıralı bir kural gerektiğinde değiştirir ve uygulanan adımları kaydeder.

## Tetiklenen kural sırası ve açıklama örneği

Senaryo A'daki H-101 olgusu: göğüs ağrısı (`chest_pain`), 124 bpm nabız ve 88 mmHg sistolik tansiyon. `run_inference` çağrısında gözlenen uygulama sırası:

| Adım | Kural | Öncelik | Koşul | Sonuç |
|---:|---|---:|---|---|
| 1 | R023 | 75 | `systolic_bp < 90` | `required_resource = acil müdahale` |
| 2 | R009 | 20 | `symptoms contains chest_pain` | `cardiac_sign = True` |
| 3 | R012 | 55 | `cardiac_sign == True AND systolic_bp < 90` | `cardiac_warning = True` |

Bu örnekte geri zincirleme de kaynak önerisini doğrular (`backward_proven = True`). Bu çıktı yalnızca sentetik hasta üzerinde çalışan akademik kural modelinin sonucudur; klinik tanı veya tedavi önerisi değildir.
