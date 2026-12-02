def degerlendir(durum):
    # 1. Temel puan farkı (Mevcut kazanım dengesi)
    mevcut_fark = durum.max_puan - durum.min_puan

    # Masada kaynak kalmadıysa oyun bitmiştir, kesin puan farkını döndür
    if len(durum.kalan_kaynaklar) == 0:
        return mevcut_fark

    # 2. Derinlik sınırına ulaşıldıysa kalan kaynakları analiz et
    kalan_degerler = [k.deger for k in durum.kalan_kaynaklar]
    en_yuksek_kaynak = max(kalan_degerler)
    kalan_ortalama = sum(kalan_degerler) / len(kalan_degerler)

    # 3. Sıra avantajı (Tempo): Hamle sırası kimdeyse masadaki en kritik kaynağı alma şansı ondadır
    sira_etkisi = (0.5 * en_yuksek_kaynak) + (0.25 * kalan_ortalama)

    if durum.sira == "MAX":
        tahmini_skor = mevcut_fark + sira_etkisi
    else:
        tahmini_skor = mevcut_fark - sira_etkisi

    return round(tahmini_skor, 2)
