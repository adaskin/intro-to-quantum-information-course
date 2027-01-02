"""Draws the figures of week 4. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def cnot_circuit():
    return circuit(["control", "target"], [("cx", 0, 1)])


def bell_circuit():
    return circuit(["|0⟩", "|0⟩"], [("H", 0), ("cx", 0, 1)], end_labels=["", "$|\\Phi^+\\rangle$"])


def superdense_circuit():
    return circuit(["Alice |0⟩", "Bob |0⟩"],
                   [("H", 0), ("cx", 0, 1), ("|", "Alice: 2 bits b₁b₂"), ("$X^{b_2}$", 0), ("$Z^{b_1}$", 0), ("|", "sends her qubit"), ("cx", 0, 1), ("H", 0), [("m", 0), ("m", 1)]],
                   end_labels=["b₁", "b₂"])


def correlations():
    """Results of 20 pairs: entangled pairs against two fair coins."""
    rng = np.random.default_rng(5)
    a = rng.integers(0, 2, 20)
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 2.9), layout="constrained")
    for ax, b, title in zip(axes, [a, rng.integers(0, 2, 20)], ["Bell pairs: always the same", "Two separate coins: the same only half of the time"]):
        for row, bits, name in zip([1, 0], [a, b], ["Alice", "Bob"]):
            for k, bit in enumerate(bits):
                ax.add_patch(Rectangle((k, row * 1.1), 0.86, 0.92, fc=BLUE if bit else PALE, ec="white"))
                ax.text(k + 0.43, row * 1.1 + 0.44, bit, ha="center", va="center", color="white" if bit else "black", fontsize=11)
            ax.text(-0.3, row * 1.1 + 0.44, name, ha="right", va="center")
        ax.set(xlim=(-2.2, 20), ylim=(-0.1, 2.2)), ax.axis("off"), ax.set_title(title, loc="left", fontsize=12)
    return fig


def chsh_angles():
    """Measurement directions of Alice and Bob in the plane of |0> and |1>."""
    fig, ax = plt.subplots(figsize=(4.8, 4))
    for angle, name, color, r in [(0, "Alice, x = 0", BLUE, 1), (45, "Alice, x = 1", BLUE, 1), (22.5, "Bob, y = 0", ORANGE, 1), (-22.5, "Bob, y = 1", ORANGE, 1)]:
        a = np.radians(angle)
        arrow_patch(ax, (0, 0), (r * np.cos(a), r * np.sin(a)), color, 2.6)
        ax.text(1.05 * np.cos(a), 1.05 * np.sin(a), name, color=color, va="center")
    for lo, hi, r in [(-22.5, 0, 0.55), (0, 22.5, 0.55), (22.5, 45, 0.55)]:
        t = np.radians(np.linspace(lo, hi, 20))
        ax.plot(r * np.cos(t), r * np.sin(t), color=GREY, lw=1.2)
        m = np.radians((lo + hi) / 2)
        ax.text(0.68 * np.cos(m), 0.68 * np.sin(m), "22.5°", ha="center", va="center", fontsize=10, color=GREY)
    ax.set(xlim=(-0.05, 1.75), ylim=(-0.55, 0.95), aspect="equal"), ax.axis("off")
    return fig


def chsh_win_rate():
    rng = np.random.default_rng(1)
    n = np.unique(np.logspace(1, 4, 60).astype(int))
    fig, ax = plt.subplots(figsize=(6.6, 3.5), layout="constrained")
    alice, bob = np.radians([0, 45]), np.radians([22.5, -22.5])
    x, y = rng.integers(0, 2, (2, n[-1]))
    same = rng.random(n[-1]) < np.cos(alice[x] - bob[y]) ** 2
    wins = np.where(x & y, ~same, same)
    classical = np.where(x & y, False, True)
    ax.plot(n, np.cumsum(wins)[n - 1] / n, "o-", ms=3.5, color=BLUE, lw=1.3)
    ax.plot(n, np.cumsum(classical)[n - 1] / n, "s-", ms=3.5, color=GREY, lw=1.3)
    ax.axhline(0.75, color=GREY, ls="--"), ax.axhline(np.cos(np.pi / 8) ** 2, color=ORANGE, ls="--")
    ax.text(1.08e4, 0.75, "classical limit\n75%", va="center", color=GREY), ax.text(1.08e4, 0.8536, "quantum limit\n85.4%", va="center", color=ORANGE)
    ax.set(xscale="log", xlim=(10, 1e4), ylim=(0.5, 1.02), xlabel="Rounds played", ylabel="Share of rounds won")
    ax.text(13, 0.985, "entangled pairs", color=BLUE), ax.text(13, 0.56, "best classical strategy", color=GREY)
    return fig


save_all(__file__, [cnot_circuit, bell_circuit, superdense_circuit, correlations, chsh_angles, chsh_win_rate])
