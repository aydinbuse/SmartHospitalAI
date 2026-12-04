# 11 kişilik görev ve alan sahipliği 

| Rol | Görev | Çalışma alanı |
|---|---|---|
| **1** | Proje koordinatörü ve sistem mimarı | `docs/architecture.md`, `docs/module-contracts.md`, `Core` koordinasyonu, GitHub organizasyonu |
| 2 | PEAS ve hastane grafı | `Agent/`, `data/` haritası, `docs/peas-analysis.md` |
| 3 | BFS, DFS **veya** IDS, UCS | `Search/Uninformed/` |
| 4 | Greedy, A*, uygun sezgisel, OPEN/CLOSED | `Search/Informed/`, `Search/Heuristics/`, `Search/Tracking/` |
| 5 | Kaynak oyunu ve Minimax | `Adversarial/Game/`, src/SmartHospital.Adversarial/Game/, src/SmartHospital.Adversarial/Algorithms/|
| 6 | Alfa-Beta, statik değerlendirme, budama tasarrufu | `src/SmartHospital.Adversarial/Evaluation/degerlendirme.py`, `alfa_beta.py`, `budama_analiz.py`, `senaryo_ve_gui.py`, `docs/resource-game-analysis.md` |
| 7 | Tıbbi olgular, IF-THEN kuralları, çatışma | `Inference/KnowledgeBase/`, `Rules/`, `ConflictResolution/` |
| 8 | İleri **veya** geri zincirleme, gerekçe | `Inference/Engine/`, `Explanation/` |
| 9 | Bulanık triyaj, Mamdani, Centroid | `Fuzzy/` |
| 10 | Canlı GUI ve etkileşim | `UI/` (teknoloji seçimi bekleniyor) |
| 11 | Entegrasyon, simülasyon ve test | `Application/`, `Simulation/`, `tests/` koordinasyonu |

`Core/` ortak alan, **rol 1 koordinasyonunda ilgili modül sahiplerinin kararıyla** geliştirilecek.
