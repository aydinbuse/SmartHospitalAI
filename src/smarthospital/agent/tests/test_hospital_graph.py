"""
test_hospital_graph.py — HastaneGraf ve Temel Modeller İçin Birim Testleri
Kapsam: Graf topolojisi, kat geçiş maliyetleri, robot erişim kısıtları,
        sezgisel mesafeler (SLD/Manhattan), dinamik kenar yönetimi ve
        veri modeli değişmezliği.
"""

import io
import os
import sys
import time
from contextlib import redirect_stdout
from dataclasses import FrozenInstanceError

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from Graph.hospital_graph import HastaneGraf
from models.edge import ELEVATOR_PENALTY


def setup() -> HastaneGraf:
    """Her test için temiz ve varsayılan bir HastaneGraf örneği döndürür."""
    return HastaneGraf()


# ==============================================================================
# 1. GRAF TOPOLOJİSİ VE YAPI TESTLERİ
# ==============================================================================

def test_dugum_sayisi():
    """Grafın tam olarak 25 düğümden oluştuğunu doğrular."""
    graf = setup()
    assert len(graf.nodes) == 25, f"Beklenen 25, bulunan {len(graf.nodes)}"


def test_fiziksel_baglanti_sayisi():
    """
    31 çift yönlü fiziksel bağlantının toplam 62 yönlü kenar oluşturduğunu doğrular.
    Not: Çalışma anındaki kapalı yollardan etkilenmemesi için doğrudan _adjacency sayılır.
    """
    graf = setup()
    toplam_yonlu = sum(len(edges) for edges in graf._adjacency.values())
    assert toplam_yonlu == 62, f"Beklenen 62, bulunan {toplam_yonlu}"


def test_kat_dagilimi():
    """Zemin katta (0) 13, birinci katta (1) 12 düğüm bulunduğunu doğrular."""
    graf = setup()
    zemin = [n for n in graf.nodes.values() if n.floor == 0]
    birinci = [n for n in graf.nodes.values() if n.floor == 1]
    assert len(zemin) == 13, f"Zemin kat: beklenen 13, bulunan {len(zemin)}"
    assert len(birinci) == 12, f"1. kat: beklenen 12, bulunan {len(birinci)}"


def test_tum_dugumler_erisebilir():
    """Kayıtlı tüm düğümlere get_node() metodu ile erişilebildiğini doğrular."""
    graf = setup()
    for nid in graf.nodes:
        node = graf.get_node(nid)
        assert node.id == nid


def test_graf_baglilik():
    """Başlangıç düğümünden ('giris') BFS ile tüm 25 düğüme ulaşılabildiğini doğrular."""
    graf = setup()
    ziyaret_edildi = set()
    kuyruk = ["giris"]

    while kuyruk:
        mevcut = kuyruk.pop(0)
        if mevcut in ziyaret_edildi:
            continue
        ziyaret_edildi.add(mevcut)
        for e in graf.get_komsular(mevcut):
            if e.to_node.id not in ziyaret_edildi:
                kuyruk.append(e.to_node.id)

    erisilemeyen = set(graf.nodes.keys()) - ziyaret_edildi
    assert len(erisilemeyen) == 0, f"Erişilemeyen düğümler var: {erisilemeyen}"


# ==============================================================================
# 2. KENAR, MALİYET VE ROBOT FİLTRESİ TESTLERİ
# ==============================================================================

def test_asansor_cezasi():
    """Asansör geçiş maliyetinin merdivenden tam olarak ELEVATOR_PENALTY kadar fazla olduğunu doğrular."""
    graf = setup()
    asansor_kenari = next(e for e in graf.get_komsular("asansor0") if e.to_node.id == "asansor1")
    merdiven_kenari = next(e for e in graf.get_komsular("merdiven0") if e.to_node.id == "merdiven1")

    assert asansor_kenari.cost > merdiven_kenari.cost
    assert abs(asansor_kenari.cost - merdiven_kenari.cost - ELEVATOR_PENALTY) < 1e-9
    assert asansor_kenari.is_elevator is True
    assert merdiven_kenari.is_elevator is False


