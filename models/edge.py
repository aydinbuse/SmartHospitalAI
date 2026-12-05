"""

edge.py — Hastane kenar (bağlantı) modeli

"""

from __future__ import annotations
from dataclasses import dataclass
from .node import Node


# Asansör bekleme ve çağırma süresi için ek maliyet
ELEVATOR_PENALTY = 10.0


"""
Kat geçişlerinde kullanılan maliyetler:

- Merdiven: 15 birim (Öklid mesafesi)
  Yalnızca koordinatör ve personel kullanabilir.

- Asansör: 25 birim (15 + 10)
  Robotlar ve personel kullanabilir.
  Ek 10 birim, asansör bekleme ve çağırma maliyetini temsil eder.

Not: Bu değerler gerçek metre veya dakika değildir.
Robotların merdiven kullanmasını engellemek için
HastaneGraf.get_robot_komsulari() metodu kullanılmalıdır.
"""


@dataclass(frozen=True)
class Edge:
    """
    İki düğüm arasındaki bağlantıyı temsil eder.
    frozen=True sayesinde kenar oluşturulduktan sonra alanları değiştirilemez.

    cost: İki düğüm arasındaki geçiş maliyetidir.
    Fiziksel mesafe ve varsa ek gecikme maliyetinden oluşur.
    """

    from_node: Node
    to_node: Node
    cost: float
    is_elevator: bool = False

    @staticmethod
    def create(from_node: Node, to_node: Node, is_elevator: bool = False) -> "Edge":
        """
        Kenarı oluşturur ve geçiş maliyetini otomatik hesaplar.
        Asansör bağlantılarında ek ceza maliyeti uygulanır.
        """
        base_cost = from_node.euclidean_distance_to(to_node)
        cost = base_cost + ELEVATOR_PENALTY if is_elevator else base_cost

        return Edge(
            from_node=from_node,
            to_node=to_node,
            cost=cost,
            is_elevator=is_elevator
        )

    def __str__(self) -> str:
        etiket = " [ASANSÖR]" if self.is_elevator else ""
        return f"{self.from_node.id} → {self.to_node.id} | Maliyet: {self.cost:.1f}{etiket}"  