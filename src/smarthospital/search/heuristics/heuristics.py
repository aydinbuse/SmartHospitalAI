"""
heuristics.py — Bilgili arama algoritmaları için sezgisel fonksiyonlar h(n)
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)

Not:
- Öklid (SLD - Straight Line Distance): Graf üzerindeki her kenar maliyeti
  iki uç arasındaki kuş uçuşu mesafeden küçük olmadığı (c(u,v) >= h_SLD(u,v))
  sürece kabul edilebilir (admissible) ve tutarlı (consistent) sezgiseldir.
  A* algoritmasında optimallik garantisi için varsayılan olarak kullanılır.
- Manhattan Mesafesi: Graf üzerinde çapraz kenarlar bulunduğu için bazı
  geçişlerde gerçek maliyeti aşabilir (overestimate). Teorik optimallik
  garantisi vermez; deneysel karşılaştırma amacıyla desteklenir.
"""

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from smarthospital.agent.graph.hospital_graph import HastaneGraf


def sezgisel_hesapla(
    graf: "HastaneGraf",
    mevcut_id: str,
    hedef_id: str,
    yontem: str = "sld"
) -> float:
    """
    Mevcut düğümden hedef düğüme tahmini mesafeyi h(n) hesaplar.

    Parametreler:
        graf      : HastaneGraf nesnesi
        mevcut_id : Bulunulan düğümün ID'si
        hedef_id  : Hedef düğümün ID'si
        yontem    : "sld" (Öklid / Kuş uçuşu) veya "manhattan"
    """
    if mevcut_id == hedef_id:
        return 0.0

    yontem = yontem.lower().strip()
    if yontem == "sld":
        return graf.sld(mevcut_id, hedef_id)
    elif yontem == "manhattan":
        return graf.manhattan(mevcut_id, hedef_id)
    else:
        raise ValueError(f"Geçersiz sezgisel yöntem: '{yontem}'. 'sld' veya 'manhattan' seçilmelidir.")