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


def dfs(graph: HospitalGraph, start: str, goal: str) -> dict:
    start_time = time.perf_counter()

    # OPEN yigini (LIFO): (mevcut_dugum, izlenen_yol)
    open_stack: list[tuple[str, list[str]]] = [(start, [start])]
    closed_set: set[str] = set()
    closed_order: list[str] = []
    open_history: list[list[str]] = []
    expanded_nodes = 0

    while open_stack:
        open_history.append([node for node, _ in open_stack])

        current, path = open_stack.pop()

        if current in closed_set:
            continue

        if current == goal:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return {
                "algorithm": "DFS",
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

        # Komsulari ters sirada ekleyerek listedeki ilk komsunun stack tepesine gelmesini saglariz
        for nxt, _ in reversed(graph.neighbors(current)):
            if nxt not in closed_set:
                open_stack.append((nxt, path + [nxt]))

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return {
        "algorithm": "DFS",
        "found": False,
        "path": [],
        "total_cost": float("inf"),
        "expanded_nodes": expanded_nodes,
        "elapsed_ms": round(elapsed_ms, 4),
        "open_history": open_history,
        "closed_list": closed_order,
    }


def _dls_step(
    graph: HospitalGraph,
    start: str,
    goal: str,
    depth_limit: int,
) -> tuple[bool, list[str], int, list[list[str]], list[str]]:
    open_stack: list[tuple[str, list[str], int]] = [(start, [start], 0)]
    # Ayni dugume daha az derinlikle ulasilabilirse tekrar gezebilmek icin en iyi derinligi tutalim
    best_depth_seen: dict[str, int] = {start: 0}
    closed_order: list[str] = []
    open_history: list[list[str]] = []
    expanded_nodes = 0

    while open_stack:
        open_history.append([node for node, _, _ in open_stack])

        current, path, depth = open_stack.pop()

        if current == goal:
            return True, path, expanded_nodes, open_history, closed_order

        if depth >= depth_limit:
            continue

        closed_order.append(current)
        expanded_nodes += 1

        for nxt, _ in reversed(graph.neighbors(current)):
            next_depth = depth + 1
            if nxt not in best_depth_seen or next_depth < best_depth_seen[nxt]:
                best_depth_seen[nxt] = next_depth
                open_stack.append((nxt, path + [nxt], next_depth))

    return False, [], expanded_nodes, open_history, closed_order


def ids(graph: HospitalGraph, start: str, goal: str, max_depth: int = 20) -> dict:
    start_time = time.perf_counter()

    total_expanded = 0
    all_open_history: list[list[str]] = []
    all_closed_list: list[str] = []

    for limit in range(max_depth + 1):
        found, path, expanded, open_hist, closed_ord = _dls_step(
            graph, start, goal, limit
        )
        total_expanded += expanded
        all_open_history.extend(open_hist)
        all_closed_list.extend(closed_ord)

        if found:
            elapsed_ms = (time.perf_counter() - start_time) * 1000
            return {
                "algorithm": "IDS",
                "found": True,
                "depth_found": limit,
                "path": path,
                "total_cost": graph.path_cost(path),
                "expanded_nodes": total_expanded,
                "elapsed_ms": round(elapsed_ms, 4),
                "open_history": all_open_history,
                "closed_list": all_closed_list,
            }

    elapsed_ms = (time.perf_counter() - start_time) * 1000
    return {
        "algorithm": "IDS",
        "found": False,
        "depth_found": None,
        "path": [],
        "total_cost": float("inf"),
        "expanded_nodes": total_expanded,
        "elapsed_ms": round(elapsed_ms, 4),
        "open_history": all_open_history,
        "closed_list": all_closed_list,
    }


if __name__ == "__main__":
    g = HospitalGraph(directed=False)
    g.add_edge("Giris", "Triyaj", 4)
    g.add_edge("Triyaj", "Koridor_A", 6)
    g.add_edge("Giris", "Koridor_B", 12)
    g.add_edge("Koridor_B", "Ameliyathane", 5)
    g.add_edge("Koridor_A", "Ameliyathane", 8)

    print("--- DFS ---")
    for k, v in dfs(g, "Giris", "Ameliyathane").items():
        print(f"{k}: {v}")

    print("\n--- IDS ---")
    for k, v in ids(g, "Giris", "Ameliyathane").items():
        print(f"{k}: {v}")   