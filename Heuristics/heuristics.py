"""Bilgili arama algoritmaları için sezgisel fonksiyonlar h(n)."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Graph.hospital_graph import HastaneGraf


def sezgisel_hesapla(
    graf: "HastaneGraf",
    baslangic_id: str,
    hedef_id: str,
    yontem: str = "sld",
) -> float:
    """İki düğüm arasındaki seçilen sezgisel mesafeyi hesaplar."""
    baslangic = graf.get_node(baslangic_id)
    hedef = graf.get_node(hedef_id)

    temiz_yontem = yontem.lower().strip()
    if temiz_yontem == "sld":
        return baslangic.euclidean_distance_to(hedef)
    if temiz_yontem == "manhattan":
        return baslangic.manhattan_distance_to(hedef)

    raise ValueError(
        f"Geçersiz sezgisel yöntem: '{yontem}'. "
        "'sld' veya 'manhattan' seçilmelidir."
    )
