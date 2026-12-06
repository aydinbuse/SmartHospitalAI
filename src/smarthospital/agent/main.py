"""
main.py — Giriş noktası
Rol 2: Ajan & Durum Uzayı Modelleme
ISE 315 — Yapay Zekaya Giriş

Çalıştırma: python -m smarthospital.agent.main
"""

from smarthospital.agent.models.peas_analizi import peas_yazdir
from smarthospital.agent.graph.hospital_graph import HastaneGraf


def main() -> None:
    # ── MODÜL 1: PEAS ANALİZİ ────────────────────────────────────────────
    peas_yazdir()

    input("\nDevam etmek için Enter'a basın...")
    print()

    # ── MODÜL 2: DURUM UZAYI GRAFI ───────────────────────────────────────
    graf = HastaneGraf()
    graf.grafi_yazdir()

    # ── SEZGİSEL MESAFE ÖRNEKLERİ ────────────────────────────────────────
    print("═" * 51)
    print("  SEZGİSEL MESAFE ÖRNEKLERİ")
    print("═" * 51)

    ornekler = [
        ("giris",    "ameliyat1",  "Giriş → Ameliyathane 1"),
        ("acil",     "ybu",        "Acil Servis → YBÜ"),
        ("triyaj",   "ybu_oda2",   "Triyaj → YBÜ Oda 2"),
        ("giris",    "hemsire",    "Giriş → Hemşire Noktası"),
    ]

    print(f"\n  {'Rota':<35} {'SLD (Öklid)':>12}  {'Manhattan':>10}")
    print(f"  {'(maliyet birimi)':<35} {'':>12}  {'':>10}")
    print("  " + "─" * 62)

    for from_id, to_id, label in ornekler:
        sld = graf.sld(from_id, to_id)
        mnh = graf.manhattan(from_id, to_id)
        print(f"  {label:<35} {sld:>12.2f}  {mnh:>10.2f}")

    # ── ROBOT vs KOORDİNATÖR KOMŞU KARŞILAŞTIRMASI ───────────────────────
    print()
    print("═" * 51)
    print("  ROBOT FİLTRELEME — 'acil' düğümü örneği")
    print("═" * 51)
    print()

    print("  [acil düğümü]")
    print("  get_komsular() — Koordinatör (tüm komşular):")
    for e in graf.get_komsular("acil"):
        print(f"    • {e}")

    print()
    print("  get_robot_komsulari() — Robot (merdiven filtrelenmiş):")
    for e in graf.get_robot_komsulari("acil"):
        print(f"    • {e}")

    print()
    print("  [merdiven0 düğümü — kat geçiş noktası]")
    print("  get_komsular() — Koordinatör görebilir:")
    for e in graf.get_komsular("merdiven0"):
        print(f"    • {e}")
    print()
    robot_komsular = graf.get_robot_komsulari("merdiven0")
    print(f"  get_robot_komsulari() — Robot göremez: {robot_komsular}")
    print("  → Robot merdiven düğümünden hiçbir komşuya erişemiyor.")

    # ── DİNAMİK MALİYET SENARYOSU ────────────────────────────────────────
    print()
    print("═" * 51)
    print("  DİNAMİK MALİYET SENARYOSU")
    print("  Acil Servis → Triyaj koridoru yoğunlaşıyor...")
    print("═" * 51)
    print()

    # Kenar maliyetini SLD'den değil, gerçek Edge nesnesinden oku.
    # SLD iki düğüm arası geometrik mesafeyi döndürür; dinamik maliyet
    # güncellemesinden etkilenmez. Gerçek maliyet Edge.cost'ta tutulur.
    onceki_maliyet = next(
        e.cost for e in graf.get_komsular("acil")
        if e.to_node.id == "triyaj"
    )
    print(f"  [ÖNCE] acil → triyaj kenar maliyeti: {onceki_maliyet:.1f}")

    graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=25.0)

    yeni_maliyet = next(
        e.cost for e in graf.get_komsular("acil")
        if e.to_node.id == "triyaj"
    )
    print(f"  [SONRA] acil → triyaj kenar maliyeti: {yeni_maliyet:.1f}")
    print("  → A* algoritması yoğun koridoru daha yüksek maliyetle görür.")
    print("  → Alternatif rota tercih edilebilir hale gelir.")

    graf.kenar_maliyetini_sifirla("acil", "triyaj")
    print("  Koridor normalleşti, maliyet sıfırlandı.")

    # ── DİNAMİK ORTAM SENARYOSU ──────────────────────────────────────────
    print()
    print("═" * 51)
    print("  DİNAMİK ORTAM SENARYOSU")
    print("  Triyaj → Radyoloji koridoru kapanıyor...")
    print("═" * 51)
    print()

    print("  [ÖNCE] triyaj komşuları (tüm bağlantılar açık):")
    for e in graf.get_komsular("triyaj"):
        print(f"    • {e}")

    print()
    graf.baglantiyi_kapat("triyaj", "radyoloji")

    print()
    print("  [SONRA] triyaj komşuları (radyoloji bağlantısı kapalı):")
    for e in graf.get_komsular("triyaj"):
        print(f"    • {e}")

    print()
    print("  → Arama algoritması (Rol 3/4) alternatif rota hesaplar.")
    print("  → Kapalı bağlantılar get_komsular() tarafından döndürülmez.")

    print()
    graf.baglantiyi_ac("triyaj", "radyoloji")
    print("  Koridor yeniden açıldı, sistem normal çalışmaya devam eder.")

    print("\nProgram tamamlandı.")


if __name__ == "__main__":
    main()
