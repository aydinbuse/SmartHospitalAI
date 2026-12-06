"""
hospital_graph.py — Hastane durum uzayı graf modeli

25 düğüm: Zemin katta 13, 1. katta 12 düğüm.
31 fiziksel bağlantı (çift yönlü eklendiğinden toplam 62 yönlü kenar).

KAPSAM NOTU:
- Fiziksel topoloji (düğümler, bağlantılar): statik — çalışma sırasında değişmez.
- Bağlantı kullanılabilirliği: dinamik — baglantiyi_kapat/ac() ile değişir.
  get_komsular() ve get_robot_komsulari() kapalı bağlantıları filtreler.
- Modellenen dinamik özellik: koridor/kapı kapanması ve yeniden açılması.
- Henüz modellenmeyen özellikler: yatak dolulukları, koridor yoğunluğu,
  stokastik olay üretimi. Bunlar Simulation modülünde genişletilebilir.
"""

from __future__ import annotations
import math
from collections import defaultdict
from models.node import Node, NodeType
from models.edge import Edge


class HastaneGraf:
    """
    Hastane haritasını komşuluk listesi (adjacency list) olarak tutan graf.
    Dışarıya yalnızca salt okunur (tuple) erişim sağlanır.
    """

    def __init__(self):
        self._nodes: dict[str, Node] = {}
        # Komşuluk listesi: id → kenar listesi (dahili, değiştirilebilir)
        self._adjacency: dict[str, list[Edge]] = defaultdict(list)
        # Kapalı bağlantı çifti kümesi: (from_id, to_id)
        # Edge frozen=True olduğundan kenar nesnesi değiştirilmez;
        # kapalı bağlantılar bu kümede tutulur ve komşuluk sorguları filtrelenir.
        self._blocked_edges: set[tuple[str, str]] = set()
        self._hastaneyi_olustur()

    # ── Yardımcı: düğüm ve kenar ekleme ─────────────────────────────────

    def _dugum_ekle(self, node: Node) -> None:
        self._nodes[node.id] = node

    def _kenar_ekle(self, from_id: str, to_id: str,
                    is_elevator: bool = False) -> None:
        """Çift yönlü kenar ekler."""
        a = self._nodes[from_id]
        b = self._nodes[to_id]
        self._adjacency[from_id].append(Edge.create(a, b, is_elevator))
        self._adjacency[to_id].append(Edge.create(b, a, is_elevator))

    # ── Hastaneyi oluştur ─────────────────────────────────────────────────

    def _hastaneyi_olustur(self) -> None:
        self._dugumleri_belirle()
        self._kenarlari_ekle()

    def _dugumleri_belirle(self) -> None:
        # ══════════════════════════════════════
        # ZEMİN KAT — 13 DÜĞÜM (floor = 0)
        # ══════════════════════════════════════
        zemin = [
            Node("giris",     "Giriş / Resepsiyon",  0,  0,  0, NodeType.GIRIS),
            Node("bekleme",   "Bekleme Salonu",       0, 10,  0, NodeType.BEKLEME_SALONU),
            Node("acil",      "Acil Servis",          0, 20,  0, NodeType.ACIL_SERVIS),
            Node("triyaj",    "Triyaj Odası",         0, 20, 10, NodeType.TANI_VE_TEDAVI),
            Node("mudahale1", "Müdahale Odası 1",     0, 30, 10, NodeType.TANI_VE_TEDAVI),
            Node("mudahale2", "Müdahale Odası 2",     0, 30, 20, NodeType.TANI_VE_TEDAVI),
            Node("radyoloji", "Radyoloji",            0, 10, 20, NodeType.GORUNTULEME),
            Node("rontgen",   "Röntgen Odası",        0,  0, 20, NodeType.GORUNTULEME),
            Node("ultrason",  "Ultrason Odası",       0,  0, 30, NodeType.GORUNTULEME),
            Node("eczane",    "Eczane",               0, 10, 30, NodeType.DESTEK),
            Node("lab",       "Laboratuvar",          0, 20, 30, NodeType.DESTEK),
            Node("asansor0",  "Asansör (Z. Kat)",     0, 30, 30, NodeType.ULASIM_NOKTASI),
            Node("merdiven0", "Merdiven (Z. Kat)",    0, 30,  0, NodeType.ULASIM_NOKTASI),
        ]

        # ══════════════════════════════════════
        # 1. KAT — 12 DÜĞÜM (floor = 1)
        # ══════════════════════════════════════
        birinci = [
            Node("asansor1",   "Asansör (1. Kat)",     1, 30, 30, NodeType.ULASIM_NOKTASI),
            Node("merdiven1",  "Merdiven (1. Kat)",    1, 30,  0, NodeType.ULASIM_NOKTASI),
            Node("koridor1",   "Koridor (1. Kat)",     1, 20, 15, NodeType.YONETIM_HIZMET),
            Node("ybu",        "Yoğun Bakım Ünitesi",  1,  0, 10, NodeType.YATAK_BIRIMI),
            Node("ybu_oda1",   "YBÜ Oda 1",            1,  0,  0, NodeType.YATAK_BIRIMI),
            Node("ybu_oda2",   "YBÜ Oda 2",            1,  0, 20, NodeType.YATAK_BIRIMI),
            Node("amel_giris", "Ameliyathane Girişi",  1, 10, 10, NodeType.AMELIYAT),
            Node("ameliyat1",  "Ameliyathane 1",       1, 10,  0, NodeType.AMELIYAT),
            Node("ameliyat2",  "Ameliyathane 2",       1, 10, 20, NodeType.AMELIYAT),
            Node("hasta_oda1", "Hasta Odası 1",        1, 20,  0, NodeType.YATAK_BIRIMI),
            Node("hasta_oda2", "Hasta Odası 2",        1, 20, 30, NodeType.YATAK_BIRIMI),
            Node("hemsire",    "Hemşire Noktası",      1, 30, 15, NodeType.YONETIM_HIZMET),
        ]

        for n in zemin + birinci:
            self._dugum_ekle(n)

    def _kenarlari_ekle(self) -> None:
        # ── Zemin kat iç bağlantılar (16) ───────────────────────────────
        self._kenar_ekle("giris",     "bekleme")
        self._kenar_ekle("bekleme",   "acil")
        self._kenar_ekle("acil",      "triyaj")
        self._kenar_ekle("triyaj",    "mudahale1")
        self._kenar_ekle("mudahale1", "mudahale2")
        self._kenar_ekle("giris",     "radyoloji")
        self._kenar_ekle("radyoloji", "rontgen")
        self._kenar_ekle("rontgen",   "ultrason")
        self._kenar_ekle("ultrason",  "eczane")
        self._kenar_ekle("eczane",    "lab")
        self._kenar_ekle("lab",       "asansor0")
        self._kenar_ekle("mudahale2", "asansor0")
        self._kenar_ekle("acil",      "merdiven0")
        self._kenar_ekle("bekleme",   "radyoloji")
        self._kenar_ekle("radyoloji", "eczane")
        self._kenar_ekle("triyaj",    "radyoloji")

        # ── Kat geçişleri (2) ────────────────────────────────────────────
        self._kenar_ekle("asansor0",  "asansor1",  is_elevator=True)   # +10 ceza
        self._kenar_ekle("merdiven0", "merdiven1", is_elevator=False)  # cezasız

        # ── 1. kat iç bağlantılar (13) ───────────────────────────────────
        self._kenar_ekle("asansor1",   "koridor1")
        self._kenar_ekle("merdiven1",  "koridor1")
        self._kenar_ekle("koridor1",   "ybu")
        self._kenar_ekle("koridor1",   "amel_giris")
        self._kenar_ekle("koridor1",   "hasta_oda1")
        self._kenar_ekle("koridor1",   "hasta_oda2")
        self._kenar_ekle("koridor1",   "hemsire")
        self._kenar_ekle("ybu",        "ybu_oda1")
        self._kenar_ekle("ybu",        "ybu_oda2")
        self._kenar_ekle("amel_giris", "ameliyat1")
        self._kenar_ekle("amel_giris", "ameliyat2")
        self._kenar_ekle("hemsire",    "hasta_oda1")
        self._kenar_ekle("hemsire",    "hasta_oda2")

    # ── Dışa açık API ────────────────────────────────────────────────────

    def get_node(self, node_id: str) -> Node:
        if node_id not in self._nodes:
            raise KeyError(f"'{node_id}' ID'li düğüm bulunamadı.")
        return self._nodes[node_id]

    @property
    def nodes(self) -> dict[str, Node]:
        """
        Düğüm sözlüğünün kopyasını döndürür.
        Dışarıdan yapılan değişiklikler (ekleme/silme) asıl grafı etkilemez.
        Node nesneleri frozen=True olduğundan içerikleri de değiştirilemez.
        """
        return dict(self._nodes)

    def get_komsular(self, node_id: str) -> tuple[Edge, ...]:
        """
        Tüm ajanlar için komşu kenarları döndürür.
        Kapalı bağlantılar (blocked) filtrelenir.
        tuple döndürülerek dışarıdan değiştirme engellenir.
        Koordinatör ve personel ajanları bu metodu kullanır.
        Geçersiz node_id girilirse KeyError fırlatır — sessiz hata olmaz.
        """
        self.get_node(node_id)  # geçersiz ID → KeyError
        return tuple(
            e for e in self._adjacency.get(node_id, [])
            if (e.from_node.id, e.to_node.id) not in self._blocked_edges
        )

    def get_robot_komsulari(self, node_id: str) -> tuple[Edge, ...]:
        """
        Robot ajanı için komşu kenarları döndürür.
        Hem kapalı bağlantılar hem de merdiven kenarları filtrelenir.
        Sedye/ilaç robotu fiziksel olarak merdiven kullanamaz.

        Not: Merdiven filtresi düğüm ID'sindeki 'merdiven' ifadesine dayanır.
        İleride daha sağlam bir tasarım için Edge'e UlaşımTürü alanı eklenebilir.
        """
        self.get_node(node_id)  # geçersiz ID → KeyError
        return tuple(
            e for e in self._adjacency.get(node_id, [])
            if (e.from_node.id, e.to_node.id) not in self._blocked_edges
            and "merdiven" not in e.from_node.id
            and "merdiven" not in e.to_node.id
        )

    # ── Dinamik ortam: bağlantı açma/kapama ──────────────────────────────

    def _kenar_var_mi(self, from_id: str, to_id: str) -> bool:
        """İki düğüm arasında fiziksel kenar bulunup bulunmadığını kontrol eder."""
        return any(e.to_node.id == to_id
                   for e in self._adjacency.get(from_id, []))

    # ── Dinamik maliyet güncelleme ────────────────────────────────────────

    def kenar_maliyeti_guncelle(self, from_id: str, to_id: str,
                                yeni_maliyet: float) -> None:
        """
        Bir bağlantının geçiş maliyetini çalışma sırasında günceller (iki yönlü).

        Kullanım senaryosu:
            Normal koridor   → 10 maliyet birimi
            Yoğun koridor    → 20 maliyet birimi (kalabalık, yavaş geçiş)
            Temizlik/engel   → 50 maliyet birimi (çok yavaş ama geçilebilir)

        Edge nesneleri frozen=True olduğundan doğrudan değiştirilemez.
        Çözüm: ilgili kenar yeni maliyetle yeniden oluşturulur ve listedeki
        yerini alır. Fiziksel topoloji (düğüm ve bağlantı sayısı) değişmez.

        Arama algoritmaları (Rol 3-4) get_komsular() ile güncel maliyeti okur;
        herhangi bir değişiklik gerekmez.
        """
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(
                f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok."
            )
        if not math.isfinite(yeni_maliyet):
            raise ValueError("Kenar maliyeti sonlu bir sayı olmalıdır (NaN/inf kabul edilmez).")
        if yeni_maliyet < 0:
            raise ValueError("Kenar maliyeti negatif olamaz.")

        # A* admissibility garantisi: maliyet SLD'den küçük olamaz.
        # SLD = Öklid sezgiseli h(n). Maliyet < SLD olursa h(n) > gerçek maliyet
        # olur ve A* optimal çözüm garantisini kaybeder.
        minimum = self.sld(from_id, to_id)
        if yeni_maliyet < minimum:
            raise ValueError(
                f"Kenar maliyeti ({yeni_maliyet:.2f}), Öklid mesafesinden "
                f"({minimum:.2f}) küçük olamaz — A* admissibility bozulur."
            )

        self._maliyet_guncelle(from_id, to_id, yeni_maliyet)
        self._maliyet_guncelle(to_id, from_id, yeni_maliyet)
        print(f"  🔄 Maliyet güncellendi: {from_id} ↔ {to_id} → {yeni_maliyet:.1f}")

    def _maliyet_guncelle(self, from_id: str, to_id: str,
                          yeni_maliyet: float) -> None:
        """Tek yönlü kenarı yeni maliyetle değiştirir (iç yardımcı metot)."""
        edges = self._adjacency[from_id]
        for i, e in enumerate(edges):
            if e.to_node.id == to_id:
                # frozen=True → yeni Edge nesnesi oluştur
                edges[i] = Edge(
                    from_node=e.from_node,
                    to_node=e.to_node,
                    cost=yeni_maliyet,
                    is_elevator=e.is_elevator
                )
                return

    def kenar_maliyetini_sifirla(self, from_id: str, to_id: str) -> None:
        """
        Bir bağlantının maliyetini başlangıç değerine (Öklid mesafesi) döndürür.
        Koridor yoğunluğu normalleştiğinde kullanılır.
        """
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(
                f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok."
            )
        # is_elevator bilgisini kenarın kendi özelliğinden al — ID adına bağımlı değil.
        # Böylece ileride düğüm isimleri değişse bile asansör cezası korunur.
        kenar = next(
            e for e in self._adjacency[from_id]
            if e.to_node.id == to_id
        )
        orijinal = Edge.create(kenar.from_node, kenar.to_node,
                               is_elevator=kenar.is_elevator)
        self._maliyet_guncelle(from_id, to_id, orijinal.cost)
        self._maliyet_guncelle(to_id, from_id, orijinal.cost)
        print(f"  ♻️  Maliyet sıfırlandı: {from_id} ↔ {to_id} → {orijinal.cost:.1f}")

    def baglantiyi_kapat(self, from_id: str, to_id: str) -> None:
        """
        Bir bağlantıyı kapatır (iki yönlü).
        Fiziksel bağlantı çift yönlü olduğundan her iki yön de engellenir.
        Kapalı bağlantılar get_komsular() ve get_robot_komsulari() tarafından
        döndürülmez; arama algoritmaları alternatif rota arar.

        Hata: Aralarında fiziksel kenar bulunmayan iki düğüm için ValueError.

        Kullanım senaryosu:
            graf.baglantiyi_kapat("triyaj", "radyoloji")
            # → robot/koordinatör bu koridoru artık kullanamaz
        """
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(
                f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok. "
                f"Olmayan bir bağlantı kapatılamaz."
            )
        self._blocked_edges.add((from_id, to_id))
        self._blocked_edges.add((to_id, from_id))  # çift yönlü
        print(f"  Bağlantı kapatıldı: {from_id} ↔ {to_id}")

    def baglantiyi_ac(self, from_id: str, to_id: str) -> None:
        """
        Kapalı bir bağlantıyı yeniden açar (iki yönlü).
        Hata: Aralarında fiziksel kenar bulunmayan iki düğüm için ValueError.
        """
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(
                f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok."
            )
        self._blocked_edges.discard((from_id, to_id))
        self._blocked_edges.discard((to_id, from_id))
        print(f"   Bağlantı açıldı: {from_id} ↔ {to_id}")

    def kapali_baglantilar(self) -> list[tuple[str, str]]:
        """
        Şu an kapalı olan fiziksel bağlantıları döndürür (tekrarsız, sıralı).
        Her çift küçük ID önce gelecek şekilde sıralanır — tutarlı çıktı için.
        """
        gorulen: set[tuple[str, str]] = set()
        sonuc: list[tuple[str, str]] = []
        for a, b in self._blocked_edges:
            cift = tuple(sorted([a, b]))
            if cift not in gorulen:
                gorulen.add(cift)
                sonuc.append(cift)   # sıralanmış çift
        return sorted(sonuc)         # liste de sıralı

    def sld(self, from_id: str, to_id: str) -> float:
        """SLD (Straight Line Distance) — A* ve Greedy için Öklid sezgiseli."""
        return self._nodes[from_id].euclidean_distance_to(self._nodes[to_id])

    def manhattan(self, from_id: str, to_id: str) -> float:
        """Manhattan mesafesi — karşılaştırma amaçlı, A* için önerilmez."""
        return self._nodes[from_id].manhattan_distance_to(self._nodes[to_id])

    # ── Raporlama ─────────────────────────────────────────────────────────

    def grafi_yazdir(self) -> None:
        toplam_yonlu = sum(len(v) for v in self._adjacency.values())
        print("═" * 51)
        print("       HASTANE GRAF — KOMŞULUK LİSTESİ")
        print("═" * 51)
        print(f"Toplam Düğüm        : {len(self._nodes)}")
        print(f"Fiziksel Bağlantı   : {toplam_yonlu // 2}  "
              f"(çift yönlü kayıt: {toplam_yonlu})")
        print()
        for node_id, edges in self._adjacency.items():
            n = self._nodes[node_id]
            print(f"  {n.name:<28} (Kat {n.floor}, x={n.x:4}, y={n.y:4})")
            for e in edges:
                etiket = " [ASANSÖR]" if e.is_elevator else ""
                kapali = (e.from_node.id, e.to_node.id) in self._blocked_edges
                kapali_str = "  KAPALI" if kapali else ""
                print(f"    └─► {self._nodes[e.to_node.id].name:<26} "
                      f"Maliyet: {e.cost:6.1f}{etiket}{kapali_str}")
            print()
