# Simülasyon verileri

Bu klasörde yalnızca **kurgusal** hasta ve hastane verileri kullanılacak. **Gerçek hasta bilgilerini yüklemeyin.**

## Kullanım planı
| Veri | Kim hazırlar? | Kim kullanır? | Amaç |
|---|---|---|---|
| Hastane grafı | Rol 2 | Roller 3–4 ve 11 | Düğümler, koridorlar, ağırlıklar; başlangıç/hedef |
| Kurgusal hastalar | İlgili 7–9, 10–11 | Inference, Fuzzy, UI | Aynı vaka üzerinden risk/kurallar |
| Kurgusal kaynak durumu | Roller 5–6 | Adversarial, Application | Sınırlı kaynak paylaşımı |
| Demo senaryosu | Rol 11, ilgili roller | Uygulama ve testler | Tekrarlanabilir canlı gösterim |



Verinin kullanıcı arayüzünden mi, JSON dosyalarından mı okunacağı senaryoya göre değişebilir; önemli olan bütün modüllerin **aynı kimlikleri ve birimleri** anlamasıdır. [Veri sözleşmeleri](../docs/module-contracts.md).
