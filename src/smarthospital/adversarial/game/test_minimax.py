from smarthospital.adversarial.game.kaynak import Kaynak
from smarthospital.adversarial.game.durum import Durum
from smarthospital.adversarial.game.en_iyi_hamle import en_iyi_hamle_bul


def run_test():
    yatak = Kaynak("Yoğun bakım yatağı", 5)
    ameliyathane = Kaynak("Ameliyathane", 8)
    ekip = Kaynak("Acil cerrahi ekibi", 3)

    baslangic = Durum([yatak, ameliyathane, ekip], "MAX", 0, 0)
    sonuc = en_iyi_hamle_bul(baslangic, 3)

    # beklenen: değer 6, gezilen düğüm 16
    if sonuc.fayda == 6 and sonuc.ziyaret_sayisi == 16:
        print("Test geçti")
    else:
        print("Test başarısız:", sonuc.fayda, sonuc.ziyaret_sayisi)


if __name__ == "__main__":
    run_test()
