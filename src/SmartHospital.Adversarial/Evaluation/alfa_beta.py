import os
import sys
import time

# Game klasöründeki hamleler ve game_result dosyalarına erişebilmek için
game_klasoru = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Game"))
if game_klasoru not in sys.path:
    sys.path.append(game_klasoru)

from degerlendirme import degerlendir
from hamleler import cocuklari_uret
from game_result import GameResult

ziyaret_sayisi = 0   # gezilen toplam düğüm sayacı
alfa_kesmesi = 0     # MIN düğümlerinde yapılan budama sayacı
beta_kesmesi = 0     # MAX düğümlerinde yapılan budama sayacı


def alpha_beta(durum, derinlik, alpha, beta):
    global ziyaret_sayisi, alfa_kesmesi, beta_kesmesi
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
                beta_kesmesi = beta_kesmesi + 1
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
                alfa_kesmesi = alfa_kesmesi + 1
                break
        return en_iyi


def alpha_beta_en_iyi_hamle(durum, derinlik):
    global ziyaret_sayisi, alfa_kesmesi, beta_kesmesi

    baslangic = time.perf_counter()
    ziyaret_sayisi = 1
    alfa_kesmesi = 0
    beta_kesmesi = 0

    # kaynak yoksa boş sonuç döndür
    if len(durum.kalan_kaynaklar) == 0:
        bitis = time.perf_counter()
        sonuc = GameResult(None, 0, derinlik, 1)
        sonuc.alfa_kesmesi = 0
        sonuc.beta_kesmesi = 0
        sonuc.toplam_budama = 0
        sonuc.sure_ms = round((bitis - baslangic) * 1000, 4)
        return sonuc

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
            beta_kesmesi = beta_kesmesi + 1
            break

    bitis = time.perf_counter()
    gecen_sure_ms = round((bitis - baslangic) * 1000, 4)

    sonuc = GameResult(en_iyi_kaynak, en_iyi_deger, derinlik, ziyaret_sayisi)
    sonuc.alfa_kesmesi = alfa_kesmesi
    sonuc.beta_kesmesi = beta_kesmesi
    sonuc.toplam_budama = alfa_kesmesi + beta_kesmesi
    sonuc.sure_ms = gecen_sure_ms

    return sonuc
