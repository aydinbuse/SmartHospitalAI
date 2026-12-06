from smarthospital.adversarial.game.kaynak import Kaynak


def hastalardan_kaynak_uret(hasta_listesi):
    kaynaklar = []
    for hasta in hasta_listesi:
        # kaynağın adı: ihtiyaç duyulan kaynak + hasta numarası (str ile metne çeviriyoruz)
        isim = str(hasta["required_resource"]) + " - " + str(hasta["patient_id"])
        # kaynağın değeri: hastanın aciliyet puanı
        deger = hasta["urgency_score"]
        kaynaklar.append(Kaynak(isim, deger))
    return kaynaklar
