def degerlendir(durum):
    # Temel puan farkı (Mevcut kazanım dengesi)
    mevcut_fark = durum.max_puan - durum.min_puan

    # Uç düğüm (yaprak) kontrolü: Masada kaynak kalmadıysa oyun bitmiştir, tahmine gerek kalmadan kesin fark döner
    if len(durum.kalan_kaynaklar) == 0:
        return mevcut_fark

    # Derinlik sınırına ulaşıldıysa masada kalan kaynakların potansiyel değerini analiz et
    kalan_degerler = [k.deger for k in durum.kalan_kaynaklar]
    en_yuksek_kaynak = max(kalan_degerler)
    kalan_ortalama = sum(kalan_degerler) / len(kalan_degerler)

    # Sıra avantajı (Tempo etkisi): Hamle sırası kimdeyse en kritik kaynağı (%50 ağırlık) alma önceliği ondadır;
    # kalan havuzun ortalaması (%25 ağırlık) ise sonraki turlardaki genel kaynak zenginliğini yansıtır
    sira_etkisi = (0.5 * en_yuksek_kaynak) + (0.25 * kalan_ortalama)

    # Sıra MAX oyuncusundaysa skoru yukarı, MIN oyuncusundaysa aşağı yönlü güncelle
    if durum.sira == "MAX":
        tahmini_skor = mevcut_fark + sira_etkisi
    else:
        tahmini_skor = mevcut_fark - sira_etkisi
        
# Ondalık hassasiyet farklarından kaynaklı tutarsızlıkları önlemek için 2 basamağa yuvarlanır
    return round(tahmini_skor, 2)
