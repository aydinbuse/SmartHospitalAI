# Bilgili Arama Algoritmaları — Rol 4

- **Dosyalar:** `greedy_best_first.py`, `a_star.py`, `demo_informed_search.py`
- **Özellikler:**
  - `OPEN` ve `CLOSED` listeleri ile adım adım `g(n)`, `h(n)`, `f(n)` iz kayıtları tutulur.
  - `koordinator` ve `robot` (merdiven kısıtı / asansör zorunluluğu) ayrımı desteklenir.
  - Dinamik engel/koridor kapanması durumunda rota yeniden hesaplanır.