# Arama karşılaştırma raporu — Roller 3 ve 4

## Ortak harita ve başlangıç/hedef koşulları
- **Graf yapısı:** Hastane içi navigasyon ağı `HastaneGraf` üzerinden ortak harita olarak kullanılmaktadır.
- **Senaryo 1:** `acil` -> `ameliyat1` (**Koordinatör** modu).
- **Senaryo 2:** `acil` -> `ybu` (**Robot Modu**).
- **Senaryo 3:** Dinamik ortam — `merdiven0` <-> `merdiven1` bağlantısı kapatılarak `acil` -> `ameliyat1` (asansöre zorlama).
- **Paket ve mimari düzeni:** Bilgisiz arama mantığı `src/smarthospital/search/uninformed/uninformed_search.py` içinde merkezileştirilmiş; mükerrer `bfs.py`, `dfs_ids.py` ve `ucs.py` dosyaları kaldırılmış, testler `tests/SmartHospital.Search.Tests/test_uninformed_search.py` altına taşınmış ve importlar `smarthospital.*` yapısına güncellenmiştir.
- 
## BFS, DFS veya IDS, UCS, Greedy, A*
- **Rol 3 (Bilgisiz Aramalar — `uninformed_search.py`):**
  - **BFS:** Genişlik öncelikli geçiş.
  - **DFS:** Derinlik öncelikli arama (ilk bulunan/derin rotaya gider).
  - **IDS:** Derinleşmeli derinlik öncelikli arama.
  - **UCS:** Kenar maliyetlerine (`cost`) göre en düşük toplam maliyetli yol araması.
- **Rol 4 (Bilgili Aramalar):**
  - **Greedy Best-First (SLD):** Sezgisel tahmine (`sld`) odaklı arama.
  - **A* (SLD):** Gerçekleşen maliyet + sezgisel tahmin (`sld`) ile arama.
    
## OPEN/CLOSED kayıtları
- Arama süresince keşfedilmeyi bekleyen düğümler **OPEN** yapısında, ziyaret edilip genişletilen düğümler ise **CLOSED** yapısında tutulur.
- Tekrar ziyaret ve döngülerin önlenmesi için düğüm durumları (`OPEN`/`CLOSED`) takip edilerek genişletme adımları kaydedilir.
  
## Yol maliyeti, süre (ms), genişletilen düğüm sayısı
### 1. Senaryo: Acil Servis (`acil`) -> Ameliyathane (`ameliyat1`) [Koordinatör]

| Algoritma | Rol | Bulundu mu? | Yol Maliyeti | Süre (ms) | Genişletilen Düğüm Sayısı |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BFS | Rol 3 | True | 64.21 | 0.0545 | 24 |
| DFS | Rol 3 | True | 156.57 | 0.0480 | 21 |
| IDS | Rol 3 | True | 64.21 | 0.0982 | 69 |
| UCS | Rol 3 | True | 64.21 | 0.0633 | 22 |
| Greedy Best-First (SLD) | Rol 4 | True | 64.21 | 0.0674 | 9 |
| A* (SLD) | Rol 4 | True | 64.21 | 0.0620 | 13 |

### 2. Senaryo: Acil Servis (`acil`) -> Yoğun Bakım (`ybu`) [Robot Modu]

| Algoritma | Rol | Bulundu mu? | Yol Maliyeti | Süre (ms) | Genişletilen Düğüm Sayısı |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BFS | Rol 3 | True | 103.64 | 0.0441 | 15 |
| DFS | Rol 3 | True | 156.00 | 0.0337 | 15 |
| IDS | Rol 3 | True | 103.64 | 0.1583 | 82 |
| UCS | Rol 3 | True | 103.64 | 0.0651 | 19 |
| Greedy Best-First (SLD) | Rol 4 | True | 123.64 | 0.0984 | 15 |
| A* (SLD) | Rol 4 | True | 103.64 | 0.0800 | 15 |

### 3. Senaryo: Dinamik Ortam (`merdiven0` <-> `merdiven1` Kapalı) — `acil` -> `ameliyat1`

| Algoritma | Rol | Bulundu mu? | Yol Maliyeti | Süre (ms) | Genişletilen Düğüm Sayısı |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BFS | Rol 3 | True | 104.21 | 0.0501 | 24 |
| DFS | Rol 3 | True | 156.57 | 0.0408 | 20 |
| IDS | Rol 3 | True | 104.21 | 0.2093 | 125 |
| UCS | Rol 3 | True | 104.21 | 0.0623 | 22 |
| Greedy Best-First (SLD) | Rol 4 | True | 104.21 | 0.0742 | 17 |
| A* (SLD) | Rol 4 | True | 104.21 | 0.0632 | 17 |

## Karşılaştırma ve yorum
- **Maliyet ve optimallik:** Her üç senaryoda da **BFS**, **IDS**, **UCS** ve **A* (SLD)** en düşük maliyete ulaşırken (1. senaryoda `64.21`, 2. senaryoda `103.64`, 3. senaryoda `104.21`), **DFS** her senaryoda daha yüksek maliyetli uzun bir rota izlemiştir (`156.57`, `156.00`, `156.57`). **Greedy Best-First (SLD)** ise 1. ve 3. senaryoda en düşük maliyeti bulurken 2. senaryoda `123.64` maliyetli bir rota üretmiştir.
- **Genişletilen düğüm sayısı ve süre:** **IDS** en yüksek düğüm genişletme (`69`, `82`, `125`) ve çalışma süresi (`0.0982 ms`, `0.1583 ms`, `0.2093 ms`) değerlerini göstermiştir. **Greedy Best-First (SLD)** ve **A* (SLD)** düşük düğüm genişletme sayılarıyla dikkat çekerken, **DFS** kısa çalışma süreleriyle (`0.0337 ms` – `0.0480 ms`) öne çıkmıştır.
- **Dinamik ortam etkisi:** `merdiven0` <-> `merdiven1` bağlantısı kapatıldığında optimum yol maliyeti `64.21` seviyesinden `104.21` seviyesine çıkmış ve özellikle **IDS** için genişletilen düğüm sayısı `125`'e yükselmiştir[cite: 18, 20].
```[cite: 18, 19, 20]
```