def test_kenar_cifte_yonlu():
    """Graftaki her kenarın karşı yönde de tanımlı (simetrik) olduğunu doğrular."""
    graf = setup()
    for nid, edges in graf._adjacency.items():
        for e in edges:
            karsit = graf.get_komsular(e.to_node.id)
            assert any(k.to_node.id == nid for k in karsit), (
                f"{e.to_node.id} → {nid} karşıt kenarı eksik"
            )


def test_robot_merdiven_goremez():
    """Otonom robot komşuluk sorgusunda hiçbir merdiven bağlantısının dönmediğini doğrular."""
    graf = setup()
    for nid in graf.nodes:
        for e in graf.get_robot_komsulari(nid):
            assert "merdiven" not in e.from_node.id
            assert "merdiven" not in e.to_node.id


def test_robot_merdiven_dugumunden_bos_dondurur():
    """merdiven0 ve merdiven1 düğümleri için robot komşu listesinin boş döndüğünü doğrular."""
    graf = setup()
    for merdiven_id in ("merdiven0", "merdiven1"):
        assert len(graf.get_robot_komsulari(merdiven_id)) == 0


def test_koordinator_merdiveni_gorebilir():
    """İnsan koordinatör/personel sorgusunda merdiven bağlantılarının erişilebilir olduğunu doğrular."""
    graf = setup()
    acil_komsular = graf.get_komsular("acil")
    assert any("merdiven" in e.to_node.id for e in acil_komsular)


# ==============================================================================
# 3. SEZGİSEL MESAFE (SLD & MANHATTAN) TESTLERİ
# ==============================================================================

def test_sld_admissibility():
    """Doğrudan komşu kenarlarda Öklid (SLD) sezgiseli h(n) <= kenar maliyeti koşulunu sağlar."""
    graf = setup()
    for nid, edges in graf._adjacency.items():
        for e in edges:
            h = graf.sld(nid, e.to_node.id)
            assert h <= e.cost + 1e-9, f"SLD ihlali ({nid}→{e.to_node.id}): h={h:.2f} > cost={e.cost:.2f}"


def test_manhattan_bazi_kenarlarda_buyuk_olabilir():
    """Manhattan mesafesinin çapraz kenarlarda Öklid maliyetini aşabildiğini (non-admissible) doğrular."""
    graf = setup()
    ihlal_sayisi = sum(
        1
        for nid, edges in graf._adjacency.items()
        for e in edges
        if graf.manhattan(nid, e.to_node.id) > e.cost + 1e-9
    )
    assert ihlal_sayisi > 0, "Beklenen Manhattan admissibility ihlali tespit edilemedi"


# ==============================================================================
# 4. DİNAMİK ORTAM (KAPATMA / AÇMA / MALİYET GÜNCELLEME) TESTLERİ
# ==============================================================================

def test_baglanti_kapatma_cifte_yonlu():
    """Kapatılan bir bağlantının her iki yönde de komşuluk sorgularından gizlendiğini doğrular."""
    graf = setup()
    graf.baglantiyi_kapat("triyaj", "radyoloji")

    assert "radyoloji" not in [e.to_node.id for e in graf.get_komsular("triyaj")]
    assert "triyaj" not in [e.to_node.id for e in graf.get_komsular("radyoloji")]


def test_baglanti_acma():
    """Kapatılan bir bağlantı yeniden açıldığında her iki yönün tekrar erişilebilir olduğunu doğrular."""
    graf = setup()
    graf.baglantiyi_kapat("triyaj", "radyoloji")
    graf.baglantiyi_ac("triyaj", "radyoloji")

    assert "radyoloji" in [e.to_node.id for e in graf.get_komsular("triyaj")]
    assert "triyaj" in [e.to_node.id for e in graf.get_komsular("radyoloji")]


