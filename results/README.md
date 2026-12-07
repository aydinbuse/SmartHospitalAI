# Çıktılar

Bu klasörde uygulama çalıştırılarak oluşturulan gerçek karşılaştırma dosyaları bulunur:

| Dosya | İçerik | Oluşturan komut |
|---|---|---|
| `search-comparison.csv` | 6 senaryo × 6 algoritma (BFS, DFS, IDS, UCS, Greedy, A*): yol maliyeti, optimal mi, genişletilen düğüm, süre (ms), rota uzunluğu | `python -m smarthospital.simulation.search_comparison` |
| `pruning-comparison.csv` | Oyun ağacı derinliğine göre Minimax ziyaretleri, Alfa-Beta ziyaretleri, budanan düğümler ve tasarruf | `python -m smarthospital.simulation.pruning_comparison` |
| `screenshots/` | Canlı demo ekran görüntüleri | (demo sırasında eklenecek) |

Komutlar proje ana dizininden, `PYTHONPATH` ayarlandıktan sonra çalıştırılır (Windows PowerShell: `$env:PYTHONPATH = "$PWD/src"`).

Dosyalar elle düzenlenmez; sonuçlar değişirse komut yeniden çalıştırılır. Boş veya uydurma performans sonucu commit etmeyin.
