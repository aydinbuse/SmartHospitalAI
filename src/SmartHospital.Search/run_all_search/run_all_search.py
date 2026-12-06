"""
run_all_searches.py — Tüm Bilgisiz ve Bilgili Arama Algoritmalarının Ortak Karşılaştırma Betiği
Modül: SmartHospital.Search | Sorumlu: Rol 3 & Rol 4 Entegrasyonu
"""  

import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))

root_dir = os.path.abspath(
    os.path.join(current_dir, "..", "..", "..")
)

agent_dir = os.path.join(
    root_dir, "src", "SmartHospital.Agent"
)

search_dir = os.path.join(
    root_dir, "src", "SmartHospital.Search"
)

for path in (agent_dir, search_dir):
    if path not in sys.path:
        sys.path.insert(0, path)

from Graph.hospital_graph import HastaneGraf
from Uninformed.uninformed_search import run_all_uninformed
from Informed.greedy_best_first import greedy_best_first_search
from Informed.a_star import a_star_search


def master_karsilastirma_tablosu(graf_nesnesi: HastaneGraf, baslangic: str = "acil", hedef: str = "ameliyat1", ajan_turu: str = "koordinator"):
    # 1. Bilgisiz aramalar (Rol 3: BFS, DFS, IDS, UCS)
    bilgisiz_sonuclar = run_all_uninformed(graf_nesnesi, baslangic, hedef, ajan_turu=ajan_turu)
    
    # 2. Bilgili aramalar (Rol 4: Greedy, A*)
    bilgili_sonuclar = [
        greedy_best_first_search(graf_nesnesi, baslangic, hedef, ajan_turu=ajan_turu, sezgisel="sld"),
        a_star_search(graf_nesnesi, baslangic, hedef, ajan_turu=ajan_turu, sezgisel="sld")
    ]
    
    tum_sonuclar = bilgisiz_sonuclar + bilgili_sonuclar
    
    # Tablo Başlığı
    header = f"{'Algoritma':<28} | {'Bulundu':<7} | {'Maliyet':<8} | {'Genisletilen':<12} | {'Sure (ms)':<10} | {'Rota'}"
    print(header)
    print("-" * len(header))
    
    for r in tum_sonuclar:
        if hasattr(r, "algoritma_adi"):
            algo = r.algoritma_adi
            bulundu = r.bulundu
            maliyet = r.toplam_maliyet
            genisletilen = r.genisletilen_dugum_sayisi
            sure = r.islem_suresi_ms if hasattr(r, "islem_suresi_ms") else getattr(r, "islem_sure_ms", 0.0)
            rota_listesi = r.rota if r.bulundu else []
        else:
            algo = r["algoritma_adi"]
            bulundu = r["bulundu"]
            maliyet = r["toplam_maliyet"]
            genisletilen = r["genisletilen_dugum_sayisi"]
            sure = r["islem_suresi_ms"]
            rota_listesi = r["rota"] if r["bulundu"] else []
            
        rota_str = " → ".join(rota_listesi) if bulundu else "Yol yok"
        maliyet_str = f"{maliyet:.2f}" if maliyet != float("inf") else "INF"
        
        print(
            f"{algo:<28} | "
            f"{str(bulundu):<7} | "
            f"{maliyet_str:<8} | "
            f"{genisletilen:<12} | "
            f"{sure:<10.4f} | "
            f"{rota_str}"
        )

if __name__ == "__main__":
    graf = HastaneGraf()

    print("=" * 115)
    print("  1. SENARYO: ACİL SERVIS ('acil') → AMELİYATHANE ('ameliyat1') [KOORDİNATÖR]")
    print("=" * 115)
    master_karsilastirma_tablosu(graf, "acil", "ameliyat1", "koordinator")

    print("\n" + "=" * 115)
    print("  2. SENARYO: ACİL SERVIS ('acil') → YOĞUN BAKIM ('ybu') [ROBOT MODU]")
    print("=" * 115)
    master_karsilastirma_tablosu(graf, "acil", "ybu", "robot")

    print("\n" + "=" * 115)
    print("  3. SENARYO: DİNAMİK ORTAM (MERDİVEN KAPANMASI) — ACİL → AMELİYATHANE")
    print("  Durum: 'merdiven0' ↔ 'merdiven1' bağlantısı kapatılıyor (Asansöre zorlama)")
    print("=" * 115)
    
    # Dinamik ortam için yeni grafik örneği oluşturup bağlantıyı kapatıyoruz
    graf_dinamik = HastaneGraf()
    graf_dinamik.baglantiyi_kapat("merdiven0", "merdiven1")
    print("  [Bilgi] Bağlantı kapatıldı: merdiven0 ↔ merdiven1\n")
    
    master_karsilastirma_tablosu(graf_dinamik, "acil", "ameliyat1", "koordinator")
    print("=" * 115)