def test_kapali_baglanti_robot_da_goremez():
    """Kapatılan bir bağlantının robot komşuluk sorgusunda da filtrelendiğini doğrular."""
    graf = setup()
    graf.baglantiyi_kapat("acil", "triyaj")

    assert "triyaj" not in [e.to_node.id for e in graf.get_robot_komsulari("acil")]


def test_fiziksel_baglanti_sayisi_kapatmadan_etkilenmez():
    """Yol kapatma işleminin temel topolojiyi (_adjacency) bozmadığını doğrular."""
    graf = setup()
    graf.baglantiyi_kapat("triyaj", "radyoloji")
    graf.baglantiyi_kapat("acil", "bekleme")

    toplam = sum(len(graf._adjacency[nid]) for nid in graf.nodes)
    assert toplam == 62


def test_dinamik_senaryo():
    """Koridor kapandığında düğümün komşu sayısının azaldığını ve alternatif komşu kaldığını doğrular."""
    graf = setup()
    baslangic_komsular = [e.to_node.id for e in graf.get_komsular("triyaj")]
    assert "radyoloji" in baslangic_komsular

    graf.baglantiyi_kapat("triyaj", "radyoloji")
    sonraki_sayisi = len(graf.get_komsular("triyaj"))

    assert sonraki_sayisi == len(baslangic_komsular) - 1
    assert sonraki_sayisi > 0


def test_kenar_maliyeti_guncelleme():
    """Dinamik maliyet güncellemesinin kenara çift yönlü uygulandığını doğrular."""
    graf = setup()
    onceki = next(e.cost for e in graf.get_komsular("acil") if e.to_node.id == "triyaj")

    graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=25.0)

    ileri = next(e.cost for e in graf.get_komsular("acil") if e.to_node.id == "triyaj")
    geri = next(e.cost for e in graf.get_komsular("triyaj") if e.to_node.id == "acil")

    assert abs(ileri - 25.0) < 1e-9
    assert abs(geri - 25.0) < 1e-9
    assert abs(ileri - onceki) > 1e-9


def test_kenar_maliyeti_sifirlama():
    """Maliyeti güncellenen kenar sıfırlandığında orijinal Öklid mesafesine döndüğünü doğrular."""
    graf = setup()
    orijinal = next(e.cost for e in graf.get_komsular("acil") if e.to_node.id == "triyaj")

    graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=50.0)
    graf.kenar_maliyetini_sifirla("acil", "triyaj")

    sifirlanan = next(e.cost for e in graf.get_komsular("acil") if e.to_node.id == "triyaj")
    assert abs(sifirlanan - orijinal) < 1e-9


def test_asansor_maliyeti_sifirlaninca_ceza_korunur():
    """Asansör kenarı sıfırlandığında ELEVATOR_PENALTY ek maliyetinin korunduğunu doğrular."""
    graf = setup()
    orijinal = next(e.cost for e in graf.get_komsular("asansor0") if e.to_node.id == "asansor1")

    graf.kenar_maliyeti_guncelle("asansor0", "asansor1", yeni_maliyet=orijinal + 5.0)
    graf.kenar_maliyetini_sifirla("asansor0", "asansor1")

    sifirlanan = next(e.cost for e in graf.get_komsular("asansor0") if e.to_node.id == "asansor1")
    merdiven = next(e.cost for e in graf.get_komsular("merdiven0") if e.to_node.id == "merdiven1")

    assert abs(sifirlanan - orijinal) < 1e-9
    assert sifirlanan > merdiven


def test_kapali_baglanti_acilinca_guncel_maliyet_korunur():
    """Kapatılıp tekrar açılan bağlantının önceki dinamik maliyet değerini koruduğunu doğrular."""
    graf = setup()
    graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=20.0)
    graf.baglantiyi_kapat("acil", "triyaj")
    graf.baglantiyi_ac("acil", "triyaj")

    maliyet = next(e.cost for e in graf.get_komsular("acil") if e.to_node.id == "triyaj")
    assert abs(maliyet - 20.0) < 1e-9


