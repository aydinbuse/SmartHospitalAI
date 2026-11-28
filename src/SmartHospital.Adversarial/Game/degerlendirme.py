def degerlendir(durum):
    # MAX'in puanından MIN'in puanını çıkarıyoruz
    fark = durum.max_puan - durum.min_puan
    # pozitifse acil taraf önde, negatifse planlı taraf önde
    return fark
