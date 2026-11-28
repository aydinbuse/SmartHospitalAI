"""
demo_informed_search.py — Bilgili Arama (Greedy & A*) Test ve Karşılaştırma Demosu
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)
"""

import os
import sys

MEVCUT_DIZIN = os.path.dirname(os.path.abspath(__file__))
SEARCH_DIZIN = os.path.abspath(os.path.join(MEVCUT_DIZIN, ".."))
AGENT_DIZIN = os.path.abspath(os.path.join(SEARCH_DIZIN, "..", "SmartHospital.Agent"))

sys.path.insert(0, SEARCH_DIZIN)
sys.path.insert(0, AGENT_DIZIN)

from Graph.hospital_graph import HastaneGraf
from Informed.greedy_best_first import greedy_best_first_search
from Informed.a_star import a_star_search


def main() -> None:
    graf = HastaneGraf()

    print("\n" + "═" * 65)
    print("  1. SENARYO: GREEDY vs A* VE ÖKLİD (SLD) vs MANHATTAN KIYASLAMASI")
    print("  Rota: Acil Servis ('acil') → Ameliyathane 1 ('ameliyat1')")
    print("═" * 65)

    senaryo1 = [
        greedy_best_first_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel="sld"),
        greedy_best_first_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel="manhattan"),
        a_star_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel="sld"),
        a_star_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel="manhattan"),
    ]
    for s in senaryo1:
        s.ozet_yazdir()

    print("\n" + "═" * 65)
    print("  2. SENARYO: KOORDİNATÖR vs ROBOT (GREEDY VE A* KIYASLAMASI)")
    print("  Rota: Acil Servis ('acil') → Yoğun Bakım Ünitesi ('ybu')")
    print("═" * 65)

    senaryo2 = [
        greedy_best_first_search(graf, "acil", "ybu", ajan_turu="koordinator", sezgisel="sld"),
        a_star_search(graf, "acil", "ybu", ajan_turu="koordinator", sezgisel="sld"),
        greedy_best_first_search(graf, "acil", "ybu", ajan_turu="robot", sezgisel="sld"),
        a_star_search(graf, "acil", "ybu", ajan_turu="robot", sezgisel="sld"),
    ]
    for s in senaryo2:
        s.ozet_yazdir()

    print("\n" + "═" * 65)
    print("  3. SENARYO: DİNAMİK ORTAM (KORİDOR KAPANMASI) — GREEDY vs A*")
    print("  Durum: 'merdiven0' ↔ 'merdiven1' kapatılıyor (Asansöre zorlama)")
    print("═" * 65)

    graf.baglantiyi_kapat("merdiven0", "merdiven1")
    dinamik_greedy = greedy_best_first_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel="sld")
    dinamik_astar = a_star_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel="sld")

    dinamik_greedy.ozet_yazdir()
    dinamik_astar.ozet_yazdir()

    print("\n  [A* Adım Adım OPEN / CLOSED İz Kaydı]")
    for adim in dinamik_astar.adim_izleri:
        print(
            f"  Adım {adim.adim_no:02d} | Seçilen: {adim.secilen_dugum:<10} "
            f"| g={adim.g_maliyeti:5.1f}, h={adim.h_maliyeti:5.1f}, f={adim.f_maliyeti:5.1f} "
            f"| OPEN={adim.open_listesi} | CLOSED={adim.closed_listesi}"
        )


if __name__ == "__main__":
    main()