def test_fiziksel_topoloji_maliyet_guncellemeden_etkilenmez():
    """Maliyet güncellemesinin toplam fiziksel kenar sayısını değiştirmediğini doğrular."""
    graf = setup()
    graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=99.0)

    assert sum(len(edges) for edges in graf._adjacency.values()) == 62


def test_kapali_baglantilar_listesi():
    """kapali_baglantilar() metodunun kapalı kenarları tekil çiftler halinde raporladığını doğrular."""
    graf = setup()
    assert graf.kapali_baglantilar() == []

    graf.baglantiyi_kapat("triyaj", "radyoloji")
    kapali = graf.kapali_baglantilar()
    assert len(kapali) == 1
    assert ("radyoloji", "triyaj") in [tuple(sorted(c)) for c in kapali]

    graf.baglantiyi_kapat("acil", "bekleme")
    assert len(graf.kapali_baglantilar()) == 2

    graf.baglantiyi_ac("triyaj", "radyoloji")
    kalan = graf.kapali_baglantilar()
    assert len(kalan) == 1
    assert all("triyaj" not in c and "radyoloji" not in c for c in kalan)


# ==============================================================================
# 5. HATA YÖNETİMİ VE DEĞİŞMEZLİK (FROZEN) TESTLERİ
# ==============================================================================

def test_gecersiz_id_keyerror():
    """Tanımsız düğüm ID'si ile yapılan sorguların KeyError fırlattığını doğrular."""
    graf = setup()
    for metot in (graf.get_node, graf.get_komsular, graf.get_robot_komsulari):
        try:
            metot("var_olmayan_dugum")
            assert False, f"{metot.__name__} KeyError fırlatmadı"
        except KeyError:
            pass


def test_negatif_maliyet_hata_verir():
    """Negatif kenar maliyeti atamasının ValueError ile reddedildiğini doğrular."""
    graf = setup()
    try:
        graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=-5.0)
        assert False, "ValueError beklendi"
    except ValueError:
        pass


def test_nan_maliyet_reddedilir():
    """NaN maliyet değerinin ValueError ile reddedildiğini doğrular."""
    graf = setup()
    try:
        graf.kenar_maliyeti_guncelle("acil", "triyaj", float("nan"))
        assert False, "ValueError beklendi"
    except ValueError:
        pass


def test_sonsuz_maliyet_reddedilir():
    """Sonsuz (inf) maliyet değerinin ValueError ile reddedildiğini doğrular."""
    graf = setup()
    try:
        graf.kenar_maliyeti_guncelle("acil", "triyaj", float("inf"))
        assert False, "ValueError beklendi"
    except ValueError:
        pass


def test_sld_altinda_maliyet_reddedilir():
    """A* admissibility kuralını korumak için SLD değerinden düşük maliyet atamasını reddeder."""
    graf = setup()
    sld = graf.sld("acil", "triyaj")
    try:
        graf.kenar_maliyeti_guncelle("acil", "triyaj", yeni_maliyet=sld - 1.0)
        assert False, "ValueError beklendi"
    except ValueError:
        pass


def test_olmayan_baglantida_maliyet_guncelleme_hata_verir():
    """Doğrudan kenarı olmayan iki düğüm arasında maliyet güncellemesini reddeder."""
    graf = setup()
    try:
        graf.kenar_maliyeti_guncelle("giris", "ameliyat1", yeni_maliyet=10.0)
        assert False, "ValueError beklendi"
    except ValueError:
        pass


def test_olmayan_baglanti_kapatma_hata_verir():
    """Doğrudan kenarı olmayan iki düğüm arasında yol kapatma işlemini reddeder."""
    graf = setup()
    try:
        graf.baglantiyi_kapat("giris", "ameliyat1")
        assert False, "ValueError beklendi"
    except ValueError:
        pass


