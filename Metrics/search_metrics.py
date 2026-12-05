"""
search_metrics.py — Arama algoritmaları ortak çıktı ve izleme modelleri
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)
"""

from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class SearchStep:
    """
    Algoritmanın her bir adımındaki OPEN ve CLOSED listelerinin anlık görüntüsü.
    Sözlü savunmada ve raporda algoritmanın nasıl karar verdiğini göstermek için tutulur.
    """
    adim_no: int
    secilen_dugum: str
    g_maliyeti: float
    h_maliyeti: float
    f_maliyeti: float
    open_listesi: list[str]
    closed_listesi: list[str]


@dataclass
class RouteResult:
    """
    Tüm arama algoritmalarının (BFS, DFS, UCS, Greedy, A*) döndüreceği standart sonuç nesnesi.
    """
    algoritma_adi: str
    baslangic_id: str
    hedef_id: str
    ajan_turu: str                  # "koordinator" veya "robot"
    bulundu: bool
    rota: list[str]                 # Örn: ['acil', 'triyaj', 'mudahale1']
    toplam_maliyet: float           # Bulunamadıysa float('inf')
    islem_suresi_ms: float          # Milisaniye cinsinden çalışma süresi
    genisletilen_dugum_sayisi: int  # CLOSED listesine alınan toplam düğüm sayısı
    adim_izleri: list[SearchStep] = field(default_factory=list)

    def ozet_yazdir(self) -> None:
        print("─" * 55)
        print(f"Algoritma          : {self.algoritma_adi} ({self.ajan_turu.upper()})")
        print(f"Rota               : {self.baslangic_id} → {self.hedef_id}")
        if self.bulundu:
            print(f"Bulunan Yol        : {' → '.join(self.rota)}")
            print(f"Toplam Maliyet     : {self.toplam_maliyet:.2f} birim")
        else:
            print("Bulunan Yol        : HEDEF ULAŞILAMAZ (Rota bulunamadı)")
            print("Toplam Maliyet     : ∞")
        print(f"Genişletilen Düğüm : {self.genisletilen_dugum_sayisi} düğüm")
        print(f"İşlem Süresi       : {self.islem_suresi_ms:.4f} ms")
        print("─" * 55)  