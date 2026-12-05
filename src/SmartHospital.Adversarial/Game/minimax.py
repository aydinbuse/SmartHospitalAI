import os
import sys

# Evaluation klasorundeki degerlendirme.py dosyasina erismek icin yol ekle
evaluation_klasoru = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "Evaluation")
)
if evaluation_klasoru not in sys.path:
    sys.path.append(evaluation_klasoru)

from degerlendirme import degerlendir
from hamleler import cocuklari_uret

ziyaret_sayisi = 0  # kac dugum gezildigini sayar


def minimax(durum, derinlik):
    """Verilen durum ve derinlik icin Minimax skorunu hesaplar."""
    global ziyaret_sayisi
    ziyaret_sayisi = ziyaret_sayisi + 1

    # Kaynak kalmadiysa veya derinlik sinirina ulasildiysa durumu degerlendir
    if len(durum.kalan_kaynaklar) == 0 or derinlik == 0:
        return degerlendir(durum)

    cocuklar = cocuklari_uret(durum)

    if durum.sira == "MAX":
        # MAX en buyuk degeri secer
        en_iyi = float("-inf")
        for cocuk in cocuklar:
            deger = minimax(cocuk, derinlik - 1)
            if deger > en_iyi:
                en_iyi = deger
        return en_iyi
    else:
        # MIN en kucuk degeri secer
        en_iyi = float("inf")
        for cocuk in cocuklar:
            deger = minimax(cocuk, derinlik - 1)
            if deger < en_iyi:
                en_iyi = deger
        return en_iyi
