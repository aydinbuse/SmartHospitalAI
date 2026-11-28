"""
test_informed_search.py — Bilgili Arama (Greedy & A*) Birim Testleri
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)
"""

import os
import sys

MEVCUT_DIZIN = os.path.dirname(os.path.abspath(__file__))
KOK_DIZIN = os.path.abspath(os.path.join(MEVCUT_DIZIN, "..", ".."))
SEARCH_DIZIN = os.path.join(KOK_DIZIN, "src", "SmartHospital.Search")
AGENT_DIZIN = os.path.join(KOK_DIZIN, "src", "SmartHospital.Agent")

sys.path.insert(0, SEARCH_DIZIN)
sys.path.insert(0, AGENT_DIZIN)

from Graph.hospital_graph import HastaneGraf
from Informed.greedy_best_first import greedy_best_first_search
from Informed.a_star import a_star_search


def test_ayni_dugum_baslangic_hedef():
    graf = HastaneGraf()
    sonuc = a_star_search(graf, "acil", "acil")
    assert sonuc.bulundu is True
    assert sonuc.rota == ["acil"]
    assert sonuc.toplam_maliyet == 0.0


def test_astar_optimal_maliyet_garantisi():
    """Robot senaryosunda A*'ın Greedy'den daha düşük veya eşit maliyetli yol bulduğunu doğrular."""
    graf = HastaneGraf()
    greedy = greedy_best_first_search(graf, "acil", "ybu", ajan_turu="robot")
    astar = a_star_search(graf, "acil", "ybu", ajan_turu="robot")

    assert greedy.bulundu and astar.bulundu
    assert astar.toplam_maliyet <= greedy.toplam_maliyet


def test_robot_merdiven_kullanmaz():
    graf = HastaneGraf()
    for algo in (greedy_best_first_search, a_star_search):
        sonuc = algo(graf, "acil", "ameliyat1", ajan_turu="robot")
        assert sonuc.bulundu is True
        assert "merdiven0" not in sonuc.rota
        assert "merdiven1" not in sonuc.rota
        assert "asansor0" in sonuc.rota


def test_ulasilamayan_hedef_durumu():
    """Tüm kat geçişleri kapatıldığında algoritmaların çökmeden bulundu=False döndürdüğünü doğrular."""
    graf = HastaneGraf()
    graf.baglantiyi_kapat("merdiven0", "merdiven1")
    graf.baglantiyi_kapat("asansor0", "asansor1")

    for algo in (greedy_best_first_search, a_star_search):
        sonuc = algo(graf, "acil", "ameliyat1")
        assert sonuc.bulundu is False
        assert sonuc.rota == []
        assert sonuc.toplam_maliyet == float("inf")


def test_open_closed_iz_kaydi_tutarliligi():
    graf = HastaneGraf()
    sonuc = a_star_search(graf, "acil", "triyaj")
    assert len(sonuc.adim_izleri) == sonuc.genisletilen_dugum_sayisi
    assert sonuc.adim_izleri[-1].secilen_dugum == "triyaj"


if __name__ == "__main__":
    testler = [
        test_ayni_dugum_baslangic_hedef,
        test_astar_optimal_maliyet_garantisi,
        test_robot_merdiven_kullanmaz,
        test_ulasilamayan_hedef_durumu,
        test_open_closed_iz_kaydi_tutarliligi,
    ]
    for t in testler:
        t()
        print(f"  [GEÇTİ] {t.__name__}")
    print("\nTüm Rol 4 birim testleri başarıyla geçti!")