"""a_star.py — A* (A-Star) Bilgili Arama Algoritması
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)
Değerlendirme Fonksiyonu: f(n) = g(n) + h(n)
"""

from __future__ import annotations
import os
import sys
import time
from typing import TYPE_CHECKING

# Kök dizini path'e ekleyelim
MEVCUT_DIZIN = os.path.dirname(os.path.abspath(__file__))
KOK_DIZIN = os.path.abspath(os.path.join(MEVCUT_DIZIN, ".."))
if KOK_DIZIN not in sys.path:
    sys.path.insert(0, KOK_DIZIN)

from Heuristics.heuristics import sezgisel_hesapla
from Metrics.search_metrics import RouteResult, SearchStep

if TYPE_CHECKING:
    from Graph.hospital_graph import HastaneGraf


def a_star_search(
    graf: "HastaneGraf",
    baslangic_id: str,
    hedef_id: str,
    ajan_turu: str = "koordinator",
    sezgisel: str = "sld"
) -> RouteResult:
    """A* algoritması ile başlangıçtan hedefe en düşük maliyetli (optimal) rotayı bulur."""
    graf.get_node(baslangic_id)
    graf.get_node(hedef_id)
    baslangic_zamani = time.perf_counter()

    ilk_h = sezgisel_hesapla(graf, baslangic_id, hedef_id, yontem=sezgisel)
    open_list: list[tuple[float, float, float, str, list[str]]] = [
        (ilk_h, 0.0, ilk_h, baslangic_id, [baslangic_id])
    ]

    en_iyi_g: dict[str, float] = {baslangic_id: 0.0}
    closed_set: set[str] = set()
    closed_sirali: list[str] = []
    adim_izleri: list[SearchStep] = []
    adim_sayaci = 0

    while open_list:
        en_iyi_indeks = 0
        for i in range(1, len(open_list)):
            if open_list[i][0] < open_list[en_iyi_indeks][0]:
                en_iyi_indeks = i
        mevcut_f, mevcut_g, mevcut_h, mevcut_id, mevcut_yol = open_list.pop(en_iyi_indeks)

        if mevcut_id in closed_set:
            continue

        closed_set.add(mevcut_id)
        closed_sirali.append(mevcut_id)
        adim_sayaci += 1

        adim_izleri.append(
            SearchStep(
                adim_no=adim_sayaci,
                secilen_dugum=mevcut_id,
                g_maliyeti=mevcut_g,
                h_maliyeti=mevcut_h,
                f_maliyeti=mevcut_f,
                open_listesi=[eleman[3] for eleman in open_list],
                closed_listesi=list(closed_sirali)
            )
        )

        if mevcut_id == hedef_id:
            gecen_sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
            return RouteResult(
                algoritma_adi=f"A* ({sezgisel.upper()})",
                baslangic_id=baslangic_id,
                hedef_id=hedef_id,
                ajan_turu=ajan_turu,
                bulundu=True,
                rota=mevcut_yol,
                toplam_maliyet=mevcut_g,
                islem_suresi_ms=gecen_sure_ms,
                genisletilen_dugum_sayisi=len(closed_sirali),
                adim_izleri=adim_izleri
            )

        komsular = (
            graf.get_robot_komsulari(mevcut_id)
            if ajan_turu.lower() == "robot"
            else graf.get_komsular(mevcut_id)
        )
        for kenar in komsular:
            komsu_id = kenar.to_node.id
            if komsu_id in closed_set:
                continue
            yeni_g = mevcut_g + kenar.cost
            if komsu_id not in en_iyi_g or yeni_g < en_iyi_g[komsu_id]:
                en_iyi_g[komsu_id] = yeni_g
                yeni_h = sezgisel_hesapla(graf, komsu_id, hedef_id, yontem=sezgisel)
                yeni_f = yeni_g + yeni_h
                open_list.append((yeni_f, yeni_g, yeni_h, komsu_id, mevcut_yol + [komsu_id]))

    gecen_sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return RouteResult(
        algoritma_adi=f"A* ({sezgisel.upper()})",
        baslangic_id=baslangic_id,
        hedef_id=hedef_id,
        ajan_turu=ajan_turu,
        bulundu=False,
        rota=[],
        toplam_maliyet=float("inf"),
        islem_suresi_ms=gecen_sure_ms,
        genisletilen_dugum_sayisi=len(closed_sirali),
        adim_izleri=adim_izleri
    )  