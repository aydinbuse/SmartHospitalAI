import csv
from pathlib import Path

from smarthospital.application.integration import compare_routes

# This file is in src/smarthospital/simulation/, so the project folder is 3 folders up
PROJECT_FOLDER = Path(__file__).resolve().parents[3]
OUTPUT_FILE = PROJECT_FOLDER / "results" / "search-comparison.csv"

# Each scenario: (start, goal, agent type)
SCENARIOS = [
    ("acil", "ameliyat1", "koordinator"),
    ("acil", "ameliyat1", "robot"),
    ("triyaj", "ybu", "koordinator"),
    ("giris", "ybu_oda2", "robot"),
    ("giris", "hasta_oda2", "koordinator"),
    ("triyaj", "bekleme", "koordinator"),
]

COLUMNS = ["start", "goal", "agent_type", "algorithm", "found", "cost", "optimal", "expanded_nodes", "time_ms", "route_length"]

rows = []
for start, goal, agent_type in SCENARIOS:
    comparison = compare_routes(start, goal, agent_type)
    for item in comparison["algorithms"]:
        rows.append({
            "start": start,
            "goal": goal,
            "agent_type": agent_type,
            "algorithm": item["algorithm"],
            "found": item["found"],
            "cost": item["cost"],
            "optimal": item["optimal"],
            "expanded_nodes": item["expanded_nodes"],
            "time_ms": item["time_ms"],
            "route_length": len(item["route"]),
        })

with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

for row in rows:
    print(
        f"{row['start']} -> {row['goal']} ({row['agent_type']}) | "
        f"{row['algorithm']} | cost: {row['cost']} | optimal: {row['optimal']} | "
        f"expanded: {row['expanded_nodes']} | time: {row['time_ms']} ms"
    )

print("Saved:", OUTPUT_FILE)