class GameResult:
    def __init__(self, en_iyi_hamle, fayda, derinlik, ziyaret_sayisi):
        self.en_iyi_hamle = en_iyi_hamle # en iyi hamle
        self.fayda = fayda # hamlenin değeri
        self.derinlik = derinlik # arama derinliği
        self.ziyaret_sayisi = ziyaret_sayisi # gezilen düğüm sayısı
