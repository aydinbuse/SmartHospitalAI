<<<<<<< HEAD:src/SmartHospital.Search/Uninformed/uninformed_search.py

import sys
from pathlib import Path

# Mevcut dosyanın bulunduğu klasör
current_dir = Path(__file__).resolve().parent

# SmartHospital.Search klasörü
search_dir = current_dir.parent

# src klasörü
src_dir = search_dir.parent

# SmartHospital.Agent klasörü
agent_dir = src_dir / "SmartHospital.Agent"

# Python arama yollarına klasörleri ekle
for path in (str(agent_dir), str(search_dir)):
    if path not in sys.path:
        sys.path.insert(0, path)

=======
<<<<<<< Updated upstream:uninformed_search.py
=======

>>>>>>> Stashed changes:src/SmartHospital.Search/Uninformed/uninformed_search.py
>>>>>>> refactor/python-package-structure:uninformed_search.py
from collections import deque
import heapq
import time  

<<<<<<< HEAD:src/SmartHospital.Search/Uninformed/uninformed_search.py
from Graph.hospital_graph import HastaneGraf
=======
<<<<<<< Updated upstream:uninformed_search.py
=======
from smarthospital.agent.graph.hospital_graph import HastaneGraf   
>>>>>>> Stashed changes:src/SmartHospital.Search/Uninformed/uninformed_search.py
>>>>>>> refactor/python-package-structure:uninformed_search.py

def _validate_and_clean_agent(ajan_turu: str) -> str:
    """Ajan türünü temizler ve geçerli olup olmadığını kontrol eder."""
    if not isinstance(ajan_turu, str):
        raise ValueError("Ajan türü metin (string) olmalıdır.")
    cleaned = ajan_turu.lower().strip()
    if cleaned not in ["koordinator", "robot"]:
        raise ValueError(f"Geçersiz ajan türü: {ajan_turu}. ('koordinator' veya 'robot' olmalıdır.)")
    return cleaned


def _get_neighbors(graph: HastaneGraf, node_id: str, ajan_turu: str = "koordinator") -> list[tuple[str, float]]:
    """Ajan türüne göre düğümün açık komşularını (to_id, cost) listesi olarak döndürür."""
    cleaned_agent = _validate_and_clean_agent(ajan_turu)
    komsular = graph.get_robot_komsulari(node_id) if cleaned_agent == "robot" else graph.get_komsular(node_id)
    return [(e.to_node.id, float(e.cost)) for e in komsular]


def _path_cost(graph: HastaneGraf, path: list[str], ajan_turu: str = "koordinator") -> float:
    """Verilen düğüm rotasının güncel kenar maliyetleri toplamını hesaplar."""
    if len(path) < 2:
        return 0.0   

    cleaned_agent = _validate_and_clean_agent(ajan_turu)  
    total = 0.0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        komsular = graph.get_robot_komsulari(u) if cleaned_agent == "robot" else graph.get_komsular(u)
        edge_cost = next((e.cost for e in komsular if e.to_node.id == v), None)
        if edge_cost is None:
            raise ValueError(f"Aktif bağlantı bulunamadı veya kapalı: {u} -> {v}")
        total += float(edge_cost)
    return total


def _build_result(
    algoritma_adi: str,
    baslangic_id: str,
    hedef_id: str,
    ajan_turu: str,
    bulundu: bool,
    rota: list[str],
    toplam_maliyet: float,
    expanded_nodes: int,
    start_time: float,
    open_history: list[list[str]],
    closed_list: list[str],
    extra: dict | None = None,
    iterations: int = 1000,
) -> dict:
    # 1000 çalıştırma ortalaması (gürültüyü önlemek için)
    elapsed_ms = ((time.perf_counter() - start_time) * 1000) / iterations
    result = {
        "algoritma_adi": algoritma_adi,
        "baslangic_id": baslangic_id,
        "hedef_id": hedef_id,
        "ajan_turu": ajan_turu,
        "bulundu": bulundu,
        "rota": rota,
        "toplam_maliyet": round(toplam_maliyet, 4) if bulundu else float("inf"),
        "islem_suresi_ms": round(elapsed_ms, 4),
        "genisletilen_dugum_sayisi": expanded_nodes,
        "adim_izleri": {
            "open_history": open_history,
            "closed_list": closed_list,
        },
    }
    if extra:
        result.update(extra)
    return result


