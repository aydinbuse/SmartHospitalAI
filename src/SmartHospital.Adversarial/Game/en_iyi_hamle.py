import minimax
from hamleler import cocuklari_uret
from game_result import GameResult

def en_iyi_hamle_bul(durum, derinlik):
    # kökü de saydığımız için sayaç 1'den başlar
    minimax.ziyaret_sayisi = 1

    cocuklar = cocuklari_uret(durum)
    en_iyi_deger = -1000
    en_iyi_kaynak = None

    # cocuklar listesi kalan_kaynaklar ile aynı sırada
    for i in range(len(cocuklar)):
        deger = minimax.minimax(cocuklar[i], derinlik - 1)
        if deger > en_iyi_deger:
            en_iyi_deger = deger
            en_iyi_kaynak = durum.kalan_kaynaklar[i]

    return GameResult(en_iyi_kaynak, en_iyi_deger, derinlik, minimax.ziyaret_sayisi)
