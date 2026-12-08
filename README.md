# SmartHospitalAI — Hastane İçi Akıllı Acil Müdahale Sistemi

**ISE 315 Yapay Zekaya Giriş | Python | 11 kişilik ekip**

## Proje Hakkında

SmartHospitalAI, hastane içindeki acil müdahale süreçlerini yapay zekâ yöntemleriyle modelleyen bir simülasyon projesidir.

Proje; ajan tasarımı, hastane içi navigasyon, kritik kaynak paylaşımı, kural tabanlı çıkarım ve bulanık triyaj modüllerinden oluşmaktadır.

## Proje Mimarisi

```text
SmartHospitalAI/
├── data/
├── docs/
├── results/
├── tests/
├── src/
│   └── smarthospital/
│       ├── core/
│       ├── agent/
│       ├── search/
│       │   ├── uninformed/
│       │   ├── informed/
│       │   ├── heuristics/
│       │   ├── metrics/
│       │   └── run_all_search/
│       ├── adversarial/
│       ├── inference/
│       ├── fuzzy/
│       ├── application/
│       ├── simulation/
│       └── ui/
└── README.md
```

## Modüller ve Sorumluluklar

| Modül | Görev | Sorumlu |
|---|---|---|
| Core | Ortak veri modelleri ve sözleşmeler | Rol 1 |
| Agent | PEAS, ajan tasarımı ve hastane grafı | Rol 2 |
| Search / Uninformed | BFS, DFS, IDS ve UCS | Rol 3 |
| Search / Informed | Greedy Best-First ve A* | Rol 4 |
| Adversarial / Game | Minimax ve kaynak paylaşımı | Rol 5 |
| Adversarial / Evaluation | Alfa-Beta budama ve değerlendirme | Rol 6 |
| Inference | Tıbbi bilgi tabanı | Rol 7 |
| Inference / Engine | Mantıksal çıkarım ve açıklama | Rol 8 |
| Fuzzy | Mamdani ve Centroid tabanlı triyaj | Rol 9 |
| UI | Flask tabanlı kullanıcı arayüzü | Rol 10 |
| Application / Simulation | Modül entegrasyonu ve simülasyon | Rol 11 |

## Python Paket Standardı

Kaynak kodlar `src/smarthospital/` altında yer almaktadır.

- Paket ve klasör isimleri küçük harflidir.
- Modüller arası bağlantılarda mutlak import kullanılır.
- Mevcut çalışan göreli importlar korunabilir.
- Gereksiz sys.path müdahalelerinden kaçınılır.
- Dosyalar mümkün olduğunca paket üzerinden çalıştırılır.

Örnek import:

```python
from smarthospital.agent.graph.hospital_graph import HastaneGraf
```

## Çalıştırma

Komutlar projenin ana dizininden çalıştırılmalıdır.

macOS / Linux:

```bash
export PYTHONPATH="$PWD/src"
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "$PWD/src"
```

### Web Arayüzünü Başlatma

Python 3.10 veya üzeri kullanılmalıdır.

```bash
python -m pip install -r src/smarthospital/ui/requirements.txt
python -m smarthospital.ui.app
```

Tarayıcıdan http://127.0.0.1:5000 adresini açın.

Arayüz üzerinden beş yapay zekâ modülü ve ortak
hasta senaryoları incelenebilir. Navigasyon ekranında
BFS, DFS, IDS, UCS, Greedy ve A* karşılaştırılır.

### Tüm Testleri Çalıştırma

```bash
python -m pip install pytest
python -m pytest -q
```

Son doğrulama: 62 test başarılı, 0 başarısız.

### Arama Algoritmaları

```bash
python -m smarthospital.search.informed.a_star
python -m smarthospital.search.informed.greedy_best_first
python -m smarthospital.search.informed.demo_informed_search
python -m smarthospital.search.run_all_search.run_all_search
```

### Arama Modülü Testleri

```bash
python tests/SmartHospital.Search.Tests/test_uninformed_search.py
python tests/SmartHospital.Search.Tests/test_informed_search.py
```

Son mimari düzenleme sonrasında doğrulanan sonuçlar:

- Bilgisiz arama: 4/4 test başarılı.
- Bilgili arama: 7/7 test başarılı.
- A*, Greedy, SLD ve Manhattan çıktıları doğrulandı.
- Ortak arama demosu başarıyla çalıştırıldı.

## Dokümantasyon

- [Sistem mimarisi](docs/architecture.md)
- [Modül sözleşmeleri](docs/module-contracts.md)
- [Rol ve görev dağılımı](docs/role-ownership.md)
- [Proje gereksinimleri](docs/requirements-checklist.md)
- [Algoritma karşılaştırmaları](docs/algorithm-comparison.md)
- [Demo senaryoları](docs/demo-scenarios.md)
- [Sentetik veri örnekleri](data/README.md)
- [Test planı](tests/README.md)

## Güncel Proje Durumu

Python paket mimarisi, Application ve Simulation
entegrasyonu ile Flask arayüz bağlantıları tamamlanmıştır.

Beş yapay zekâ modülü ortak senaryolar üzerinden
Application katmanına bağlanmıştır.

Birim ve entegrasyon testlerinde 62/62 başarılı sonuç
alınmıştır. Navigasyon veri bağlantısı beş senaryoda
doğrulanmıştır.

Bu proje akademik simülasyon amacıyla geliştirilmiştir.
Gerçek hasta verisi veya klinik kullanım için tasarlanmamıştır.
