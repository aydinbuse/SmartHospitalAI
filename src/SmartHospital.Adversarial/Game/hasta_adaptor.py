from kaynak import Kaynak

def hastalardan_kaynak_uret(hasta_listesi):
    kaynaklar = []
    for hasta in hasta_listesi:
        # kaynağın adı: ihtiyaç duyulan kaynak + hasta numarası
        isim = hasta["required_resource"] + " - " + hasta["patient_id"]
        # kaynağın değeri: hastanın aciliyet puanı
        deger = hasta["urgency_score"]
        kaynaklar.append(Kaynak(isim, deger))
    return kaynaklar