def bfs(graph: HastaneGraf, start: str, goal: str, ajan_turu: str = "koordinator") -> dict:
    cleaned_agent = _validate_and_clean_agent(ajan_turu)

    def run_search():
        open_queue: deque[tuple[str, list[str]]] = deque([(start, [start])])
        in_open: set[str] = {start}
        closed_set: set[str] = set()
        closed_order: list[str] = []
        open_history: list[list[str]] = []
        expanded_nodes = 0

        while open_queue:
            current, path = open_queue.popleft()
            in_open.discard(current)

            if current in closed_set:
                continue

            closed_set.add(current)
            closed_order.append(current)
            expanded_nodes += 1

            for nxt, _ in _get_neighbors(graph, current, cleaned_agent):
                if nxt not in closed_set and nxt not in in_open:
                    open_queue.append((nxt, path + [nxt]))
                    in_open.add(nxt)
            
            open_history.append([node for node, _ in open_queue])

            if current == goal:
                return True, path, expanded_nodes, open_history, closed_order

        return False, [], expanded_nodes, open_history, closed_order

    start_time = time.perf_counter()
    for _ in range(1000):
        found, path, expanded_nodes, open_history, closed_order = run_search()
    
    cost = _path_cost(graph, path, cleaned_agent) if found else float("inf")
    return _build_result("BFS", start, goal, cleaned_agent, found, path, cost, expanded_nodes, start_time, open_history, closed_order)


def dfs(graph: HastaneGraf, start: str, goal: str, ajan_turu: str = "koordinator") -> dict:
    cleaned_agent = _validate_and_clean_agent(ajan_turu)

    def run_search():
        open_stack: list[tuple[str, list[str]]] = [(start, [start])]
        closed_set: set[str] = set()
        closed_order: list[str] = []
        open_history: list[list[str]] = []
        expanded_nodes = 0

        while open_stack:
            current, path = open_stack.pop()

            if current in closed_set:
                continue

            closed_set.add(current)
            closed_order.append(current)
            expanded_nodes += 1

            for nxt, _ in reversed(_get_neighbors(graph, current, cleaned_agent)):
                if nxt not in closed_set:
                    open_stack.append((nxt, path + [nxt]))

            open_history.append([node for node, _ in open_stack])

            if current == goal:
                return True, path, expanded_nodes, open_history, closed_order

        return False, [], expanded_nodes, open_history, closed_order

    start_time = time.perf_counter()
    for _ in range(1000):
        found, path, expanded_nodes, open_history, closed_order = run_search()

    cost = _path_cost(graph, path, cleaned_agent) if found else float("inf")
    return _build_result("DFS", start, goal, cleaned_agent, found, path, cost, expanded_nodes, start_time, open_history, closed_order)


def _dls_step(graph: HastaneGraf, start: str, goal: str, depth_limit: int, ajan_turu: str) -> tuple[bool, list[str], int, list[list[str]], list[str]]:
    open_stack: list[tuple[str, list[str], int]] = [(start, [start], 0)]
    best_depth_seen: dict[str, int] = {start: 0}
    closed_order: list[str] = []
    open_history: list[list[str]] = []
    expanded_nodes = 0

    while open_stack:
        current, path, depth = open_stack.pop()

        expanded_nodes += 1
        closed_order.append(current)

        if current == goal:
            open_history.append([node for node, _, _ in open_stack])
            return True, path, expanded_nodes, open_history, closed_order

        if depth < depth_limit:
            for nxt, _ in reversed(_get_neighbors(graph, current, ajan_turu)):
                next_depth = depth + 1
                if nxt not in best_depth_seen or next_depth < best_depth_seen[nxt]:
                    best_depth_seen[nxt] = next_depth
                    open_stack.append((nxt, path + [nxt], next_depth))

        open_history.append([node for node, _, _ in open_stack])

    return False, [], expanded_nodes, open_history, closed_order


def ids(graph: HastaneGraf, start: str, goal: str, max_depth: int = 25, ajan_turu: str = "koordinator") -> dict:
    cleaned_agent = _validate_and_clean_agent(ajan_turu)

    def run_search():
        total_expanded = 0
        all_open_history: list[list[str]] = []
        all_closed_list: list[str] = []

        for limit in range(max_depth + 1):
            found, path, expanded, open_hist, closed_ord = _dls_step(graph, start, goal, limit, cleaned_agent)
            total_expanded += expanded
            all_open_history.extend(open_hist)
            all_closed_list.extend(closed_ord)

            if found:
                return True, path, total_expanded, all_open_history, all_closed_list, limit

        return False, [], total_expanded, all_open_history, all_closed_list, None

    start_time = time.perf_counter()
    for _ in range(1000):
        found, path, total_expanded, all_open_history, all_closed_list, limit = run_search()

    cost = _path_cost(graph, path, cleaned_agent) if found else float("inf")
    return _build_result(
        "IDS", start, goal, cleaned_agent, found, path, cost, total_expanded, start_time, all_open_history, all_closed_list,
        extra={"depth_found": limit}
    )


