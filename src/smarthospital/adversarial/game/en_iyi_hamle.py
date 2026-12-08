from smarthospital.adversarial.game import minimax
from smarthospital.adversarial.game.hamleler import cocuklari_uret
from smarthospital.adversarial.game.game_result import GameResult


def en_iyi_hamle_bul(durum, derinlik):
    # kaynak yoksa karar verilemez, boş sonuç döndür
    if len(durum.kalan_kaynaklar) == 0:
        return GameResult(None, 0, derinlik, 1)

    # kökü de saydığımız için sayaç 1'den başlar
    minimax.ziyaret_sayisi = 1

    if durum.sira == "MAX":
        en_iyi_deger = float("-inf")
    else:
        en_iyi_deger = float("inf")

    cocuklar = cocuklari_uret(durum)
    en_iyi_kaynak = None

    # cocuklar listesi kalan_kaynaklar ile aynı sırada
    for i in range(len(cocuklar)):
        deger = minimax.minimax(cocuklar[i], derinlik - 1)
        if (durum.sira == "MAX" and deger > en_iyi_deger) or (
            durum.sira == "MIN" and deger < en_iyi_deger
        ):
            en_iyi_deger = deger
            en_iyi_kaynak = durum.kalan_kaynaklar[i]

    return GameResult(en_iyi_kaynak, en_iyi_deger, derinlik, minimax.ziyaret_sayisi)
