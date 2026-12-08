# Sistem mimarisi — Rol 1

## Proje sınırı

SmartHospitalAI, hastane içindeki acil vaka ve robot hareketini modelleyen bir akademik simülasyondur. Beş modül PEAS ve hastane grafı, arama, Minimax/Alfa-Beta, mantıksal çıkarım ve bulanık triyajdır. Sistem gerçek hasta tedavisi için kullanılmaz.

## Bileşenler ve veri akışı

```text
Kullanıcı / sentetik senaryo
            |
            v
     UI (Flask, Rol 10) <---- Simulation (hasta üretimi, Rol 11)
            |
            v
     UI köprüsü (_bridge.py)
            |
            v
     Application (integration.py, Rol 11)
            |
            +--> Inference (7,8) --> Fuzzy (9)
            |          |                 |
            |          +---- kaynak / triyaj kategorisi
            |                            |
            +--> Agent (2) grafı ------> Search (3,4)
            |
            +--> Adversarial (5,6): kaynak oyunu
            |
            v
     Birleşik sonuç --> UI
```

`run_scenario` her hasta için `run_case` çağırır. Geçerli olgularda önce mantıksal çıkarım, sonra bulanık triyaj, ardından hedef birim seçimi ve A* rota hesabı yapılır. Hasta olgularından sonra `run_resource_game` çalışır. Kaynak gereksinimi olan en az iki geçerli rakip bulunduğunda Minimax/Alfa-Beta analizi yürütülür. Harita verisi ve altı algoritmanın karşılaştırması UI tarafından ayrı çağrılarla alınır.

## Veri nereden gelir, kime gider?

| Kaynak | Çıktı | Alıcı |
|---|---|---|
| UI senaryoları / Simulation | Sentetik hasta gözlemleri | Application, Inference, Fuzzy |
| Agent | 25 düğüm, 31 fiziksel bağlantı (62 yönlü kenar) | Search, Application |
| Inference | Kaynak önerisi, kural adımları ve açıklama | Fuzzy, Application, UI |
| Fuzzy | Aciliyet puanı, triyaj kategorisi ve üyelikler | Application, Adversarial, UI |
| Search | Rota, maliyet, süre ve genişletilen düğüm sayısı | Application, UI |
| Adversarial | Kaynak kararı ve Minimax/Alfa-Beta ölçümleri | Application, UI |

## Katman sınırları

- `agent`, `search`, `adversarial`, `inference` ve `fuzzy` kendi alanlarına ait algoritma ve modelleri içerir.
- `application/integration.py` modülleri bağlar; `run_scenario`, `get_map_data` ve `compare_routes` UI için temel giriş noktalarıdır.
- `simulation` sentetik hasta üretimi ve algoritma karşılaştırma senaryolarını içerir.
- `ui/modules/_bridge.py` Application sonuçlarını alır; UI modülleri bu sonuçları HTML şablonlarına uygun biçimde düzenler. Rastgele hasta üretimi için Simulation bağlantısı da kullanılır.
- `core` ortak veri sözleşmeleri için ayrılan pakettir; mevcut sürümde uygulanmış ortak veri sınıfları yoktur. Veri modelleri ilgili modüllerde, birleşik sonuçlar ise Application sözlüklerinde tutulur.

Fonksiyonlar ve çıktı alanları için [Application README](../src/smarthospital/application/README.md) ve [UI README](../src/smarthospital/ui/README.md) belgelerine bakılabilir. [Modül sözleşmeleri](module-contracts.md) geliştirme sürecindeki tasarım ve koordinasyon kaydını içerir.

## Entegrasyon kontrolleri

- Hasta kimlikleri, rota başlangıç/hedef düğümleri ve veri alanları uyumlu olmalıdır.
- Arama algoritmaları aynı graf ve aynı rota koşullarında karşılaştırılmalıdır.
- Minimax ve Alfa-Beta aynı oyun ağacı ve derinlikle karşılaştırılmalıdır.
- Geçersiz hasta girdileri, ulaşılamayan hedefler ve yetersiz rakip sayısı kontrollü sonuçlarla ele alınmalıdır.
