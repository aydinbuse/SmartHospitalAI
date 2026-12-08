from smarthospital.adversarial.game.kaynak import Kaynak
from smarthospital.adversarial.game.durum import Durum
from smarthospital.adversarial.game.en_iyi_hamle import en_iyi_hamle_bul


def run_test():
    # MAX başlangıç testi için kaynakları oluştur
    yatak = Kaynak("Yoğun bakım yatağı", 5)
    ameliyathane = Kaynak("Ameliyathane", 8)
    ekip = Kaynak("Acil cerrahi ekibi", 3)

    baslangic = Durum([yatak, ameliyathane, ekip], "MAX", 0, 0)
    sonuc = en_iyi_hamle_bul(baslangic, 3)

    # MIN başlangıç testi için kaynakları oluştur
    k_min1 = Kaynak("Kaynak 1", 7)
    k_min2 = Kaynak("Kaynak 2", 2)
    baslangic_min = Durum([k_min1, k_min2], "MIN", 0, 0)
    sonuc_min = en_iyi_hamle_bul(baslangic_min, 2)

    # beklenen: MAX değer 6, düğüm 16 | MIN değer -5
    if (
        sonuc.fayda == 6
        and sonuc.ziyaret_sayisi == 16
        and sonuc_min.fayda == -5
    ):
        print("Test geçti")
    else:
        print("Test başarısız:", sonuc.fayda, sonuc.ziyaret_sayisi, sonuc_min.fayda)


if __name__ == "__main__":
    run_test()
