import sys
import os

# Python'un ana proje dizinini bulabilmesi için bir üst klasörlere çıkıyoruz
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))


from collections import deque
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


def bfs(graph: HospitalGraph, start: str, goal: str) -> dict:
    start_time = time.perf_counter()

    # OPEN kuyrugu (FIFO): (mevcut_dugum, izlenen_yol)
    open_queue: deque[tuple[str, list[str]]] = deque([(start, [start])])
    in_open: set[str] = {start}
    closed_set: set[str] = set()
    closed_order: list[str] = []
    open_history: list[list[str]] = []
    expanded_nodes = 0

    while open_queue:
        # O anki OPEN listesinin anlik goruntusunu kaydet
        open_history.append([node for node, _ in open_queue])

        current, path = open_queue.popleft()
        in_open.discard(current)

        if current in closed_set:
            continue

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return {
                "algorithm": "BFS",
                "found": True,
                "path": path,
                "total_cost": graph.path_cost(path),
                "expanded_nodes": expanded_nodes,
                "elapsed_ms": round(elapsed_ms, 4),
                "open_history": open_history,
                "closed_list": closed_order,
            }

        closed_set.add(current)
        closed_order.append(current)
        expanded_nodes += 1

        for nxt, _ in graph.neighbors(current):
            if nxt not in closed_set and nxt not in in_open:
                open_queue.append((nxt, path + [nxt]))
                in_open.add(nxt)

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return {
        "algorithm": "BFS",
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

    sonuc = bfs(g, "Giris", "Ameliyathane")
    for k, v in sonuc.items():
        print(f"{k}: {v}")  

        