"""Draws the map of the course for week 15. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def course_map():
    """How the topics of the course lead to each other."""
    box = {"vectors": (0, 3, "Vectors, projection", 1), "phase": (0, 1.5, "Phase, unitary gates", 2), "mean": (0, 0, "Mean, eigenvalues", 3),
           "pairs": (3, 3, "Entanglement", 4), "kick": (3, 1.5, "Phase kickback", 6), "model": (3, 0, "One-qubit AI model", 3),
           "qkd": (6, 3.6, "Teleportation, QKD", 5), "pe": (6, 2.1, "QFT, phase estimation", "7, 9"), "grover": (6, 1.05, "Grover, amplification", 12), "qml": (6, 0, "VQE, QAOA, QML", 13),
           "shor": (9, 2.1, "Order finding, Shor", "9, 10"), "pqc": (9, 3.6, "Post-quantum security", 11)}
    fig, ax = plt.subplots(figsize=(11.2, 4.3))
    w, h = 2.35, 0.72
    for x, y, text, week in box.values():
        last = text in ("Post-quantum security", "Order finding, Shor")
        ax.add_patch(Rectangle((x, y), w, h, fc=YELLOW if last else PALE, ec=ORANGE if last else BLUE, lw=1.5))
        ax.text(x + w / 2, y + 0.45, text, ha="center", va="center", fontsize=11)
        ax.text(x + w / 2, y + 0.17, f"week{'s' if ',' in str(week) else ''} {week}", ha="center", va="center", fontsize=9.5, color=GREY)
    for a, b in [("vectors", "pairs"), ("phase", "kick"), ("mean", "model"), ("mean", "kick"), ("pairs", "qkd"), ("kick", "pe"), ("kick", "grover"), ("model", "qml"), ("pe", "shor")]:
        (x0, y0, *_), (x1, y1, *_) = box[a], box[b]
        arrow_patch(ax, (x0 + w + 0.03, y0 + h / 2), (x1 - 0.03, y1 + h / 2), "black", 1.4)
    for a, b, side in [("shor", "pqc", 1)]:
        (x0, y0, *_), (x1, y1, *_) = box[a], box[b]
        arrow_patch(ax, (x0 + w / 2, y0 + h + 0.03), (x1 + w / 2, y1 - 0.03), "black", 1.4)
    arrow_patch(ax, (6 + w + 0.03, 3.6 + h / 2), (9 - 0.03, 3.6 + h / 2), "black", 1.4)
    ax.set(xlim=(-0.05, 9 + w + 0.05), ylim=(-0.1, 4.45)), ax.axis("off")
    return fig


save_all(__file__, [course_map])
