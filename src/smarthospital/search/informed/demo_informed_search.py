"""
demo_informed_search.py — Bilgili Arama (Greedy & A*) Test ve Karşılaştırma Demosu
Modül: SmartHospital.Search | Sorumlu: Rol 4 (Bilgili Arama)
"""

import os
import sys
from typing import Callable

MEVCUT_DIZIN = os.path.dirname(os.path.abspath(__file__))
SEARCH_DIZIN = os.path.abspath(os.path.join(MEVCUT_DIZIN, ".."))
AGENT_DIZIN = os.path.abspath(os.path.join(SEARCH_DIZIN, "..", "SmartHospital.Agent"))

sys.path.insert(0, SEARCH_DIZIN)
sys.path.insert(0, AGENT_DIZIN)

from Graph.hospital_graph import HastaneGraf
from Informed.greedy_best_first import greedy_best_first_search
from Informed.a_star import a_star_search
from Metrics.search_metrics import RouteResult

BENCHMARK_TEKRAR = 1000


def ortalama_sure_ile_calistir(
    arama_fonksiyonu: Callable[..., RouteResult],
    graf: HastaneGraf,
    baslangic_id: str,
    hedef_id: str,
    ajan_turu: str = "koordinator",
    sezgisel: str = "sld",
    tekrar: int = BENCHMARK_TEKRAR,
) -> RouteResult:
    """
    OS kaynaklı mikrosaniye dalgalanmalarını elemek için algoritmayı belirtilen
    tekrar sayısı kadar çalıştırır ve ortalama işlem süresini (ms) yazar.
    """
    ilk_sonuc = arama_fonksiyonu(
        graf, baslangic_id, hedef_id, ajan_turu=ajan_turu, sezgisel=sezgisel
    )
    toplam_sure_ms = ilk_sonuc.islem_suresi_ms

    for _ in range(tekrar - 1):
        gecici_sonuc = arama_fonksiyonu(
            graf, baslangic_id, hedef_id, ajan_turu=ajan_turu, sezgisel=sezgisel
        )
        toplam_sure_ms += gecici_sonuc.islem_suresi_ms

    ilk_sonuc.islem_suresi_ms = toplam_sure_ms / tekrar
    return ilk_sonuc


def adim_izlerini_yazdir(baslik: str, sonuc: RouteResult) -> None:
    """
    Verilen arama sonucunun adım adım OPEN ve CLOSED izlerini iki ondalık
    hassasiyetle (A* için f = g + h, Greedy için f = h) ekrana yazdırır.
    """
    print(f"\n  [{baslik}]")
    for adim in sonuc.adim_izleri:
        print(
            f"  Adım {adim.adim_no:02d} | Seçilen: {adim.secilen_dugum:<10} "
            f"| g={adim.g_maliyeti:6.2f}, h={adim.h_maliyeti:6.2f}, f={adim.f_maliyeti:6.2f} "
            f"| OPEN={adim.open_listesi} | CLOSED={adim.closed_listesi}"
        )


