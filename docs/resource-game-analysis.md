# Rekabetçi kaynak tahsisi — Roller 5 ve 6

## Oyuncular, sıfır toplamlı fayda

Oyunda iki taraf var: MAX (acil vakalar) ve MIN (planlı operasyonlar). İki taraf aynı kaynakları paylaşmaya çalışır.
Bu oyun sıfır toplamlıdır, yani bir tarafın kazandığı diğer tarafın kaybıdır.
Oyun bittiğinde durumun değeri MAX'in puanı eksi MIN'in puanıdır. Sonuç pozitifse acil taraf önde, negatifse planlı taraf öndedir.

## Hamleler ve kaynak kısıtları

Her hamlede sırası gelen taraf, masada kalan kaynaklardan birini seçer. Seçilen kaynak listeden çıkar.
O tarafın puanı, kaynağın değeri (hastanın aciliyet puanı) kadar artar. Sonra sıra diğer tarafa geçer.
Her kaynak sadece bir kez alınabilir. Kaynak kalmayınca oyun biter.

## Derinlik ve statik değerlendirme
Arama ağacında belirlenen derinlik sınırına (`derinlik == 0`) ulaşıldığında veya masada dağıtılacak kaynak kalmadığında düğümün fayda puanı `src/SmartHospital.Adversarial/Evaluation/degerlendirme.py` içerisindeki `degerlendir(durum)` fonksiyonu ile hesaplanır.

* **Oyun Sonu (Terminal) Durumu:** Masada kaynak kalmadığında (`len(durum.kalan_kaynaklar) == 0`) sezgisel tahmin yapılmaz; doğrudan gerçekleşen puan farkı (`durum.max_puan - durum.min_puan`) döndürülür.
* **Derinlik Sınırı (Non-Terminal) Durumu:** Kalan kaynakların en yüksek değeri (`V_max`) ve ortalaması (`V_ort`) üzerinden hamle sırasının (`durum.sira`) getirdiği avantaj (tempo) hesaplanır:

> **f(s) = (Puan_MAX - Puan_MIN) ± (0.5 × V_max + 0.25 × V_ort)**

Sıra `"MAX"` (Acil Vaka Triyaj Masası) tarafındaysa kalan en kritik kaynağı seçme önceliği onda olduğu için sıra etkisi skora pozitif eklenir; sıra `"MIN"` (Planlı Operasyon Yönetimi) tarafındaysa skordan düşülür.

Arama ağacında belirlenen derinlik sınırına (derinlik = d) ulaşıldığında veya masada dağıtılacak kaynak kalmadığında düğümün fayda puanı src/SmartHospital/Adversarial/Evaluation/degerlendirme.py içerisindeki degerlendir(durum) fonksiyonu ile hesaplanır:

* *Oyun Sonu (Terminal) Durumu:* Masada kaynak kalmadığında (len(durum.kalan_kaynaklar) == 0) sezgisel tahmin yapılmaz; doğrudan gerçekleşen puan farkı (durum.max_puan - durum.min_puan) döndürülür.
* *Derinlik Sınırı (Non-Terminal) Durumu:* Kalan kaynakların en yüksek değeri (V_max) ve ortalaması (V_ort) üzerinden hamle sırasının (durum.sira) getirdiği avantaj (tempo) hesaplanır:
  f(s) = (Puan_MAX - Puan_MIN) ± (0.5 × V_max + 0.25 × V_ort)
* *Sıra Etkisi:* MAX (Acil Vaka Triyaj Masası) tarafındaysa kalan en kritik kaynağı seçme önceliği onda olduğu için sıra etkisi skora pozitif eklenir; sıra MIN (Planlı Operasyon Yönetimi) tarafındaysa skordan düşülür.

*Örnek Değerlendirme ve Derinlik Etkisi:*
Masada kalan kaynak değerleri 5, 8 ve 2 iken arama derinliği arttıkça hesaplanan değerlendirme puanı ve incelenen düğüm sayısı şu şekilde değişir:
* *Derinlik 1:* Sonuç 4.5 (4 düğüm)
* *Derinlik 2:* Sonuç 5.25 (10 düğüm)
* *Derinlik 3:* Sonuç 6 (16 düğüm)

## Aynı ağaçta Minimax/Alfa-Beta karşılaştırması
`src/SmartHospital.Adversarial/Evaluation/budama_analiz.py` modülü kullanılarak standart Minimax (`en_iyi_hamle_bul`) ve Alfa-Beta Budama (`alpha_beta_en_iyi_hamle`) algoritmaları **birebir aynı başlangıç durumu, aynı statik değerlendirme fonksiyonu ve aynı derinlik sınırında** çalıştırılmıştır.

* **Doğruluk Tutarlılığı (`tutarli_mi`):** Alfa-Beta budama algoritması, ağacın sonucunu değiştirmeyecek dalları elediği için tüm senaryo ve derinliklerde Minimax ile **birebir aynı optimal fayda puanını ve aynı en iyi hamleyi** üretmektedir.
* **Arayüz Entegrasyonu:** `Evaluation/senaryo_ve_gui.py` içerisindeki `gui_icin_karar_analizi()` fonksiyonu üzerinden `coklu_travma`, `yogun_bakim_krizi` ve `gece_nobeti` senaryoları için kıyaslama metrikleri düz sözlük (`dict`) formatında dışa aktarılmaktadır.

## Budanan düğümler ve tasarruf
Alfa-Beta budama prosedürü (`Evaluation/alfa_beta.py`), MAX düğümlerinde `beta <= alpha` koşulu sağlandığında **Beta kesmesi**, MIN düğümlerinde `beta <= alpha` koşulu sağlandığında **Alfa kesmesi** uygulayarak kalan alt dalları ziyaret etmez.

Arama tasarrufu oranı şu formülle hesaplanır:

> **Arama Tasarrufu (%) = ((N_Minimax - N_αβ) / N_Minimax) × 100**

| Senaryo / Kaynak Sayısı | Derinlik | Minimax Düğüm (N_Minimax) | Alfa-Beta Düğüm (N_αβ) | Budanan Düğüm | Alfa / Beta Kesmesi | Arama Tasarrufu (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Temel Test (3 Kaynak: 5, 8, 3) | 3 | 16 | 14 | 2 | 1 / 0 | %12.50 |
| 5 Kaynaklı Kriz Senaryosu | 3 | 86 | 32 | 54 | 4 / 3 | %62.79 |
| 5 Kaynaklı Kriz Senaryosu | 4 | 206 | 54 | 152 | 18 / 3 | %73.79 |
| 5 Kaynaklı Kriz Senaryosu | 5 | 326 | 76 | 250 | 18 / 10 | %76.69 |
