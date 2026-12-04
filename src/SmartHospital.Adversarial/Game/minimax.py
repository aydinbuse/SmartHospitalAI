import os
import sys

# Evaluation klasöründeki degerlendirme.py dosyasına erişebilmek için
evaluation_klasoru = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Evaluation"))
if evaluation_klasoru not in sys.path:
    sys.path.append(evaluation_klasoru)

from degerlendirme import degerlendir
from hamleler import cocuklari_uret

ziyaret_sayisi = 0   # kaç düğüm gezdiğimizi sayar

def minimax(durum, derinlik):
    global ziyaret_sayisi
    ziyaret_sayisi = ziyaret_sayisi + 1

    # kaynak kalmadıysa veya derinlik bittiyse durumu değerlendir
    if len(durum.kalan_kaynaklar) == 0 or derinlik == 0:
        return degerlendir(durum)

    cocuklar = cocuklari_uret(durum)

    if durum.sira == "MAX":
        # MAX en büyük değeri seçer
        en_iyi = -1000
        for cocuk in cocuklar:
            deger = minimax(cocuk, derinlik - 1)
            if deger > en_iyi:
                en_iyi = deger
        return en_iyi
    else:
        # MIN en küçük değeri seçer
        en_iyi = 1000
        for cocuk in cocuklar:
            deger = minimax(cocuk, derinlik - 1)
            if deger < en_iyi:
                en_iyi = deger
        return en_iyi
