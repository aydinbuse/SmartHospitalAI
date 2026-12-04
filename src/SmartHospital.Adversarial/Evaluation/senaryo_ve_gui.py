import os
import sys

evaluation_klasoru = os.path.dirname(os.path.abspath(__file__))
game_klasoru = os.path.abspath(os.path.join(evaluation_klasoru, "..", "Game"))

if evaluation_klasoru not in sys.path:
    sys.path.append(evaluation_klasoru)
if game_klasoru not in sys.path:
    sys.path.append(game_klasoru)

from kaynak import Kaynak
from durum import Durum
from budama_analiz import karsilastir


def hazir_senaryolar():
    # Canlı demo ve testler için 3 farklı hastane kriz senaryosu
    return {
        "coklu_travma": {
            "baslik": "Çoklu Travma ve Trafik Kazası Krizi",
            "aciklama": "Aynı anda gelen acil travma vakaları ile planlı ameliyatların kaynak çatışması",
            "kaynaklar": [
                Kaynak("Yoğun bakım yatağı", 10),
                Kaynak("Ameliyathane", 9),
                Kaynak("Acil cerrahi ekibi", 7),
                Kaynak("Kan ünitesi", 5),
                Kaynak("BT görüntüleme", 4),
            ],
        },
        "yogun_bakim_krizi": {
            "baslik": "Yoğun Bakım Doluluk ve Solunum Desteği Krizi",
            "aciklama": "Kritik solunum yetmezliği hastaları için sınırlı yatak ve cihaz paylaşımı",
            "kaynaklar": [
                Kaynak("Yoğun bakım yatağı", 9),
                Kaynak("Ventilatör cihazı", 8),
                Kaynak("Anestezi uzmanı", 6),
                Kaynak("İzolasyon odası", 4),
            ],
        },
        "gece_nobeti": {
            "baslik": "Gece Nöbeti Sınırlı Ekip Dağıtımı",
            "aciklama": "Gece vardiyasında dar kadro ve yüksek öncelikli acil müdahale rekabeti",
            "kaynaklar": [
                Kaynak("Ameliyathane", 8),
                Kaynak("Acil cerrahi ekibi", 7),
                Kaynak("Yoğun bakım yatağı", 6),
                Kaynak("Ambulanstan devir ekibi", 5),
                Kaynak("Triyaj gözlem yatağı", 3),
                Kaynak("Mobil röntgen", 2),
            ],
        },
    }


def gui_icin_karar_analizi(kaynak_sozlukleri, derinlik=4, baslangic_sirasi="MAX"):
    """
    Rol 10 (Arayüz / GUI) entegrasyon fonksiyonu.
    Girdi olarak [{'isim': 'Ameliyathane', 'deger': 8}, ...] formatında liste alır
    ve doğrudan arayüzde gösterilebilecek düz bir sözlük (dict) döndürür.
    """
    kaynak_nesneleri = [Kaynak(k["isim"], k["deger"]) for k in kaynak_sozlukleri]
    baslangic_durumu = Durum(kaynak_nesneleri, baslangic_sirasi, 0, 0)

    sonuc = karsilastir(baslangic_durumu, derinlik)
    mm = sonuc["minimax"]
    ab = sonuc["alpha_beta"]
    analiz = sonuc["analiz"]

    return {
        "modul": "Modul 3 - Rekabetci Kaynak Dagilimi",
        "derinlik": sonuc["derinlik"],
        "toplam_kaynak": sonuc["kaynak_sayisi"],
        "tutarli_mi": sonuc["optimal_deger_esit_mi"],
        "onerilen_kaynak": ab["secilen_hamle"],
        "optimal_fayda_puani": ab["fayda"],
        "minimax_dugum_sayisi": mm["ziyaret_edilen_dugum"],
        "alpha_beta_dugum_sayisi": ab["ziyaret_edilen_dugum"],
        "budanan_dugum_sayisi": analiz["budanan_dugum_sayisi"],
        "arama_tasarrufu_yuzde": analiz["tasarruf_yuzdesi"],
        "alfa_kesme_sayisi": ab["alfa_kesmesi"],
        "beta_kesme_sayisi": ab["beta_kesmesi"],
        "minimax_sure_ms": mm["sure_ms"],
        "alpha_beta_sure_ms": ab["sure_ms"],
        "sure_kazanci_ms": analiz["sure_kazanci_ms"],
    }


def tum_senaryolari_test_et():
    senaryolar = hazir_senaryolar()
    test_derinlikleri = [3, 4]

    for anahtar, veri in senaryolar.items():
        print(f"=== Senaryo: {veri['baslik']} ===")
        kaynak_dict_listesi = [
            {"isim": k.isim, "deger": k.deger} for k in veri["kaynaklar"]
        ]

        for d in test_derinlikleri:
            gui_cikti = gui_icin_karar_analizi(kaynak_dict_listesi, derinlik=d)
            assert gui_cikti["tutarli_mi"], f"Hata: {anahtar} senaryosunda Minimax ve Alpha-Beta farkli sonuc uretti!"

            print(
                f"Derinlik {d} | Önerilen: {gui_cikti['onerilen_kaynak']} "
                f"| Fayda: {gui_cikti['optimal_fayda_puani']} "
                f"| Minimax Düğüm: {gui_cikti['minimax_dugum_sayisi']} "
                f"| Alpha-Beta Düğüm: {gui_cikti['alpha_beta_dugum_sayisi']} "
                f"| Tasarruf: %{gui_cikti['arama_tasarrufu_yuzde']} "
                f"(Alfa: {gui_cikti['alfa_kesme_sayisi']}, Beta: {gui_cikti['beta_kesme_sayisi']})"
            )
        print()


if __name__ == "__main__":
    tum_senaryolari_test_et()
