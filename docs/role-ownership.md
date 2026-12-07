# 11 kişilik görev ve alan sahipliği 

| Rol | Görev | Çalışma alanı |
|---|---|---|
| **1** | Proje koordinatörü ve sistem mimarı | `docs/`, `src/smarthospital/core/`, GitHub organizasyonu |
| 2 | PEAS ve hastane grafı | `src/smarthospital/agent/`, `data/`, `docs/peas-analysis.md` |
| 3 | BFS, DFS **veya** IDS, UCS | `src/smarthospital/search/uninformed/` |
| 4 | Greedy, A*, uygun sezgisel, OPEN/CLOSED | `src/smarthospital/search/informed/`, `src/smarthospital/search/heuristics/`, `src/smarthospital/search/metrics/` |
| 5 | Kaynak oyunu ve Minimax | `src/smarthospital/adversarial/game/` |
| 6 | Alfa-Beta, statik değerlendirme, budama tasarrufu | `src/smarthospital/adversarial/evaluation/`, `docs/resource-game-analysis.md` |
| 7 | Tıbbi olgular, IF-THEN kuralları, çatışma | `src/smarthospital/inference/medical_knowledge_base.py` |
| 8 | İleri **veya** geri zincirleme, gerekçe | `src/smarthospital/inference/engine/` |
| 9 | Bulanık triyaj, Mamdani, Centroid | `src/smarthospital/fuzzy/` |
| 10 | Canlı GUI ve etkileşim | `src/smarthospital/ui/` (Flask) |
| 11 | Entegrasyon, simülasyon ve test | `src/smarthospital/application/`, `src/smarthospital/simulation/`, `tests/` koordinasyonu |

`src/smarthospital/core/` ortak alan, **rol 1 koordinasyonunda ilgili modül sahiplerinin kararıyla** geliştirilecek.
