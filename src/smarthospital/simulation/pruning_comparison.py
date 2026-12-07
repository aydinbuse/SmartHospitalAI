import csv
import random
from pathlib import Path

from smarthospital.adversarial.game.kaynak import Kaynak
from smarthospital.adversarial.game.durum import Durum
from smarthospital.adversarial.evaluation.budama_analiz import karsilastir

# This file is in src/smarthospital/simulation/, so the project folder is 3 folders up
PROJECT_FOLDER = Path(__file__).resolve().parents[3]
OUTPUT_FILE = PROJECT_FOLDER / "results" / "pruning-comparison.csv"

CASES = [(4, 2), (4, 4), (5, 3), (5, 5), (6, 4), (6, 6), (7, 5), (8, 6)]


def make_resources(count):
    """Creates resources with random values between 10 and 100."""
    resources = []
    for i in range(count):
        value = random.randint(10, 100)
        resources.append(Kaynak(f"K{i + 1}", value))
    return resources


random.seed(42)

with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["resources", "depth", "minimax_nodes", "alphabeta_nodes", "saving_percent", "same_value"])

    for count, depth in CASES:
        start = Durum(make_resources(count), "MAX", 0, 0)
        result = karsilastir(start, depth)

        minimax_nodes = result["minimax"]["ziyaret_edilen_dugum"]
        alphabeta_nodes = result["alpha_beta"]["ziyaret_edilen_dugum"]
        saving = result["analiz"]["tasarruf_yuzdesi"]
        same_value = result["optimal_deger_esit_mi"]

        writer.writerow([count, depth, minimax_nodes, alphabeta_nodes, saving, same_value])
        print(f"Resources: {count}  Depth: {depth}  Minimax: {minimax_nodes}  Alpha-Beta: {alphabeta_nodes}  Saving: %{saving}  Same value: {same_value}")

print("Saved:", OUTPUT_FILE)