import os
import sys
import random
import csv

# This file is in src/SmartHospital.Simulation/, so we go one folder up to reach src/
SRC_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PROJECT_FOLDER = os.path.abspath(os.path.join(SRC_FOLDER, ".."))
ADVERSARIAL = os.path.join(SRC_FOLDER, "SmartHospital.Adversarial")
OUTPUT_FILE = os.path.join(PROJECT_FOLDER, "results", "pruning-comparison.csv")

sys.path.insert(0, os.path.join(ADVERSARIAL, "Game"))
sys.path.insert(0, os.path.join(ADVERSARIAL, "Evaluation"))

from kaynak import Kaynak
from durum import Durum
from budama_analiz import karsilastir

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
