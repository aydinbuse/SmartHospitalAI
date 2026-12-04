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
from Heuristics.heuristics import sezgisel_hesapla
from Informed.greedy_best_first import greedy_best_first_search
from Informed.a_star import a_star_search


def test_ayni_dugum_baslangic_hedef() -> None:
    """Başlangıç ve hedef aynı düğüm olduğunda maliyetin 0.0 döndüğünü doğrular."""
    graf = HastaneGraf()
    for algo in (greedy_best_first_search, a_star_search):
        sonuc = algo(graf, "acil", "acil")
        assert sonuc.bulundu is True
        assert sonuc.rota == ["acil"]
        assert sonuc.toplam_maliyet == 0.0


def test_ajan_turu_dogrulama_ve_bosluk_temizligi() -> None:
    """
    1. Hatalı ajan_turu girildiğinde ValueError fırlatıldığını doğrular.
    2. '  robot ' gibi başı/sonu boşluklu girişlerin temizlenerek merdiven
       kullanmadığını (koordinatöre düşmediğini) doğrular.
    """
    graf = HastaneGraf()
    for algo in (greedy_best_first_search, a_star_search):
        try:
            algo(graf, "acil", "ybu", ajan_turu="hatali_ajan")
            raise AssertionError("Geçersiz ajan_turu için ValueError bekleniyordu.")
        except ValueError:
            pass

        sonuc = algo(graf, "acil", "ameliyat1", ajan_turu="  robot ")
        assert sonuc.bulundu is True
        assert sonuc.ajan_turu == "robot"
        assert "merdiven0" not in sonuc.rota
        assert "merdiven1" not in sonuc.rota


def test_astar_greedy_maliyet_karsilastirmasi() -> None:
    """Robot senaryosunda A*'ın Greedy'den daha düşük maliyetli yol bulduğunu doğrular."""
    graf = HastaneGraf()
    greedy = greedy_best_first_search(graf, "acil", "ybu", ajan_turu="robot")
    astar = a_star_search(graf, "acil", "ybu", ajan_turu="robot")

    assert greedy.bulundu and astar.bulundu
    assert astar.toplam_maliyet < greedy.toplam_maliyet


def test_robot_merdiven_kullanmaz() -> None:
    """Robot ajanının merdiven kenarlarını kullanmadan asansöre yöneldiğini doğrular."""
    graf = HastaneGraf()
    for algo in (greedy_best_first_search, a_star_search):
        sonuc = algo(graf, "acil", "ameliyat1", ajan_turu="robot")
        assert sonuc.bulundu is True
        assert "merdiven0" not in sonuc.rota
        assert "merdiven1" not in sonuc.rota
        assert "asansor0" in sonuc.rota


def test_ulasilamayan_hedef_durumu() -> None:
    """Tüm kat geçişleri kapatıldığında algoritmaların çökmeden bulundu=False döndürdüğünü doğrular."""
    graf = HastaneGraf()
    graf.baglantiyi_kapat("merdiven0", "merdiven1")
    graf.baglantiyi_kapat("asansor0", "asansor1")

    for algo in (greedy_best_first_search, a_star_search):
        sonuc = algo(graf, "acil", "ameliyat1")
        assert sonuc.bulundu is False
        assert sonuc.rota == []
        assert sonuc.toplam_maliyet == float("inf")


def test_open_closed_iz_kaydi_tutarliligi() -> None:
    """Her adımda OPEN ve CLOSED kümelerinin tekrarsız ve ayrık olduğunu doğrular."""
    graf = HastaneGraf()
    for algo in (greedy_best_first_search, a_star_search):
        sonuc = algo(graf, "acil", "ameliyat1")
        assert len(sonuc.adim_izleri) == sonuc.genisletilen_dugum_sayisi
        assert sonuc.adim_izleri[-1].secilen_dugum == "ameliyat1"

        for adim in sonuc.adim_izleri:
            assert len(adim.open_listesi) == len(set(adim.open_listesi))
            assert set(adim.open_listesi).isdisjoint(set(adim.closed_listesi))


def test_sezgisel_tutarlilik_ve_kabul_edilebilirlik() -> None:
    """
    Graftaki TÜM hedefler ve TÜM kenarlar (u -> v) için (kat farkı dahil):
      - h(hedef) == 0
      - Tutarlılık (Consistency): h_SLD(u) <= maliyet(u, v) + h_SLD(v)
    koşullarının sağlandığını doğrular.
    """
    graf = HastaneGraf()
    dugum_idleri = list(graf.nodes.keys())

    for hedef_id in dugum_idleri:
        assert sezgisel_hesapla(graf, hedef_id, hedef_id, "sld") == 0.0

        for u_id in dugum_idleri:
            h_u = sezgisel_hesapla(graf, u_id, hedef_id, "sld")
            for kenar in graf.get_komsular(u_id):
                v_id = kenar.to_node.id
                h_v = sezgisel_hesapla(graf, v_id, hedef_id, "sld")
                assert h_u <= kenar.cost + h_v + 1e-9, (
                    f"SLD tutarlılık ihlali: Hedef={hedef_id}, {u_id}->{v_id}: "
                    f"h(u)={h_u:.2f} > c={kenar.cost:.2f} + h(v)={h_v:.2f}"
                )


if __name__ == "__main__":
    testler = [
        test_ayni_dugum_baslangic_hedef,
        test_ajan_turu_dogrulama_ve_bosluk_temizligi,
        test_astar_greedy_maliyet_karsilastirmasi,
        test_robot_merdiven_kullanmaz,
        test_ulasilamayan_hedef_durumu,
        test_open_closed_iz_kaydi_tutarliligi,
        test_sezgisel_tutarlilik_ve_kabul_edilebilirlik,
    ]
    for t in testler:
        t()
        print(f"  [GEÇTİ] {t.__name__}")

    print(f"\nTüm Rol 4 birim testleri ({len(testler)}/{len(testler)}) başarıyla geçti!")