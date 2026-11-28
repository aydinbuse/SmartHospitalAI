"""
heuristics.py — Bilgili arama algoritmaları için sezgisel fonksiyonlar h(n)
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)

Not:
- Öklid (SLD - Straight Line Distance): Kabul edilebilir (admissible) sezgiseldir.
  İki nokta arasındaki en kısa kuş uçuşu mesafe olduğu için gerçek maliyeti asla aşmaz.
  A* algoritmasında varsayılan olarak bu kullanılır.
- Manhattan Mesafesi: Çapraz bağlantılarda gerçek maliyeti aşabildiği için
  deneysel karşılaştırma amacıyla desteklenir.
"""

from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Graph.hospital_graph import HastaneGraf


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