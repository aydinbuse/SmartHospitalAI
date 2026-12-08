import time

from smarthospital.adversarial.game.kaynak import Kaynak
from smarthospital.adversarial.game.durum import Durum
from smarthospital.adversarial.game.en_iyi_hamle import en_iyi_hamle_bul
from smarthospital.adversarial.evaluation.alfa_beta import alpha_beta_en_iyi_hamle


def karsilastir(durum, derinlik):
    # 1. Standart Minimax (Rol 5) çalıştırılır ve işlem süresi milisaniye cinsinden ölçülür
    mm_baslangic = time.perf_counter()
    mm_sonuc = en_iyi_hamle_bul(durum, derinlik)
    mm_bitis = time.perf_counter()
    mm_sure_ms = round((mm_bitis - mm_baslangic) * 1000, 4)

    # 2. Alfa-Beta budama (Rol 6) aynı oyun ağacı üzerinde çalıştırılır
    ab_sonuc = alpha_beta_en_iyi_hamle(durum, derinlik)
    
# 3. Budama tasarrufu hesabı: Minimax'ın gezdiği düğümlerden Alfa-Beta'nın gezdiği düğümler çıkarılır
    budanan_dugum = mm_sonuc.ziyaret_sayisi - ab_sonuc.ziyaret_sayisi
    if mm_sonuc.ziyaret_sayisi > 0:
        tasarruf_yuzdesi = round((budanan_dugum / mm_sonuc.ziyaret_sayisi) * 100, 2)
    else:
        tasarruf_yuzdesi = 0.0

    sure_kazanci_ms = round(mm_sure_ms - ab_sonuc.sure_ms, 4)

    mm_hamle_adi = mm_sonuc.en_iyi_hamle.isim if mm_sonuc.en_iyi_hamle else "Yok"
    ab_hamle_adi = ab_sonuc.en_iyi_hamle.isim if ab_sonuc.en_iyi_hamle else "Yok"
    
# 4. Sonuç sözlüğü: "optimal_deger_esit_mi" alanı budamanın nihai oyun değerini bozmadığını doğrular
    return {
        "derinlik": derinlik,
        "kaynak_sayisi": len(durum.kalan_kaynaklar),
        "optimal_deger_esit_mi": mm_sonuc.fayda == ab_sonuc.fayda,
        "minimax": {
            "secilen_hamle": mm_hamle_adi,
            "fayda": mm_sonuc.fayda,
            "ziyaret_edilen_dugum": mm_sonuc.ziyaret_sayisi,
            "sure_ms": mm_sure_ms,
        },
        "alpha_beta": {
            "secilen_hamle": ab_hamle_adi,
            "fayda": ab_sonuc.fayda,
            "ziyaret_edilen_dugum": ab_sonuc.ziyaret_sayisi,
            "alfa_kesmesi": ab_sonuc.alfa_kesmesi,
            "beta_kesmesi": ab_sonuc.beta_kesmesi,
            "sure_ms": ab_sonuc.sure_ms,
        },
        "analiz": {
            "budanan_dugum_sayisi": budanan_dugum,
            "tasarruf_yuzdesi": tasarruf_yuzdesi,
            "sure_kazanci_ms": sure_kazanci_ms,
        },
    }

# Karşılaştırma metriklerini ve kesme sayaçlarını okunabilir özet halinde terminale yazdırır
def rapor_yazdir(sonuc):
    mm = sonuc["minimax"]
    ab = sonuc["alpha_beta"]
    analiz = sonuc["analiz"]

    print(f"--- Derinlik: {sonuc['derinlik']} | Kaynak Sayısı: {sonuc['kaynak_sayisi']} ---")
    print(f"Minimax    -> Hamle: {mm['secilen_hamle']} | Fayda: {mm['fayda']} | Düğüm: {mm['ziyaret_edilen_dugum']} | Süre: {mm['sure_ms']} ms")
    print(f"Alpha-Beta -> Hamle: {ab['secilen_hamle']} | Fayda: {ab['fayda']} | Düğüm: {ab['ziyaret_edilen_dugum']} | Süre: {ab['sure_ms']} ms")
    print(f"Budanan Düğüm: {analiz['budanan_dugum_sayisi']} | Arama Tasarrufu: %{analiz['tasarruf_yuzdesi']}")
    print(f"Alfa Kesmesi: {ab['alfa_kesmesi']} | Beta Kesmesi: {ab['beta_kesmesi']} | Sonuç Tutarlılığı: {sonuc['optimal_deger_esit_mi']}\n")


if __name__ == "__main__":
    # Rapordaki kıyaslama tablosunda kullanılan 5 kaynaklı standart hastane senaryosu
    kaynaklar = [
        Kaynak("Yoğun bakım yatağı", 9),
        Kaynak("Ameliyathane", 8),
        Kaynak("Acil cerrahi ekibi", 6),
        Kaynak("Ventilatör cihazı", 5),
        Kaynak("Kan ünitesi", 3),
    ]
    baslangic_durumu = Durum(kaynaklar, "MAX", 0, 0)
    
# Derinlik sınırı 3, 4 ve 5 için budama verimliliği değişimini test eder
    for d in [3, 4, 5]:
        analiz_sonucu = karsilastir(baslangic_durumu, d)
        rapor_yazdir(analiz_sonucu)