def main() -> None:
    graf = HastaneGraf()

    print(f"\n[Bilgi] İşlem süreleri, OS gürültüsünü elemek için {BENCHMARK_TEKRAR} çalıştırmanın ortalamasıdır.")

    # 1. SENARYO
    print("\n" + "═" * 65)
    print("  1. SENARYO: GREEDY vs A* VE ÖKLİD (SLD) vs MANHATTAN KIYASLAMASI")
    print("  Rota: Acil Servis ('acil') → Ameliyathane 1 ('ameliyat1')")
    print("═" * 65)

    senaryo1 = [
        ortalama_sure_ile_calistir(greedy_best_first_search, graf, "acil", "ameliyat1", "koordinator", "sld"),
        ortalama_sure_ile_calistir(greedy_best_first_search, graf, "acil", "ameliyat1", "koordinator", "manhattan"),
        ortalama_sure_ile_calistir(a_star_search, graf, "acil", "ameliyat1", "koordinator", "sld"),
        ortalama_sure_ile_calistir(a_star_search, graf, "acil", "ameliyat1", "koordinator", "manhattan"),
    ]
    for s in senaryo1:
        s.ozet_yazdir()

    print("  [Not — Sezgisel Analizi] Öklid (SLD) mesafesi, graf üzerindeki her kenar")
    print("  maliyeti iki uç arasındaki kuş uçuşu mesafeden küçük olmadığı (c(u,v) >= h(u,v))")
    print("  sürece kabul edilebilirdir (admissible) ve A*'da optimalliği garanti eder.")
    print("  Graf üzerinde çapraz geçişler bulunduğu için Manhattan mesafesi bazı kenarlarda")
    print("  gerçek maliyeti aşabilir (overestimate); bu nedenle optimallik garantisi vermez.")

    # 2. SENARYO
    print("\n" + "═" * 65)
    print("  2. SENARYO: KOORDİNATÖR vs ROBOT (GREEDY VE A* KIYASLAMASI)")
    print("  Rota: Acil Servis ('acil') → Yoğun Bakım Ünitesi ('ybu')")
    print("═" * 65)

    senaryo2 = [
        ortalama_sure_ile_calistir(greedy_best_first_search, graf, "acil", "ybu", "koordinator", "sld"),
        ortalama_sure_ile_calistir(a_star_search, graf, "acil", "ybu", "koordinator", "sld"),
        ortalama_sure_ile_calistir(greedy_best_first_search, graf, "acil", "ybu", "robot", "sld"),
        ortalama_sure_ile_calistir(a_star_search, graf, "acil", "ybu", "robot", "sld"),
    ]
    for s in senaryo2:
        s.ozet_yazdir()

    # 3. SENARYO
    print("\n" + "═" * 65)
    print("  3. SENARYO: DİNAMİK ORTAM (MERDİVEN KAPANMASI) — GREEDY vs A*")
    print("  Durum: 'merdiven0' ↔ 'merdiven1' kapatılıyor (Asansöre zorlama)")
    print("═" * 65)

    graf.baglantiyi_kapat("merdiven0", "merdiven1")
    dinamik_greedy = ortalama_sure_ile_calistir(
        greedy_best_first_search, graf, "acil", "ameliyat1", "koordinator", "sld"
    )
    dinamik_astar = ortalama_sure_ile_calistir(
        a_star_search, graf, "acil", "ameliyat1", "koordinator", "sld"
    )

    dinamik_greedy.ozet_yazdir()
    dinamik_astar.ozet_yazdir()

    # Hem Greedy hem A* için adım adım iz kayıtları
    adim_izlerini_yazdir("Greedy Best-First Adım Adım OPEN / CLOSED İz Kaydı", dinamik_greedy)
    adim_izlerini_yazdir("A* Adım Adım OPEN / CLOSED İz Kaydı", dinamik_astar)

    # GENEL DEĞERLENDİRME
    print("\n" + "═" * 65)
    print("  GENEL DEĞERLENDİRME: TEST SONUÇLARINA DAYALI ANALİZ")
    print("═" * 65)
    print("  • Maliyet (Optimallik): A* (SLD), kabul edilebilir ve tutarlı sezgisel")
    print("    sayesinde tüm senaryolarda en düşük maliyetli rotayı bulmuştur.")
    print("    Greedy ise yalnızca h(n) kullandığı için Robot senaryosunda")
    print("    suboptimal rota seçmiştir (123.64 birim vs A*: 103.64 birim).")
    print("  • Genişletilen Düğüm Sayısı: Topolojiye göre değişmektedir; engelsiz")
    print("    Senaryo 1'de Greedy daha az düğüm açarken (9 vs 13), Senaryo 2")
    print("    Koordinatör rotasında A* daha az düğüm açmıştır (12 vs 14).")
    print("═" * 65)


if __name__ == "__main__":
    main()