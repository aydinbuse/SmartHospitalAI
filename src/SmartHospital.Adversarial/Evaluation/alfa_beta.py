import os
import sys

# Game klasöründeki hamleler ve game_result dosyalarına erişebilmek için
game_klasoru = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Game"))
if game_klasoru not in sys.path:
    sys.path.append(game_klasoru)

from degerlendirme import degerlendir
from hamleler import cocuklari_uret
from game_result import GameResult

ziyaret_sayisi = 0  # gezilen düğüm sayacı


def alpha_beta(durum, derinlik, alpha, beta):
    global ziyaret_sayisi
    ziyaret_sayisi = ziyaret_sayisi + 1

    # kaynak kalmadıysa veya derinlik sınırına ulaşıldıysa durumu değerlendir
    if len(durum.kalan_kaynaklar) == 0 or derinlik == 0:
        return degerlendir(durum)

    cocuklar = cocuklari_uret(durum)

    if durum.sira == "MAX":
        en_iyi = -1000
        for cocuk in cocuklar:
            deger = alpha_beta(cocuk, derinlik - 1, alpha, beta)
            if deger > en_iyi:
                en_iyi = deger
            if en_iyi > alpha:
                alpha = en_iyi
            # Beta kesmesi: MIN zaten daha küçük bir dal bulduğu için bu dala girmez
            if beta <= alpha:
                break
        return en_iyi
    else:
        en_iyi = 1000
        for cocuk in cocuklar:
            deger = alpha_beta(cocuk, derinlik - 1, alpha, beta)
            if deger < en_iyi:
                en_iyi = deger
            if en_iyi < beta:
                beta = en_iyi
            # Alfa kesmesi: MAX zaten daha büyük bir dal bulduğu için bu dala girmez
            if beta <= alpha:
                break
        return en_iyi


def alpha_beta_en_iyi_hamle(durum, derinlik):
    global ziyaret_sayisi

    # kaynak yoksa boş sonuç döndür
    if len(durum.kalan_kaynaklar) == 0:
        return GameResult(None, 0, derinlik, 1)

    ziyaret_sayisi = 1
    alpha = -1000
    beta = 1000

    cocuklar = cocuklari_uret(durum)
    en_iyi_deger = -1000
    en_iyi_kaynak = None

    for i in range(len(cocuklar)):
        deger = alpha_beta(cocuklar[i], derinlik - 1, alpha, beta)
        if deger > en_iyi_deger:
            en_iyi_deger = deger
            en_iyi_kaynak = durum.kalan_kaynaklar[i]
        if en_iyi_deger > alpha:
            alpha = en_iyi_deger
        if beta <= alpha:
            break

    return GameResult(en_iyi_kaynak, en_iyi_deger, derinlik, ziyaret_sayisi)
