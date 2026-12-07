from smarthospital.adversarial.game.durum import Durum


def cocuklari_uret(durum):
    cocuklar = []
    for kaynak in durum.kalan_kaynaklar:
        # seçilen kaynak hariç yeni liste yapıyoruz
        yeni_liste = []
        for k in durum.kalan_kaynaklar:
            if k != kaynak:
                yeni_liste.append(k)

        max_puan = durum.max_puan
        min_puan = durum.min_puan

        # sırası olan taraf kaynağın değerini alır, sonra sıra değişir
        if durum.sira == "MAX":
            max_puan = max_puan + kaynak.deger
            yeni_sira = "MIN"
        else:
            min_puan = min_puan + kaynak.deger
            yeni_sira = "MAX"

        yeni_durum = Durum(yeni_liste, yeni_sira, max_puan, min_puan)
        cocuklar.append(yeni_durum)
    return cocuklar