def test_node_frozen():
    """Node nesnesinin frozen=True olarak tanımlandığını ve alanlarının değiştirilemediğini doğrular."""
    graf = setup()
    node = graf.get_node("acil")
    try:
        setattr(node, "id", "degistirildi")
    except FrozenInstanceError:
        return

    assert False, "FrozenInstanceError beklendi ama fırlatılmadı"


# ==============================================================================
# RAPORLU TEST ÇALIŞTIRICISI
# ==============================================================================

if __name__ == "__main__":
    kategoriler = [
        ("1. GRAF TOPOLOJİSİ VE YAPI", [
            test_dugum_sayisi,
            test_fiziksel_baglanti_sayisi,
            test_kat_dagilimi,
            test_tum_dugumler_erisebilir,
            test_graf_baglilik,
        ]),
        ("2. KENAR, MALİYET VE ROBOT FİLTRESİ", [
            test_asansor_cezasi,
            test_kenar_cifte_yonlu,
            test_robot_merdiven_goremez,
            test_robot_merdiven_dugumunden_bos_dondurur,
            test_koordinator_merdiveni_gorebilir,
        ]),
        ("3. SEZGİSEL MESAFE (SLD & MANHATTAN)", [
            test_sld_admissibility,
            test_manhattan_bazi_kenarlarda_buyuk_olabilir,
        ]),
        ("4. DİNAMİK ORTAM (KAPATMA / AÇMA / MALİYET GÜNCELLEME)", [
            test_baglanti_kapatma_cifte_yonlu,
            test_baglanti_acma,
            test_kapali_baglanti_robot_da_goremez,
            test_fiziksel_baglanti_sayisi_kapatmadan_etkilenmez,
            test_dinamik_senaryo,
            test_kenar_maliyeti_guncelleme,
            test_kenar_maliyeti_sifirlama,
            test_asansor_maliyeti_sifirlaninca_ceza_korunur,
            test_kapali_baglanti_acilinca_guncel_maliyet_korunur,
            test_fiziksel_topoloji_maliyet_guncellemeden_etkilenmez,
            test_kapali_baglantilar_listesi,
        ]),
        ("5. HATA YÖNETİMİ VE DEĞİŞMEZLİK (FROZEN)", [
            test_gecersiz_id_keyerror,
            test_negatif_maliyet_hata_verir,
            test_nan_maliyet_reddedilir,
            test_sonsuz_maliyet_reddedilir,
            test_sld_altinda_maliyet_reddedilir,
            test_olmayan_baglantida_maliyet_guncelleme_hata_verir,
            test_olmayan_baglanti_kapatma_hata_verir,
            test_node_frozen,
        ]),
    ]

    print("\n" + "=" * 74)
    print("  ROL 2 — AJAN & DURUM UZAYI BİRİM TEST RAPORU (SmartHospitalAI)")
    print("=" * 74)

    basarili = 0
    basarisiz = 0
    sira = 1
    genel_baslangic = time.perf_counter()

    for baslik, testler in kategoriler:
        print(f"\n  {baslik}")
        print("  " + "-" * 70)
        for test in testler:
            t0 = time.perf_counter()
            try:
                with redirect_stdout(io.StringIO()):
                    test()
                sure_ms = (time.perf_counter() - t0) * 1000
                etiket = f"{sira:02d}. {test.__name__}"
                print(f"  {etiket:<54} [GEÇTİ] ({sure_ms:4.1f} ms)")
                basarili += 1
            except Exception as ex:
                etiket = f"{sira:02d}. {test.__name__}"
                print(f"  {etiket:<54} [KALDI] -> {ex}")
                basarisiz += 1
            sira += 1

    toplam_ms = (time.perf_counter() - genel_baslangic) * 1000
    print("\n" + "=" * 74)
    print(f"  ÖZET: {basarili}/{basarili + basarisiz} test geçti | "
          f"Başarısız: {basarisiz} | Toplam Süre: {toplam_ms:.1f} ms")
    print("=" * 74 + "\n")
    sys.exit(1 if basarisiz else 0)  