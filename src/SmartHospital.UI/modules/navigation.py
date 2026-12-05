"""
modules/navigation.py — Modül 2: Hastane Durum Uzayı Grafı & Navigasyon Altyapısı
25 düğüm (Zemin kat 13, 1. kat 12) ve 31 çift yönlü bağlantı (62 yönlü kenar).
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from enum import Enum
import math
from typing import Any

ELEVATOR_PENALTY = 10.0


class NodeType(Enum):
    GIRIS = "Giriş / Resepsiyon"
    BEKLEME_SALONU = "Bekleme Salonu"
    ACIL_SERVIS = "Acil Servis"
    TANI_VE_TEDAVI = "Tanı ve Tedavi"
    GORUNTULEME = "Görüntüleme"
    DESTEK = "Destek Birimi"
    YATAK_BIRIMI = "Yatak Birimi"
    AMELIYAT = "Ameliyathane"
    YONETIM_HIZMET = "Yönetim / Hizmet"
    ULASIM_NOKTASI = "Ulaşım Noktası"


@dataclass(frozen=True)
class Node:
    id: str
    name: str
    floor: int
    x: float
    y: float
    node_type: NodeType

    def euclidean_distance_to(self, other: Node) -> float:
        d_floor = 15.0 if self.floor != other.floor else 0.0
        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2 +
            d_floor ** 2
        )

    def manhattan_distance_to(self, other: Node) -> float:
        d_floor = 15.0 if self.floor != other.floor else 0.0
        return (
            abs(self.x - other.x) +
            abs(self.y - other.y) +
            d_floor
        )

    def __str__(self) -> str:
        return f"[{self.id}] {self.name} (Kat {self.floor})"


@dataclass(frozen=True)
class Edge:
    from_node: Node
    to_node: Node
    cost: float
    is_elevator: bool = False

    @staticmethod
    def create(from_node: Node, to_node: Node, is_elevator: bool = False) -> "Edge":
        base_cost = from_node.euclidean_distance_to(to_node)
        cost = base_cost + ELEVATOR_PENALTY if is_elevator else base_cost
        return Edge(
            from_node=from_node,
            to_node=to_node,
            cost=cost,
            is_elevator=is_elevator,
        )

    def __str__(self) -> str:
        etiket = " [ASANSÖR]" if self.is_elevator else ""
        return f"{self.from_node.id} → {self.to_node.id} | Maliyet: {self.cost:.1f}{etiket}"


class HastaneGraf:
    def __init__(self):
        self._nodes: dict[str, Node] = {}
        self._adjacency: dict[str, list[Edge]] = defaultdict(list)
        self._blocked_edges: set[tuple[str, str]] = set()
        self._hastaneyi_olustur()

    def _dugum_ekle(self, node: Node) -> None:
        self._nodes[node.id] = node

    def _kenar_ekle(self, from_id: str, to_id: str, is_elevator: bool = False) -> None:
        a = self._nodes[from_id]
        b = self._nodes[to_id]
        self._adjacency[from_id].append(Edge.create(a, b, is_elevator))
        self._adjacency[to_id].append(Edge.create(b, a, is_elevator))

    def _hastaneyi_olustur(self) -> None:
        self._dugumleri_belirle()
        self._kenarlari_ekle()

    def _dugumleri_belirle(self) -> None:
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

        self._kenar_ekle("asansor0",  "asansor1",  is_elevator=True)
        self._kenar_ekle("merdiven0", "merdiven1", is_elevator=False)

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

    def get_node(self, node_id: str) -> Node:
        if node_id not in self._nodes:
            raise KeyError(f"'{node_id}' ID'li düğüm bulunamadı.")
        return self._nodes[node_id]

    @property
    def nodes(self) -> dict[str, Node]:
        return dict(self._nodes)

    def get_komsular(self, node_id: str) -> tuple[Edge, ...]:
        self.get_node(node_id)
        return tuple(
            e for e in self._adjacency.get(node_id, [])
            if (e.from_node.id, e.to_node.id) not in self._blocked_edges
        )

    def get_robot_komsulari(self, node_id: str) -> tuple[Edge, ...]:
        self.get_node(node_id)
        return tuple(
            e for e in self._adjacency.get(node_id, [])
            if (e.from_node.id, e.to_node.id) not in self._blocked_edges
            and "merdiven" not in e.from_node.id
            and "merdiven" not in e.to_node.id
        )

    def _kenar_var_mi(self, from_id: str, to_id: str) -> bool:
        return any(e.to_node.id == to_id for e in self._adjacency.get(from_id, []))

    def kenar_maliyeti_guncelle(self, from_id: str, to_id: str, yeni_maliyet: float) -> None:
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok.")
        if not math.isfinite(yeni_maliyet) or yeni_maliyet < 0:
            raise ValueError("Kenar maliyeti sonlu ve negatif olmayan bir sayı olmalıdır.")
        minimum = self.sld(from_id, to_id)
        if yeni_maliyet < minimum:
            raise ValueError(
                f"Kenar maliyeti ({yeni_maliyet:.2f}), Öklid mesafesinden ({minimum:.2f}) küçük olamaz."
            )
        self._maliyet_guncelle(from_id, to_id, yeni_maliyet)
        self._maliyet_guncelle(to_id, from_id, yeni_maliyet)

    def _maliyet_guncelle(self, from_id: str, to_id: str, yeni_maliyet: float) -> None:
        edges = self._adjacency[from_id]
        for i, e in enumerate(edges):
            if e.to_node.id == to_id:
                edges[i] = Edge(
                    from_node=e.from_node,
                    to_node=e.to_node,
                    cost=yeni_maliyet,
                    is_elevator=e.is_elevator,
                )
                return

    def kenar_maliyetini_sifirla(self, from_id: str, to_id: str) -> None:
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok.")
        kenar = next(e for e in self._adjacency[from_id] if e.to_node.id == to_id)
        orijinal = Edge.create(kenar.from_node, kenar.to_node, is_elevator=kenar.is_elevator)
        self._maliyet_guncelle(from_id, to_id, orijinal.cost)
        self._maliyet_guncelle(to_id, from_id, orijinal.cost)

    def baglantiyi_kapat(self, from_id: str, to_id: str) -> None:
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok.")
        self._blocked_edges.add((from_id, to_id))
        self._blocked_edges.add((to_id, from_id))

    def baglantiyi_ac(self, from_id: str, to_id: str) -> None:
        self.get_node(from_id)
        self.get_node(to_id)
        if not self._kenar_var_mi(from_id, to_id):
            raise ValueError(f"'{from_id}' ile '{to_id}' arasında fiziksel bağlantı yok.")
        self._blocked_edges.discard((from_id, to_id))
        self._blocked_edges.discard((to_id, from_id))

    def kapali_baglantilar(self) -> list[tuple[str, str]]:
        gorulen: set[tuple[str, str]] = set()
        sonuc: list[tuple[str, str]] = []
        for a, b in self._blocked_edges:
            cift = tuple(sorted([a, b]))
            if cift not in gorulen:
                gorulen.add(cift)
                sonuc.append(cift)
        return sorted(sonuc)

    def sld(self, from_id: str, to_id: str) -> float:
        return self._nodes[from_id].euclidean_distance_to(self._nodes[to_id])

    def manhattan(self, from_id: str, to_id: str) -> float:
        return self._nodes[from_id].manhattan_distance_to(self._nodes[to_id])


def _resolve_goal_node_id(required_resource: str) -> str:
    resource = required_resource.lower()
    if "yoğun bakım" in resource or "ybu" in resource:
        return "ybu"
    if "ameliyat" in resource:
        return "ameliyat1"
    return "mudahale1"


def get_navigation_context(scenario: dict[str, Any]) -> dict[str, Any]:
    graf = HastaneGraf()
    patients = scenario.get("patients", [])
    lead_patient = patients[0] if patients else {}
    required_resource = lead_patient.get("required_resource", "acil müdahale birimi")

    start_id = "triyaj"
    goal_id = _resolve_goal_node_id(required_resource)
    start_node = graf.get_node(start_id)
    goal_node = graf.get_node(goal_id)

    total_directed_edges = sum(len(edges) for edges in graf._adjacency.values())
    floor_0_count = sum(1 for n in graf.nodes.values() if n.floor == 0)
    floor_1_count = sum(1 for n in graf.nodes.values() if n.floor == 1)

    algorithms = [
        {"name": "BFS", "route": "Arama algoritması modülü bekleniyor", "cost": "-", "expanded": "-"},
        {"name": "DFS / IDS", "route": "Arama algoritması modülü bekleniyor", "cost": "-", "expanded": "-"},
        {"name": "UCS", "route": "Arama algoritması modülü bekleniyor", "cost": "-", "expanded": "-"},
        {"name": "Greedy", "route": "Arama algoritması modülü bekleniyor", "cost": "-", "expanded": "-"},
        {"name": "A*", "route": "Arama algoritması modülü bekleniyor", "cost": "-", "expanded": "-"},
    ]

    # Sağdaki kat planı yerleşimiyle hizalanmış SVG koordinatları (viewBox: 440x205)
    # (sx, sy, label_below)
    svg_layout: dict[str, tuple[float, float, bool]] = {
        # Zemin Kat (0)
        "rontgen":    (52.0,   42.0, False),
        "ultrason":   (150.0,  42.0, False),
        "eczane":     (228.0,  42.0, False),
        "lab":        (305.0,  42.0, False),
        "radyoloji":  (98.0,   96.0, False),
        "giris":      (45.0,  164.0, True),
        "bekleme":    (128.0, 164.0, True),
        "acil":       (195.0, 164.0, True),
        "triyaj":     (252.0, 164.0, True),
        "mudahale1":  (302.0, 164.0, True),
        "mudahale2":  (348.0, 164.0, True),
        "asansor0":   (395.0,  58.0, False),
        "merdiven0":  (395.0, 152.0, True),

        # 1. Kat (1)
        "ybu_oda1":   (55.0,   42.0, False),
        "ybu_oda2":   (132.0,  42.0, False),
        "ybu":        (195.0,  42.0, False),
        "hasta_oda1": (262.0,  42.0, False),
        "hasta_oda2": (332.0,  42.0, False),
        "amel_giris": (62.0,  112.0, False),
        "ameliyat1":  (48.0,  156.0, True),
        "ameliyat2":  (128.0, 156.0, True),
        "koridor1":   (215.0, 106.0, True),
        "hemsire":    (315.0, 156.0, True),
        "asansor1":   (395.0,  58.0, False),
        "merdiven1":  (395.0, 152.0, True),
    }

    nodes_summary: list[dict[str, Any]] = []
    for n in graf.nodes.values():
        sx, sy, label_below = svg_layout.get(
            n.id,
            (55 + (n.x / 30.0) * 320, 165 - (n.y / 30.0) * 125, False),
        )
        nodes_summary.append({
            "id": n.id,
            "name": n.name,
            "floor": n.floor,
            "x": n.x,
            "y": n.y,
            "sx": sx,
            "sy": sy,
            "label_below": label_below,
            "type_label": n.node_type.value,
        })

    node_map = {n["id"]: n for n in nodes_summary}

    seen_edges: set[tuple[str, str]] = set()
    edges_summary: list[dict[str, Any]] = []
    vertical_edges: list[dict[str, Any]] = []

    for from_id, edge_list in graf._adjacency.items():
        for e in edge_list:
            to_id = e.to_node.id
            pair = tuple(sorted([from_id, to_id]))
            if pair in seen_edges:
                continue
            seen_edges.add(pair)

            a = node_map[from_id]
            b = node_map[to_id]
            item = {
                "from_id": from_id,
                "to_id": to_id,
                "from_name": e.from_node.name,
                "to_name": e.to_node.name,
                "from_floor": e.from_node.floor,
                "to_floor": e.to_node.floor,
                "cost": round(e.cost, 1),
                "is_elevator": e.is_elevator,
                "blocked": pair in {tuple(sorted(x)) for x in graf.kapali_baglantilar()},
            }
            if e.from_node.floor == e.to_node.floor:
                item["floor"] = e.from_node.floor
                item["x1"], item["y1"] = a["sx"], a["sy"]
                item["x2"], item["y2"] = b["sx"], b["sy"]
                edges_summary.append(item)
            else:
                vertical_edges.append(item)

    return {
        "start_id": start_id,
        "goal_id": goal_id,
        "default_floor": start_node.floor,
        "start_label": f"{start_node.name} (Kat {start_node.floor})",
        "goal_label": f"{goal_node.name} (Kat {goal_node.floor})",
        "sld_distance": round(graf.sld(start_id, goal_id), 2),
        "manhattan_distance": round(graf.manhattan(start_id, goal_id), 2),
        "total_nodes": len(graf.nodes),
        "physical_edges": len(edges_summary) + len(vertical_edges),
        "directed_edges": total_directed_edges,
        "floor_0_count": floor_0_count,
        "floor_1_count": floor_1_count,
        "blocked_edges": graf.kapali_baglantilar(),
        "algorithms": algorithms,
        "nodes_summary": nodes_summary,
        "edges_summary": edges_summary,
        "vertical_edges": vertical_edges,
    }