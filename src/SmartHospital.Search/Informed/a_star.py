"""
a_star.py — A* Arama Algoritması
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)

Değerlendirme Fonksiyonu: f(n) = g(n) + h(n)
  g(n) : Başlangıçtan n düğümüne kadar olan gerçek yol maliyeti
  h(n) : n düğümünden hedefe kalan tahmini sezgisel maliyet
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


def a_star_search(
    graf: "HastaneGraf",
    baslangic_id: str,
    hedef_id: str,
    ajan_turu: str = "koordinator",
    sezgisel: str = "sld"
) -> RouteResult:
    """
    A* algoritması ile başlangıçtan hedefe en düşük maliyetli (optimal) rotayı arar.

    Not (Sayım Kuralı):
        genisletilen_dugum_sayisi, kuyruktan çekilip hedef testi uygulanan
        (hedef düğüm dahil) benzersiz düğüm sayısını verir. BFS/DFS/UCS
        modülleriyle aynı kural kullanılmalıdır.
    """
    graf.get_node(baslangic_id)
    graf.get_node(hedef_id)

    ajan = ajan_turu.lower().strip()
    if ajan not in ("koordinator", "robot"):
        raise ValueError(f"Geçersiz ajan türü: '{ajan_turu}'. 'koordinator' veya 'robot' olmalıdır.")

    baslangic_zamani = time.perf_counter()

    # OPEN listesi eleman yapısı: (f_degeri, g_degeri, h_degeri, dugum_id, yol_listesi)
    ilk_h = sezgisel_hesapla(graf, baslangic_id, hedef_id, yontem=sezgisel)
    open_list: list[tuple[float, float, float, str, list[str]]] = [
        (ilk_h, 0.0, ilk_h, baslangic_id, [baslangic_id])
    ]

    # Her düğüm için şu ana kadar bilinen en düşük g(n) maliyeti
    en_iyi_g: dict[str, float] = {baslangic_id: 0.0}

    closed_set: set[str] = set()
    closed_sirali: list[str] = []
    adim_izleri: list[SearchStep] = []
    adim_sayaci = 0

    while open_list:
        # 1. OPEN listesinden f(n) en küçük olan düğümü seç (eşitlikte h(n) küçük olanı)
        en_iyi_indeks = 0
        for i in range(1, len(open_list)):
            if (open_list[i][0], open_list[i][2]) < (
                open_list[en_iyi_indeks][0],
                open_list[en_iyi_indeks][2],
            ):
                en_iyi_indeks = i

        mevcut_f, mevcut_g, mevcut_h, mevcut_id, mevcut_yol = open_list.pop(en_iyi_indeks)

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
                    f_maliyeti=mevcut_f,
                    open_listesi=[eleman[3] for eleman in open_list],
                    closed_listesi=list(closed_sirali),
                )
            )
            gecen_sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
            return RouteResult(
                algoritma_adi=f"A* ({sezgisel.upper()})",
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

        for kenar in komsular:
            komsu_id = kenar.to_node.id
            if komsu_id in closed_set:
                continue

            yeni_g = mevcut_g + kenar.cost
            if yeni_g < en_iyi_g.get(komsu_id, float("inf")):
                en_iyi_g[komsu_id] = yeni_g
                yeni_h = sezgisel_hesapla(graf, komsu_id, hedef_id, yontem=sezgisel)
                yeni_f = yeni_g + yeni_h
                # Daha pahalı eski kayıt varsa OPEN listesinden temizle (yol silme)
                open_list = [eleman for eleman in open_list if eleman[3] != komsu_id]
                open_list.append((yeni_f, yeni_g, yeni_h, komsu_id, mevcut_yol + [komsu_id]))

        # 5. Komşular eklendikten sonra adım izini kaydet
        adim_izleri.append(
            SearchStep(
                adim_no=adim_sayaci,
                secilen_dugum=mevcut_id,
                g_maliyeti=mevcut_g,
                h_maliyeti=mevcut_h,
                f_maliyeti=mevcut_f,
                open_listesi=[eleman[3] for eleman in open_list],
                closed_listesi=list(closed_sirali),
            )
        )

    gecen_sure_ms = (time.perf_counter() - baslangic_zamani) * 1000
    return RouteResult(
        algoritma_adi=f"A* ({sezgisel.upper()})",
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
        sonuc = a_star_search(graf, "acil", "ameliyat1", ajan_turu="koordinator", sezgisel=sezgisel)
        print(f"algorithm: {sonuc.algoritma_adi}")
        print(f"found: {sonuc.bulundu}")
        print(f"path: {sonuc.rota}")
        print(f"total_cost: {sonuc.toplam_maliyet}")
        print(f"expanded_nodes: {sonuc.genisletilen_dugum_sayisi}")
        print(f"elapsed_ms: {sonuc.islem_suresi_ms:.4f}")
        print("-" * 40)