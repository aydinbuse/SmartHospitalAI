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

Arama bir derinlik sınırıyla yapılır. Yani program en fazla belirli sayıda hamle ileriyi düşünür. Derinlik bitince veya kaynak kalmayınca Minimax statik değerlendirme fonksiyonunu çağırır. Kaynak kalmadıysa oyun bitmiştir ve değer MAX'in puanı eksi MIN'in puanıdır. Derinlik bittiği halde kaynak kaldıysa, fonksiyon (Rol 6 tarafından geliştirildi) sırası gelen tarafa kalan kaynaklardan bir pay ekler: en büyük kaynağın yarısı ile kalan kaynakların ortalamasının dörtte biri. Örnek: kaynak değerleri 5, 8 ve 3 iken derinlik 1'de sonuç 4.5 (4 düğüm), derinlik 2'de 5.25 (10 düğüm), derinlik 3'te 6 (16 düğüm) olur. Derinlik arttıkça sonuç oyunun gerçek değerine (6) yaklaşır, ama daha çok düğüm gezilir.

## Aynı ağaçta Minimax/Alfa-Beta karşılaştırması

## Budanan düğümler ve tasarruf
