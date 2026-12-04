# Sezgisel Fonksiyonlar — Rol 4

- **Dosya:** `heuristics.py`
- **Yöntemler:** Öklid / Kuş Uçuşu Mesafesi (`SLD`) ve Manhattan Mesafesi. Farklı katlar arasında sabit 15 birim dikey mesafe eklenir (`node.py`).
- **SLD:** Kenar maliyetleri düğümler arası öklid mesafesine eşit (asansörde +10 ceza), bu yüzden SLD kabul edilebilir ve tutarlıdır. `test_sezgisel_tutarlilik_ve_kabul_edilebilirlik` testi bunu doğrular.
- **Manhattan:** Çapraz kenarlarda gerçek maliyeti aşabilir, optimallik garantisi vermez. Yalnızca karşılaştırma için kullanılır.