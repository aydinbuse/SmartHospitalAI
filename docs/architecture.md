# Sistem mimarisi — Rol 1 (plan / ortak tartışma)

## Proje sınırı
Hastane içinde acil vaka/robot hareketini temsil eden bir **simülasyon** geliştirilmektedir. Zorunlu beş modül: PEAS + graf, arama, Minimax/Alfa-Beta, mantıksal çıkarım ve bulanık triyaj. Tıbbi kararlar gerçek hasta tedavisi için kullanılmayacak.

## Mantıksal bileşenler ve veri yönü

```text
             Kullanıcı / demo senaryosu
                        |
                        v
                UI (Rol 10, Flask)
                        |
                        v
           Application + Simulation (11)
             /        |          \
            v         v           v
       Inference(7,8) Fuzzy(9)    Agent(2) --graf--> Search(3,4)
             \        /                 \           /
              [risk/izah]               [rota/metrikler]
                     \                 /
                    [kaynak durumu / talepler]
                                |
                                v
                         Adversarial(5,6)
                                |
                                v
                       Birleşik demo sonucu
                                |
                                v
                           UI/rapor
```

**Bu şema veri bağımlılıklarını anlatan olası akıştır; katı çalıştırma sırası değildir.** Örneğin rota, kaynak seçimi sonrasında çalışabilir veya algoritma karşılaştırma amacıyla bağımsız koşturulabilir. Bu bağlama kararı rol 11 ve ilgili kişilerle netleşir.

## Veri nereden gelir, kime gider?

| Kaynak | Çıktı | Alıcı | Sorumlu |
|---|---|---|---|
| Kullanıcı girdisi / sentetik hasta dosyası | Hasta gözlemleri | Inference, Fuzzy | 10 / 7–9 / 11 |
| Sentetik harita dosyası | Düğüm/koridor grafı | Search | 2 / 3–4 |
| Search | Yol, maliyet, süre, genişletilen düğümler, OPEN/CLOSED | Application, UI, rapor | 3–4 / 11 |
| Inference | Kural sonucu ve açıklama izleri | Application, UI, kaynak oyununa gereken alanlar *varsa* | 7–8 / 11 |
| Fuzzy | Risk/aciliyet katsayısı | Application, UI, kaynak oyununa gereken alanlar *varsa* | 9 / 11 |
| Adversarial | Karar + Minimax/Alfa-Beta karşılaştırması | Application / UI / rapor | 5–6 / 11 |

`src/smarthospital/core` tüm modüllerin **ortak konuşma biçimi** için ayrılmıştır. Giriş/çıkış alanları henüz kesin değildir; [module-contracts.md](module-contracts.md) üzerinde ilgili rollerle kararlaştırılacak.

## Bağımlılık sınırları (mimari öneri)
- Core başka alan modülüne bağımlı değildir.
- Agent, Search, Adversarial, Inference ve Fuzzy gerektiğinde Core üzerinden ortak Python veri yapılarını kullanacak şekilde tasarlanır; algoritmalar birbirinin iç koduna bağımlı olmayacak şekilde tasarlanır.
- Application modülleri çağırır ve sonuçları birleştirir; Simulation tekrarlanabilir senaryoları koşturur.
- UI sadece Application ile iletişim kurar; algoritma mantığı ekrana taşınmaz.

Bu **katmanlama projenin hedef katman mimarisidir**; ekip tarafından onaylanmayan Python veri modelleri veya fonksiyon imzaları dayatılmış değildir. UI için Flask kullanılmaktadır. Nihai veri sözleşmeleri ve çağrı sırası entegrasyon sırasında doğrulanacaktır.

## Birleşim noktasında gerekli kontroller
1. Hasta ve vaka kimlikleri modüllerde aynı olmalı.
2. Harita düğüm kimlikleri ve rota başlangıç/hedef düğümleri uyuşmalı.
3. Arama maliyet birimi ile sezgisel mesafe birimi uyumlu olmalı.
4. Risk katsayısı ölçeği tüketen modüller tarafından bilinmeli.
5. Minimax ve Alfa-Beta **aynı** oyun ağacı/kurallarda ölçülmeli.
6. Geçersiz veri, ulaşılamayan hedef ve kaynak yetersizliğinde sonuç biçimi ortaklaştırılmalı.