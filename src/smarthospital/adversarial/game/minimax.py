from smarthospital.adversarial.evaluation.degerlendirme import degerlendir
from smarthospital.adversarial.game.hamleler import cocuklari_uret

# Gezilen toplam dugum sayisini tutan sayac
ziyaret_sayisi = 0


def reset_ziyaret_sayisi(deger=0):
    # Ziyaret sayacini baslangic degerine dondur
    global ziyaret_sayisi
    ziyaret_sayisi = deger


def minimax(durum, derinlik):
    # Her cagrida gezilen dugum sayisini bir artir
    global ziyaret_sayisi
    ziyaret_sayisi = ziyaret_sayisi + 1

    # Kaynak kalmadiysa veya derinlik sifira ya da altina indiyse degerlendir
    if len(durum.kalan_kaynaklar) == 0 or derinlik <= 0:
        return degerlendir(durum)

    # Mevcut durumdan ulasilabilecek sonraki durumlari olustur
    cocuklar = cocuklari_uret(durum)

    if durum.sira == "MAX":
        # MAX oyuncu en yuksek skoru hedefler
        en_iyi = float("-inf")
        for cocuk in cocuklar:
            deger = minimax(cocuk, derinlik - 1)
            if deger > en_iyi:
                en_iyi = deger
        return en_iyi
    else:
        # MIN oyuncu en dusuk skoru hedefler
        en_iyi = float("inf")
        for cocuk in cocuklar:
            deger = minimax(cocuk, derinlik - 1)
            if deger < en_iyi:
                en_iyi = deger
        return en_iyi
