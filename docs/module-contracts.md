# Ortak modül veri sözleşmeleri — görüşme taslağı, henüz karara bağlanmadı

**Amaç:** Her arkadaşın algoritmayı bağımsız yazabilmesi, fakat modülleri birleştirirken veri kaybı olmaması. Aşağıdaki **anlamsal alanlar** asgarî ihtiyaçların önerisidir; Python veri modelleri, alan adları, türleri, fonksiyon imzaları veya JSON anahtarları henüz zorunlu değildir.

| Veri grubu | Kaynak | Kullanıcı | Asgari konuşulacak bilgiler | Kararı verecekler |
|---|---|---|---|---|
| Hasta gözlemleri (`Patient`, `VitalSigns`) | UI / demo verisi | Inference, Fuzzy | kurgu hasta ID, ilgili vital bulgular, birimler, eksik değer yaklaşımı | 7–9, 10–11; rol 1 koordine eder |
| Hastane grafı (`HospitalGraph`) | Agent / harita verisi | Search | düğüm kimliği, bağlantı, yön, ağırlık ve birim, kapalı yol gösterimi | 2–4 |
| Rota ve ölçüm (`RouteResult`, `SearchStep`) | Search | Application / UI / rapor | yöntem adı, rota dizisi, maliyet, süre, genişletilen sayısı, OPEN/CLOSED izi, bulunamadı hali | 3–4, 10–11 |
| Kural açıklaması (`InferenceResult`) | Inference | Application / UI | tetiklenen kurallar, karar, neden-sonuç zinciri, öncelik açıklaması | 7–8, 10–11 |
| Bulanık triyaj (`TriageResult`) | Fuzzy | Application / UI / gerekirse oyun | girdilerin birimleri, katsayı ölçeği, kural izi, Centroid sonucu | 9, 10–11; kullanım için 5–6 |
| Oyun durumu ve karar (`ResourceState`, `GameResult`) | Senaryo / Adversarial | Application / UI | kaynak türleri, hamleler, fayda, derinlik, ziyaret/budama sayısı | 5–6, 10–11 |

## Roller için görüşme sırası (özellikle erken)
1. **2 ↔ 3–4:** Grafın düğüm/kenar ve koridor ağırlığı sözleşmesi (aynı haritayı paylaşacaklar).
2. **7–8 ↔ 9:** Ortak hasta girdisinin hangi alanlarını kullanacaklar (aynı vakayı değerlendirecekler).
3. **3–4 ↔ 11:** Arama metriklerinin ve adımların rapor formatı.
4. **5–6 ↔ 9, 11:** Kaynak oyununa risk puanı girecek mi, girecekse hangi ölçekte?
5. **10 ↔ 11:** UI'da tek bir birleşik sonuç nasıl gösterilecek?

## Karar alınmadan yapılabilecekler
- Rollerin algoritma mantığını ve örneklerini kendi alanlarında çalışması.
- Birim test senaryosu planlamak ve örnek veri üzerinde tasarım yapmak.
- Ortak `Core` modelleri için öneri sunmak; **metot/alan adlarını tek taraflı kesinleştirmemek**.

## Sözleşmeyi karara bağlama kaydı
| Veri/sözleşme | Onaylanan tür ve alanlar | Alanların birimi | Üreten/alıcı | Onaylayan roller | Tarih |
|---|---|---|---|---|---|
| Hasta | Bekliyor | Bekliyor | Bekliyor | Bekliyor | — |
| Graf | Bekliyor | Bekliyor | Bekliyor | Bekliyor | — |
| Rota | Bekliyor | Bekliyor | Bekliyor | Bekliyor | — |
| Triyaj | Bekliyor | Bekliyor | Bekliyor | Bekliyor | — |
| Kaynak | `Kaynak(isim: str, deger: int)`, `Durum(kalan_kaynaklar, sira, max_puan, min_puan)`, `GameResult` ve `gui_icin_karar_analizi()` `dict` çıktısı (`onerilen_kaynak`, `optimal_fayda_puani`, `budanan_dugum_sayisi`, `arama_tasarrufu_yuzde`, `alfa_kesme_sayisi`, `beta_kesme_sayisi`) | Puan (birimsiz ağırlık), düğüm sayısı (adet), tasarruf (%), süre (ms) | Üreten: Roller 5–6 / Alıcı: Roller 10–11 | Roller 5, 6, 10 | 04.12.2026 |
