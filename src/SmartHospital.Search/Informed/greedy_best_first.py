"""
greedy_best_first.py — Açgözlü En İyi Öncelikli Arama (Greedy Best-First Search)
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)

Değerlendirme Fonksiyonu: f(n) = h(n)
Yalnızca hedefe kalan tahmini sezgisel mesafeye bakarak genişletme yapar.
"""

from __future__ import annotations
import os
import sys
import time
from typing import TYPE_CHECKING

MEVCUT_DIZIN = os.path.dirname(os.path.abspath(__file__))
SEARCH_DIZIN = os.path.abspath(os.path.join(MEVCUT_DIZIN, ".."))
AGENT_DIZIN = os.path.abspath(os.path.join(SEARCH_DIZIN, "..", "SmartHospital.Agent"))

if SEARCH_DIZIN not in sys.path:
    sys.path.insert(0, SEARCH_DIZIN)
if AGENT_DIZIN not in sys.path:
    sys.path.insert(0, AGENT_DIZIN)

from Heuristics.heuristics import sezgisel_hesapla
from Metrics.search_metrics import RouteResult, SearchStep

if TYPE_CHECKING:
    from Graph.hospital_graph import HastaneGraf


def greedy_best_first_search(
    graf: "HastaneGraf",
    baslangic_id: str,
    hedef_id: str,
    ajan_turu: str = "koordinator",
    sezgisel: str = "sld"
) -> RouteResult:
    """
    Greedy Best-First Search algoritması ile başlangıçtan hedefe rota arar.
    """
    graf.get_node(baslangic_id)
    graf.get_node(hedef_id)

    ajan = ajan_turu.lower().strip()
    if ajan not in ("koordinator", "robot"):
        raise ValueError(f"Geçersiz ajan türü: '{ajan_turu}'. 'koordinator' veya 'robot' olmalıdır.")

    baslangic_zamani = time.perf_counter()

    # OPEN listesi eleman yapısı: (h_degeri, dugum_id, yol_listesi, gercek_g_maliyeti)
    ilk_h = sezgisel_hesapla(graf, baslangic_id, hedef_id, yontem=sezgisel)
    open_list: list[tuple[float, str, list[str], float]] = [
        (ilk_h, baslangic_id, [baslangic_id], 0.0)
    ]

    closed_set: set[str] = set()
    closed_sirali: list[str] = []
    adim_izleri: list[SearchStep] = []
    adim_sayaci = 0

    while open_list:
        # 1. OPEN listesinden h(n) değeri en küçük olan düğümü bul ve çıkar
        en_iyi_indeks = 0
        for i in range(1, len(open_list)):
            if open_list[i][0] < open_list[en_iyi_indeks][0]:
                en_iyi_indeks = i

        mevcut_h, mevcut_id, mevcut_yol, mevcut_g = open_list.pop(en_iyi_indeks)

        # 2. Düğümü CLOSED listesine ekle
        closed_set.add(mevcut_id)
        closed_sirali.append(mevcut_id)
        adim_sayaci += 1

        # 3. Hedefe ulaşıldı mı?
        if mevcut_id == hedef_id:
            adim_izleri.append(
                SearchStep(
                    adim_no=adim_sayaci,
                    secilen_dugum=mevcut_id,
                    g_maliyeti=mevcut_g,
                    h_maliyeti=mevcut_h,
                    f_maliyeti=mevcut_h,
                    open_listesi=[eleman[1] for eleman in open_list],
                    closed_listesi=list(closed_sirali),
                )
            )
            gecen_sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
            return RouteResult(
                algoritma_adi=f"Greedy Best-First ({sezgisel.upper()})",
                baslangic_id=baslangic_id,
                hedef_id=hedef_id,
                ajan_turu=ajan,
                bulundu=True,
                rota=mevcut_yol,
                toplam_maliyet=mevcut_g,
                islem_suresi_ms=gecen_sure_ms,
                genisletilen_dugum_sayisi=len(closed_sirali),
                adim_izleri=adim_izleri,
            )

        # 4. Ajan türüne göre komşuları al (doğrulanmış 'ajan' değişkeni kullanılır)
        komsular = (
            graf.get_robot_komsulari(mevcut_id)
            if ajan == "robot"
            else graf.get_komsular(mevcut_id)
        )

        acik_dugumler = {eleman[1] for eleman in open_list}
        for kenar in komsular:
            komsu_id = kenar.to_node.id
            if komsu_id not in closed_set and komsu_id not in acik_dugumler:
                yeni_g = mevcut_g + kenar.cost
                yeni_h = sezgisel_hesapla(graf, komsu_id, hedef_id, yontem=sezgisel)
                open_list.append((yeni_h, komsu_id, mevcut_yol + [komsu_id], yeni_g))
                acik_dugumler.add(komsu_id)

        # 5. Komşular eklendikten sonra adım izini kaydet
        adim_izleri.append(
            SearchStep(
                adim_no=adim_sayaci,
                secilen_dugum=mevcut_id,
                g_maliyeti=mevcut_g,
                h_maliyeti=mevcut_h,
                f_maliyeti=mevcut_h,
                open_listesi=[eleman[1] for eleman in open_list],
                closed_listesi=list(closed_sirali),
            )
        )

    gecen_sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return RouteResult(
        algoritma_adi=f"Greedy Best-First ({sezgisel.upper()})",
        baslangic_id=baslangic_id,
        hedef_id=hedef_id,
        ajan_turu=ajan,
        bulundu=False,
        rota=[],
        toplam_maliyet=float("inf"),
        islem_suresi_ms=gecen_sure_ms,
        genisletilen_dugum_sayisi=len(closed_sirali),
        adim_izleri=adim_izleri,
    )


if __name__ == "__main__":
    from Graph.hospital_graph import HastaneGraf

    graf = HastaneGraf()
    for sezgisel in ("sld", "manhattan"):
        sonuc = greedy_best_first_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel=sezgisel)
        print(f"algorithm: {sonuc.algoritma_adi}")
        print(f"found: {sonuc.bulundu}")
        print(f"path: {sonuc.rota}")
        print(f"total_cost: {sonuc.toplam_maliyet}")
        print(f"expanded_nodes: {sonuc.genisletilen_dugum_sayisi}")
        print(f"elapsed_ms: {sonuc.islem_suresi_ms:.4f}")
        print("-" * 40)