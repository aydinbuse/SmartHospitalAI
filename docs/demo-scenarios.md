# Canlı demo — Roller 10 ve 11

Senaryolar `src/smarthospital/ui/data/scenarios.py` içinde tanımlanır. Uygulama ana sayfasından senaryo seçilir; seçilen senaryo modül sayfalarında korunur. Kurulum ve çalıştırma için [ana README](../README.md#kurulum-ve-çalıştırma) kullanılabilir.

| Senaryo | Sentetik hasta sayısı | İncelenecek bölüm |
|---|---:|---|
| A — Triyaj + açıklama | 2 | Bulanık triyaj ve mantıksal çıkarım |
| B — Kaynak paylaşımı | 3 | Minimax / Alfa-Beta |
| C — Rota karşılaştırması | 1 | Altı arama algoritması |
| E2E — Uçtan uca sistem akışı | 2 | Birleşik karar süreci |
| RND — Rastgele hasta simülasyonu | 6 | Tüm modüller; varsayılan seed: 42 |

## Senaryo A: Triyaj + açıklama

H-101 ve H-102 olguları üzerinden aciliyet puanı, triyaj kategorisi, üyelik dereceleri ve uygulanan kurallar incelenir. Kural tabanlı çıkarımın ürettiği kaynak önerisi, bulanık triyaj ve rota seçiminde kullanılan bilgilerden biridir. H-101 için örnek çıkarım izi [kural açıklamaları](rule-explanations.md) belgesindedir.

## Senaryo B: Kaynak paylaşımı

H-201, H-202 ve H-203 olguları değerlendirilir. Kaynak gereksinimi bulunan geçerli hastalar oyun modeline alınır. En az iki rakip varsa Minimax ve Alfa-Beta sonuçları, ziyaret edilen/budanan düğümler ve arama tasarrufu karşılaştırılır. Derinlik varsayılan olarak 4'tür.

## Senaryo C: Rota karşılaştırması

H-301 olgusu için triyajdan hedef birime rota hesaplanır. Aynı başlangıç ve hedef üzerinde BFS, DFS, IDS, UCS, Greedy Best-First ve A* sonuçları; yol maliyeti, genişletilen düğüm sayısı ve süre açısından karşılaştırılır. Kat planı ile düğüm listesi incelenir.

## Uçtan uca sistem akışı

H-401 ve H-402 olguları ile hasta verisi, çıkarım, triyaj, rota ve kaynak oyunu arasındaki bağlantılar incelenir. Rastgele hasta simülasyonunda seed değiştirilerek farklı altı hastalık kümeler üretilebilir; aynı seed ile senaryo yeniden oluşturulabilir.

## Sunumda kullanılacak sıra

12 dakikalık sunum/demo için önerilen sıra: proje amacı ve PEAS (2 dk), navigasyon (3 dk), kaynak paylaşımı (2 dk), çıkarım ve bulanık triyaj (3 dk), uçtan uca akış (2 dk). Ardından 8 dakikalık teknik soru-cevap. Canlı sunumdan önce tarayıcıda tüm sayfalar açılarak grafik ve tablolar kontrol edilmelidir.
