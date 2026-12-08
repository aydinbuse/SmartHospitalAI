
# SmartHospitalAI — Hastane İçi Akıllı Acil Müdahale Sistemi

**ISE 315 — Yapay Zekâya Giriş**

## Proje Hakkında

SmartHospitalAI, hastane içindeki acil müdahale süreçlerini yapay zekâ algoritmalarıyla modelleyen bir simülasyon projesidir.

Proje; hastane içi rota planlama, kritik kaynak paylaşımı, hasta önceliklendirme ve kural tabanlı karar destek süreçlerini bütünleşik bir sistemde ele almaktadır.

## Proje Modülleri

| Modül | Kullanılan Yöntemler |
|---|---|
| Ajan Tasarımı | PEAS, durum uzayı ve hastane grafı |
| Hastane İçi Navigasyon | BFS, DFS, IDS, UCS, Greedy Best-First ve A* |
| Kritik Kaynak Paylaşımı | Minimax ve Alfa-Beta budama |
| Mantıksal Çıkarım | IF-THEN kuralları, ileri ve geri zincirleme |
| Bulanık Triyaj | Mamdani bulanık çıkarım ve Centroid durulaştırma |

Tüm modüller Application katmanı üzerinden bütünleştirilmiş ve Flask tabanlı web arayüzüne bağlanmıştır. Ortak hasta senaryoları üzerinden algoritma sonuçları, performans karşılaştırmaları ve karar süreçleri incelenebilmektedir.

## Kullanılan Teknolojiler

- Python
- Flask
- HTML, CSS, JavaScript
- Bootstrap
- Jinja2
- Pytest ve unittest

## Proje Yapısı

```text
SmartHospitalAI/
├── data/                    # Örnek veriler
├── docs/                    # Proje dokümantasyonu
├── results/                 # Analiz ve karşılaştırma sonuçları
├── tests/                   # Birim ve entegrasyon testleri
├── src/
│   └── smarthospital/
│       ├── core/            # Ortak veri modelleri
│       ├── agent/           # Ajan tasarımı ve hastane grafı
│       ├── search/          # Arama algoritmaları
│       ├── adversarial/     # Minimax ve Alfa-Beta
│       ├── inference/       # Mantıksal çıkarım
│       ├── fuzzy/           # Bulanık triyaj
│       ├── application/     # Modül entegrasyonu
│       ├── simulation/      # Simülasyon ve analiz
│       └── ui/              # Web arayüzü
└── README.md
```

## Kurulum ve Çalıştırma

Python 3.10 veya üzeri gereklidir. Aşağıdaki komutlar proje ana dizininden çalıştırılmalıdır.

### macOS / Linux

```bash
python3 -m pip install -r src/smarthospital/ui/requirements.txt
export PYTHONPATH="$PWD/src"
python3 -m smarthospital.ui.app
```

### Windows (PowerShell)

```powershell
python -m pip install -r src/smarthospital/ui/requirements.txt
$env:PYTHONPATH = "$PWD/src"
python -m smarthospital.ui.app
```

Uygulama başlatıldıktan sonra tarayıcı üzerinden aşağıdaki adrese erişilebilir:

http://127.0.0.1:5000

## Testler

PYTHONPATH ayarı yapıldıktan sonra birim ve entegrasyon testleri aşağıdaki komutlarla çalıştırılabilir:

```bash
python -m pip install pytest
python -m pytest -q
```

## Dokümantasyon

- [Sistem Mimarisi](docs/architecture.md)
- [Modül Sözleşmeleri](docs/module-contracts.md)
- [Ekip ve Görev Dağılımı](docs/role-ownership.md)
- [Proje Gereksinimleri](docs/requirements-checklist.md)
- [Algoritma Karşılaştırmaları](docs/algorithm-comparison.md)
- [Demo Senaryoları](docs/demo-scenarios.md)
- [Test Dokümantasyonu](tests/README.md)

---

