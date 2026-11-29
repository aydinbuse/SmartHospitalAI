from degerlendirme import degerlendir

def minimax(durum, derinlik):
    # kaynak kalmadıysa veya derinlik bittiyse durumu değerlendir
    if len(durum.kalan_kaynaklar) == 0 or derinlik == 0:
        return degerlendir(durum)
