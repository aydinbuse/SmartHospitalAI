
"""
node.py — Hastane düğüm modeli
"""

from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
import math


class NodeType(Enum):
    GIRIS = "Giriş / Resepsiyon"
    BEKLEME_SALONU = "Bekleme Salonu"
    ACIL_SERVIS = "Acil Servis"
    TANI_VE_TEDAVI = "Tanı ve Tedavi"
    GORUNTULEME = "Görüntüleme"
    DESTEK = "Destek Birimi"
    YATAK_BIRIMI = "Yatak Birimi"
    AMELIYAT = "Ameliyathane"
    YONETIM_HIZMET = "Yönetim / Hizmet"
    ULASIM_NOKTASI = "Ulaşım Noktası"


@dataclass(frozen=True)
class Node:
    """
    Hastane haritasındaki bir konumu temsil eder.
    frozen=True sayesinde nesne oluşturulduktan sonra alanları değiştirilemez.
    """

    id: str           # Düğümün benzersiz kimliği (ör: "acil")
    name: str         # Düğümün görünen adı
    floor: int        # Kat bilgisi: 0 = Zemin, 1 = Birinci kat
    x: float          # X koordinatı (metre)
    y: float          # Y koordinatı (metre)
    node_type: NodeType  # Düğümün türü

    def euclidean_distance_to(self, other: Node) -> float:
        """
        İki düğüm arasındaki Öklid mesafesini hesaplar.
        A* ve Greedy algoritmalarında sezgisel değer olarak kullanılır.
        Farklı katlardaki düğümler için 15 birim dikey mesafe eklenir.
        """
        d_floor = 15.0 if self.floor != other.floor else 0.0

        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            d_floor ** 2
        )

    def manhattan_distance_to(self, other: Node) -> float:
        """
        İki düğüm arasındaki Manhattan mesafesini hesaplar.
        Alternatif sezgisel yöntemleri karşılaştırmak için kullanılır.

        Not: Diyagonal bağlantılarda gerçek maliyeti aşabileceğinden
        A* algoritmasında kullanılması önerilmez.
        """
        d_floor = 15.0 if self.floor != other.floor else 0.0

        return (
            abs(self.x - other.x) +
            abs(self.y - other.y) +
            d_floor
        )

    def __str__(self) -> str:
        return f"[{self.id}] {self.name} (Kat {self.floor})"

    def __repr__(self) -> str:
        return f"Node(id='{self.id}', floor={self.floor}, x={self.x}, y={self.y})"
