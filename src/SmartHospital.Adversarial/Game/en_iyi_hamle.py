import minimax
from game_result import GameResult
from hamleler import cocuklari_uret


def en_iyi_hamle_bul(durum, derinlik):
    """Kok durum icin en iyi hamleyi ve arama sonucunu dondurur."""
    # Kaynak yoksa karar verilemez, bos sonuc dondur
    if len(durum.kalan_kaynaklar) == 0:
        return GameResult(None, 0, derinlik, 1)

    # Koku de saydigimiz icin sayac 1'den baslar
    minimax.ziyaret_sayisi = 1

    cocuklar = cocuklari_uret(durum)
    en_iyi_kaynak = None

    if durum.sira == "MAX":
        # Kok MAX ise en yuksek degeri veren hamleyi sec
        en_iyi_deger = float("-inf")
        for i in range(len(cocuklar)):
            deger = minimax.minimax(cocuklar[i], derinlik - 1)
            if deger > en_iyi_deger:
                en_iyi_deger = deger
                en_iyi_kaynak = durum.kalan_kaynaklar[i]
    else:
        # Kok MIN ise en dusuk degeri veren hamleyi sec
        en_iyi_deger = float("inf")
        for i in range(len(cocuklar)):
            deger = minimax.minimax(cocuklar[i], derinlik - 1)
            if deger < en_iyi_deger:
                en_iyi_deger = deger
                en_iyi_kaynak = durum.kalan_kaynaklar[i]

    return GameResult(en_iyi_kaynak, en_iyi_deger, derinlik, minimax.ziyaret_sayisi)
