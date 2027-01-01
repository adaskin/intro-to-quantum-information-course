"""Draws the figures of week 5. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def teleportation_circuit():
    fig = circuit(["Alice |ψ⟩", "Alice |0⟩", "Bob |0⟩"],
                  [("H", 1), ("cx", 1, 2), ("|", "Bell pair shared"), ("cx", 0, 1), ("H", 0), [("m", 0), ("m", 1)], ("|", "2 bits by phone"), ("$X^{b_2}$", 2), ("$Z^{b_1}$", 2)],
                  end_labels=["b₁", "b₂", "|ψ⟩"])
    return fig


def bb84_table():
    """Ten rounds of BB84 as a picture."""
    rng = np.random.default_rng(12)
    n = 10
    bits, a, b = rng.integers(0, 2, (3, n))
    result = np.where(a == b, bits, rng.integers(0, 2, n))
    rows = [("Alice's bit", bits), ("Alice's basis", ["ZX"[i] for i in a]), ("Photon", [["0", "1"], ["+", "−"]]), ("Bob's basis", ["ZX"[i] for i in b]), ("Bob's result", result), ("Key", None)]
    fig, ax = plt.subplots(figsize=(8, 3.5))
    for r, (name, values) in enumerate(rows):
        ax.text(-0.25, -r, name, ha="right", va="center")
        for k in range(n):
            keep = a[k] == b[k]
            v = f"|{[['0', '1'], ['+', '−']][a[k]][bits[k]]}⟩" if name == "Photon" else (str(bits[k]) if keep else "–") if values is None else str(values[k])
            fc = (YELLOW if keep else "#F2F2F2") if values is None else (PALE if "basis" in name and keep else "white")
            ax.add_patch(Rectangle((k, -r - 0.42), 0.94, 0.84, fc=fc, ec="#CCCCCC", lw=0.8))
            ax.text(k + 0.47, -r, v, ha="center", va="center", color="black" if keep or name != "Key" else GREY)
    ax.set(xlim=(-2.3, n), ylim=(-5.6, 0.6)), ax.axis("off")
    return fig


def eve_error():
    """Error rate in the sifted key against the share of photons that Eve measures."""
    rng = np.random.default_rng(2)
    fig, ax = plt.subplots(figsize=(6.2, 3.5), layout="constrained")
    share = np.linspace(0, 1, 11)
    rate = []
    for s in share:
        n = 8000
        bits, a, e, b = rng.integers(0, 2, (4, n))
        listens = rng.random(n) < s
        eve = np.where(a == e, bits, rng.integers(0, 2, n))
        sent_bit, sent_basis = np.where(listens, eve, bits), np.where(listens, e, a)
        got = np.where(sent_basis == b, sent_bit, rng.integers(0, 2, n))
        rate.append(np.mean(got[a == b] != bits[a == b]))
    ax.plot(100 * share, 25 * share, color=ORANGE, lw=2, label="model: 25% × share")
    ax.plot(100 * share, 100 * np.array(rate), "o", color=BLUE, label="simulation")
    ax.axhline(11, color=GREY, ls="--")
    ax.text(0, 11.5, "above 11%: no safe key", color=GREY, va="bottom")
    ax.set(xlabel="Share of photons that Eve measures (%)", ylabel="Errors in the sifted key (%)", ylim=(-0.5, 27))
    ax.legend(loc="lower right")
    return fig


def key_rate():
    q = np.linspace(1e-4, 0.14, 300)
    h = -q * np.log2(q) - (1 - q) * np.log2(1 - q)
    fig, ax = plt.subplots(figsize=(5.8, 3.3), layout="constrained")
    ax.plot(100 * q, np.clip(1 - 2 * h, 0, 1), color=BLUE, lw=2.5)
    ax.plot([11], [0], "o", color=ORANGE, ms=7)
    ax.text(11, 0.07, "11%", color=ORANGE, ha="center")
    ax.set(xlabel="Error rate Q between Alice and Bob (%)", ylabel="Secret bits per sifted bit", ylim=(0, 1.02), xlim=(0, 14))
    return fig


def e91_angles():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.1))
    for ax, who, angles, color in zip(axes, ["Alice chooses", "Bob chooses"], [(0, 22.5, 45), (22.5, 45, 67.5)], [BLUE, ORANGE]):
        for a in angles:
            r = np.radians(a)
            arrow_patch(ax, (0, 0), (np.cos(r), np.sin(r)), color, 2.5)
            ax.text(1.06 * np.cos(r), 1.06 * np.sin(r), f"{a:g}°", va="center", color=color)
        ax.set(xlim=(-0.1, 1.4), ylim=(-0.1, 1.15), aspect="equal", title=who), ax.axis("off")
    return fig


save_all(__file__, [teleportation_circuit, bb84_table, eve_error, key_rate, e91_angles])
