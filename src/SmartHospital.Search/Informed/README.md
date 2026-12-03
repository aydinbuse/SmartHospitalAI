# Bilgili Arama Algoritmaları — Rol 4

- **Dosyalar:** `greedy_best_first.py`, `a_star.py`, `demo_informed_search.py`
- **Algoritmalar:** Greedy Best-First (f = h) ve A* (f = g + h). Sezgisel olarak SLD veya Manhattan seçilebilir (`heuristics.py`).
- **Özellikler:**
  - `OPEN` ve `CLOSED` listeleri tutulur; her adımda `g(n)`, `h(n)`, `f(n)` iz kaydı alınır.
  - `koordinator` tüm bağlantıları kullanır; `robot` merdiven kenarlarını kullanamaz, katlar arası geçişte asansör kullanır. Geçersiz ajan türünde `ValueError` fırlatılır.
  - Kapalı bağlantılar komşu sorgusunda filtrelenir. Bağlantı kapandıktan sonra arama yeniden çalıştırıldığında alternatif rota bulunur.
- **Raporlanan ölçütler:** Toplam maliyet, genişletilen düğüm sayısı, işlem süresi (demoda 1000 çalıştırmanın ortalaması).
- **Demo:** 3 senaryo (sezgisel karşılaştırması, koordinatör/robot, merdiven kapanması).