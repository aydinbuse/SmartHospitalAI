import sys
import os

# Python'un ana proje dizinini bulabilmesi için bir üst klasörlere çıkıyoruz
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))


import heapq
import time


class HospitalGraph:
    def __init__(self, directed: bool = False):
        self.directed = directed
        self.adj: dict[str, list[tuple[str, float]]] = {}

    def add_node(self, node: str) -> None:
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, u: str, v: str, weight: float = 1.0) -> None:
        self.add_node(u)
        self.add_node(v)
        self.adj[u].append((v, float(weight)))
        if not self.directed:
            self.adj[v].append((u, float(weight)))

    def neighbors(self, node: str) -> list[tuple[str, float]]:
        return self.adj.get(node, [])

    def path_cost(self, path: list[str]) -> float:
        if len(path) < 2:
            return 0.0
        total = 0.0
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            edge_weight = next((w for nxt, w in self.neighbors(u) if nxt == v), None)
            if edge_weight is None:
                raise ValueError(f"Kenar bulunamadi: {u} -> {v}")
            total += edge_weight
        return total


def ucs(graph: HospitalGraph, start: str, goal: str) -> dict:
    start_time = time.perf_counter()

    # OPEN oncelik kuyrugu (min-heap): (kumulatif_maliyet, dugum, izlenen_yol)
    open_heap: list[tuple[float, str, list[str]]] = [(0.0, start, [start])]
    # Her dugum icin simdiye kadar bilinen en dusuk maliyet
    best_cost: dict[str, float] = {start: 0.0}
    closed_set: set[str] = set()
    closed_order: list[str] = []
    open_history: list[list[str]] = []
    expanded_nodes = 0

    while open_heap:
        # O anki OPEN kuyrugundaki dugumleri maliyet sirasina gore kaydet
        open_history.append([node for _, node, _ in sorted(open_heap)])

        cost, current, path = heapq.heappop(open_heap)

        if current in closed_set:
            continue

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return {
                "algorithm": "UCS",
                "found": True,
                "path": path,
                "total_cost": round(cost, 4),
                "expanded_nodes": expanded_nodes,
                "elapsed_ms": round(elapsed_ms, 4),
                "open_history": open_history,
                "closed_list": closed_order,
            }

        closed_set.add(current)
        closed_order.append(current)
        expanded_nodes += 1

        for nxt, weight in graph.neighbors(current):
            new_cost = cost + weight
            if nxt not in closed_set and (nxt not in best_cost or new_cost < best_cost[nxt]):
                best_cost[nxt] = new_cost
                heapq.heappush(open_heap, (new_cost, nxt, path + [nxt]))

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return {
        "algorithm": "UCS",
        "found": False,
        "path": [],
        "total_cost": float("inf"),
        "expanded_nodes": expanded_nodes,
        "elapsed_ms": round(elapsed_ms, 4),
        "open_history": open_history,
        "closed_list": closed_order,
    }


if __name__ == "__main__":
    g = HospitalGraph(directed=False)
    g.add_edge("Giris", "Triyaj", 4)
    g.add_edge("Triyaj", "Koridor_A", 6)
    g.add_edge("Giris", "Koridor_B", 12)
    g.add_edge("Koridor_B", "Ameliyathane", 5)
    g.add_edge("Koridor_A", "Ameliyathane", 8)

    sonuc = ucs(g, "Giris", "Ameliyathane")
    for k, v in sonuc.items():
        print(f"{k}: {v}")   