# Bilgisiz Arama Algoritmaları — Rol 3

- **Dosyalar:** `bfs.py`, `dfs_ids.py`, `ucs.py`, `uninformed_search.py`
- **Algoritmalar:** Genişlik Öncelikli Arama (BFS), Derinlik Öncelikli Arama (DFS), Yinelemeli Derinleşen Arama (IDS) ve Maliyet Öncelikli / En Ucuz Maliyetli Arama (UCS).
- **Özellikler:**
  - Tüm arama adımlarında `OPEN` ve `CLOSED` listelerinin anlık durumları (iz kayıtları) tutulur.
  - `koordinator` tüm bağlantıları kullanırken; `robot` merdiven kenarlarını kullanamaz, kat arası geçişte asansör tercih eder.
  - Geçersiz ajan türlerinde `ValueError` fırlatılır.
- **Raporlanan Ölçütler:** Toplam maliyet, genişletilen düğüm sayısı, işlem süresi (1,000 çalıştırmanın ortalaması).
- **Demo:** 3 farklı senaryo (Acil → Ameliyathane, Acil → Yoğun Bakım - Koordinatör/Robot modu, ve Dinamik merdiven kapanması) desteklenir.  

