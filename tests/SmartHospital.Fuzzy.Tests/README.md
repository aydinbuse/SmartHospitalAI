# Fuzzy testleri

**Test çatısı:** Python standart kütüphanesi (`unittest`) — harici bağımlılık gerektirmez.  
**Test dosyası:** `test_fuzzy_triage.py`

## Doğrulanan durumlar

- [x] **Üyelik fonksiyonlarının uç/sınır değerleri doğru mu?**  
  `TestMembershipFunctions` altında yamuk kırılım noktaları, sol omuz sınırı ($a = b$) ve aralık dışı değerlerin kırpılması (`clamping`) doğrulandı.
- [x] **Mamdani min-max uygulanıyor mu?**  
  `TestRuleBaseAndDefuzzification` ve `TestFuzzyTriageEngine` altında 108 kuralın eksiksizliği, ateşleme güçleri (`min`) ve çıkış kümesi kesme dereceleri (`max`: `High=0.3`, `Critical=0.1`) doğrulandı.
- [x] **Centroid çıktısı tutarlı ve açıklanabilir mi?**  
  Sıfır üyelik güvenliği, 4 aciliyet bandı (`Yeşil: 11.64`, `Sarı: 40.0`, `Turuncu: 71.33`, `Kırmızı: >= 75.0`), kural izi (`rule_trace`) ve `to_game_dict()` / `to_full_dict()` sözleşmeleri doğrulandı.

## Çalıştırma

```bash
export PYTHONPATH="$PWD/src"
python tests/SmartHospital.Fuzzy.Tests/test_fuzzy_triage.py
```
