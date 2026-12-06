from smarthospital.adversarial.game.durum import Durum
from smarthospital.adversarial.game.en_iyi_hamle import en_iyi_hamle_bul
from smarthospital.adversarial.game.hasta_adaptor import hastalardan_kaynak_uret

# Ornek hasta verileri (Rol 9'un to_game_dict ciktisi ile ayni formatta)
hastalar = [
    {
        "patient_id": "P1",
        "urgency_score": 92.5,
        "case_type": "acil",
        "required_resource": "Ameliyathane",
    },
    {
        "patient_id": "P2",
        "urgency_score": 40.0,
        "case_type": "planlı",
        "required_resource": "Yoğun bakım yatağı",
    },
    {
        "patient_id": "P3",
        "urgency_score": 65.3,
        "case_type": "acil",
        "required_resource": "Acil cerrahi ekibi",
    },
]


def main():
    # Hasta kayitlarini kaynak nesnelerine donusturup ilk durumu kur
    kaynaklar = hastalardan_kaynak_uret(hastalar)
    baslangic = Durum(kaynaklar, "MAX", 0, 0)

    # Arama derinligini belirleyip en uygun hamleyi bul
    derinlik = 3
    sonuc = en_iyi_hamle_bul(baslangic, derinlik)

    # Hesaplanan sonuclari ekrana yazdir
    if sonuc.en_iyi_hamle is None:
        print("En iyi hamle: Yok")
    else:
        print("En iyi hamle:", sonuc.en_iyi_hamle.isim)
    print("Değer:", sonuc.fayda)
    print("Derinlik:", sonuc.derinlik)
    print("Gezilen düğüm sayısı:", sonuc.ziyaret_sayisi)


# Dogrudan calistirildiginda akisi baslat, import edildiginde calistirma
if __name__ == "__main__":
    main()
