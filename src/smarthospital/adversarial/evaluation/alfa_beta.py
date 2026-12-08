import time

from smarthospital.adversarial.evaluation.degerlendirme import degerlendir
from smarthospital.adversarial.game.hamleler import cocuklari_uret
from smarthospital.adversarial.game.game_result import GameResult

ziyaret_sayisi = 0   # gezilen toplam düğüm sayacı
alfa_kesmesi = 0     # MIN düğümlerinde yapılan budama sayacı
beta_kesmesi = 0     # MAX düğümlerinde yapılan budama sayacı


def alpha_beta(durum, derinlik, alpha, beta):
    global ziyaret_sayisi, alfa_kesmesi, beta_kesmesi
    ziyaret_sayisi = ziyaret_sayisi + 1

    if len(durum.kalan_kaynaklar) == 0 or derinlik <= 0:
        return degerlendir(durum)

    cocuklar = cocuklari_uret(durum)

    if durum.sira == "MAX":
        en_iyi = float("-inf")
        for cocuk in cocuklar:
            deger = alpha_beta(cocuk, derinlik - 1, alpha, beta)
            if deger > en_iyi:
                en_iyi = deger
            if en_iyi > alpha:
                alpha = en_iyi
            if beta <= alpha:
                beta_kesmesi = beta_kesmesi + 1
                break
        return en_iyi
    else:
        en_iyi = float("inf")
        for cocuk in cocuklar:
            deger = alpha_beta(cocuk, derinlik - 1, alpha, beta)
            if deger < en_iyi:
                en_iyi = deger
            if en_iyi < beta:
                beta = en_iyi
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

    if len(durum.kalan_kaynaklar) == 0:
        bitis = time.perf_counter()
        sonuc = GameResult(None, 0, derinlik, 1)
        sonuc.alfa_kesmesi = 0
        sonuc.beta_kesmesi = 0
        sonuc.toplam_budama = 0
        sonuc.sure_ms = round((bitis - baslangic) * 1000, 4)
        return sonuc

    alpha = float("-inf")
    beta = float("inf")

    cocuklar = cocuklari_uret(durum)
    en_iyi_kaynak = None

    if durum.sira == "MAX":
        en_iyi_deger = float("-inf")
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
    else:
        en_iyi_deger = float("inf")
        for i in range(len(cocuklar)):
            deger = alpha_beta(cocuklar[i], derinlik - 1, alpha, beta)
            if deger < en_iyi_deger:
                en_iyi_deger = deger
                en_iyi_kaynak = durum.kalan_kaynaklar[i]
            if en_iyi_deger < beta:
                beta = en_iyi_deger
            if beta <= alpha:
                alfa_kesmesi = alfa_kesmesi + 1
                break

    bitis = time.perf_counter()
    gecen_sure_ms = round((bitis - baslangic) * 1000, 4)

    sonuc = GameResult(en_iyi_kaynak, en_iyi_deger, derinlik, ziyaret_sayisi)
    sonuc.alfa_kesmesi = alfa_kesmesi
    sonuc.beta_kesmesi = beta_kesmesi
    sonuc.toplam_budama = alfa_kesmesi + beta_kesmesi
    sonuc.sure_ms = gecen_sure_ms

    return sonuc