def uniform_cost_search(graph: HastaneGraf, start: str, goal: str, ajan_turu: str = "koordinator") -> dict:
    cleaned_agent = _validate_and_clean_agent(ajan_turu)

    def run_search():
        open_heap: list[tuple[float, str, list[str]]] = [(0.0, start, [start])]
        best_cost: dict[str, float] = {start: 0.0}
        closed_set: set[str] = set()
        closed_order: list[str] = []
        open_history: list[list[str]] = []
        expanded_nodes = 0

        while open_heap:
            cost, current, path = heapq.heappop(open_heap)

            if current in closed_set:
                continue

            closed_set.add(current)
            closed_order.append(current)
            expanded_nodes += 1

            if current == goal:
                open_history.append([node for _, node, _ in sorted(open_heap)])
                return True, path, cost, expanded_nodes, open_history, closed_order

            for nxt, weight in _get_neighbors(graph, current, cleaned_agent):
                new_cost = cost + weight
                if nxt not in closed_set and (nxt not in best_cost or new_cost < best_cost[nxt]):
                    best_cost[nxt] = new_cost
                    heapq.heappush(open_heap, (new_cost, nxt, path + [nxt]))

            unique_open_nodes = []
            seen_nodes = set()
            for _, node_id, _ in sorted(open_heap):
                if node_id not in seen_nodes:
                    seen_nodes.add(node_id)
                    unique_open_nodes.append(node_id)
            open_history.append(unique_open_nodes)

        return False, [], float("inf"), expanded_nodes, open_history, closed_order

    start_time = time.perf_counter()
    for _ in range(1000):
        found, path, cost, expanded_nodes, open_history, closed_order = run_search()

    return _build_result("UCS", start, goal, cleaned_agent, found, path, cost, expanded_nodes, start_time, open_history, closed_order)


# Geriye dönük uyumluluk için takma ad
ucs = uniform_cost_search


def run_all_uninformed(
    graph: HastaneGraf,
    start: str,
    goal: str,
    max_depth: int = 25,
    ajan_turu: str = "koordinator",
) -> list[dict]:
    """Tüm bilgisiz arama algoritmalarını aynı senaryoda çalıştırır."""
    cleaned_agent = _validate_and_clean_agent(ajan_turu)
    return [
        bfs(graph, start, goal, cleaned_agent),
        dfs(graph, start, goal, cleaned_agent),
        ids(graph, start, goal, max_depth=max_depth, ajan_turu=cleaned_agent),
        uniform_cost_search(graph, start, goal, ajan_turu=cleaned_agent),
    ]


def print_comparison_table(results: list[dict]) -> None:
    """Karşılaştırma metriklerini konsolda tablo olarak yazdırır."""
    header = f"{'Algoritma':<10} | {'Bulundu':<7} | {'Maliyet':<8} | {'Genisletilen':<12} | {'Sure (ms)':<10} | {'Rota'}"
    print(header)
    print("-" * len(header))
    for r in results:
        rota = " → ".join(r["rota"]) if r["bulundu"] else "Yol yok"
        maliyet_str = f"{r['toplam_maliyet']:.4f}" if r["toplam_maliyet"] != float("inf") else "INF"
        print(
            f"{r['algoritma_adi']:<10} | "
            f"{str(r['bulundu']):<7} | "
            f"{maliyet_str:<8} | "
            f"{r['genisletilen_dugum_sayisi']:<12} | "
            f"{r['islem_suresi_ms']:<10} | "
            f"{rota}"
        )


def demo_uninformed_scenarios() -> None:
    """Fatma'nın bilgilendirme demosuyla uyumlu bilgisiz arama senaryolarını çalıştırır."""
    graf = HastaneGraf()

    print("\n" + "═" * 65)
    print("  1. SENARYO: ACİL SERVIS ('acil') → AMELİYATHANE ('ameliyat1')")
    print("═" * 65)
    ilk_sonuclar = run_all_uninformed(graf, "acil", "ameliyat1", ajan_turu="koordinator")
    print_comparison_table(ilk_sonuclar)

    print("\n" + "═" * 65)
    print("  2. SENARYO: ACİL SERVIS ('acil') → YOĞUN BAKIM ('ybu')")
    print("═" * 65)
    print("--- Koordinatör Modu (Merdivenler Açık) ---")
    koor_sonuclar = run_all_uninformed(graf, "acil", "ybu", ajan_turu="koordinator")
    print_comparison_table(koor_sonuclar)

    print("\n--- Robot Modu (Merdivenler Kapalı / Sadece Asansör) ---")
    robot_sonuclar = run_all_uninformed(graf, "acil", "ybu", ajan_turu="robot")
    print_comparison_table(robot_sonuclar)

    print("\n" + "═" * 65)
    print("  3. SENARYO: DİNAMİK ORTAM (MERDİVEN KAPANMASI) — ACİL → AMELİYATHANE")
    print("  Durum: 'merdiven0' ↔ 'merdiven1' bağlantısı kapatılıyor")
    print("═" * 65)
    graf.baglantiyi_kapat("merdiven0", "merdiven1")
    dinamik_sonuclar = run_all_uninformed(graf, "acil", "ameliyat1", ajan_turu="koordinator")
    print_comparison_table(dinamik_sonuclar)


if __name__ == "__main__":
    demo_uninformed_scenarios() 

