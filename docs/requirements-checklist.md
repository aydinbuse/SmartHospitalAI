# ISE 315 — Zorunlu kriterler (kontrol listesi)

> İşaretli maddeler kaynak kodu, test veya simülasyon çıktısı üzerinden kontrol edilen teknik kriterlerdir. Bu liste öğretim elemanının puanlandırması veya onayı değildir. Canlı demo, teslim ve bireysel savunma ayrıca doğrulanmalıdır.

## Modül 1 — PEAS (10 puan)
- [x] Performance, Environment, Actuators, Sensors tablosu ve gerekçeleri
- [x] Gözlemlenebilirlik, determinizm, epizodik/ardışık, dinamiklik, ajan sayısı ve gerekçeler

## Modül 2 — Arama (25 puan)
- [x] Hastane içi G=(V,E) durum uzayı ve örnek harita
- [x] BFS, **DFS veya IDS**, UCS
- [x] Greedy Best-First ve A*
- [x] Uygun Manhattan veya kuş uçuşu uzaklığı (SLD) sezgiseli
- [x] OPEN ve CLOSED kaydı / görselleştirmesi
- [x] Her yöntem için yol maliyeti, süre ve genişletilen düğüm sayısının karşılaştırılması

## Modül 3 — Rekabetçi karar (20 puan)
- [x] Sınırlı kaynaklar için iki oyunculu sıfır toplamlı oyun
- [x] Minimax ve Alfa-Beta algoritmaları
- [x] Derinlik sınırı ve statik değerlendirme fonksiyonu
- [x] **Aynı oyun ağacında** ziyaret/budama ve tasarruf oranı

## Modül 4 — Mantıksal çıkarım (20 puan)
- [x] IF-THEN kurallar, tıbbi olgular, Modus Ponens
- [x] İleri **veya** geri zincirleme
- [x] Çakışan kuralların önceliği
- [x] Adım adım neden-sonuç açıklaması

## Modül 5 — Bulanık triyaj (15 puan)
- [x] Üçgen **veya** yamuk uygun üyelik fonksiyonu formülasyonu
- [x] Mamdani min-max çıkarımı
- [x] Centroid durulaştırma ve aciliyet katsayısı

## Demo (10 puan)
- [ ] Çalışan GUI ve parametre girişi
- [ ] Hastane haritası/rota, triyaj, kaynak paylaşımı canlı senaryosu
- [ ] Gereken karşılaştırma ölçümleri gösterilebiliyor

## Teslim ve savunma
- [ ] GitHub depo + gerçek bireysel commit geçmişi
- [ ] Teknik rapor + 11 kişilik rol tablosu (hoca onayı bekleniyor)
- [ ] Çalışır canlı demo
- [ ] 12 dakikalık sunum/demo, 8 dakika teknik soru-cevap hazırlığı
- [ ] Her öğrenci kodunun ve yönteminin mantığını açıklayabiliyor

## Teknik doğrulama notu

- `PYTHONPATH=src python -m pytest -q`: 62 test başarılı.
- Minimax testi ve sekiz Minimax/Alfa-Beta karşılaştırmasında oyun değerleri kontrol edildi.
- Beş senaryonun Application ve navigasyon veri bağlantıları çalıştırıldı; her senaryoda altı arama algoritmasının sonuçları alındı.
- Flask sayfalarının tarayıcıda görüntülenmesi, gerçek commit geçmişi, teknik rapor ve sunum hazırlığı bu kontrolün kapsamında doğrulanmadı.
