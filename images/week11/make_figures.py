"""Draws the figures of week 11. Run: python make_figures.py"""
import sys
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def encode():
    return circuit(["α|0⟩+β|1⟩", "|0⟩", "|0⟩"], [("cx", 0, 1), ("cx", 0, 2)], end_labels=["", "α|000⟩+β|111⟩", ""])


def syndrome_circuit():
    """Two extra qubits measure the parities of qubits 1,2 and 2,3."""
    return circuit(["qubit 1", "qubit 2", "qubit 3", "|0⟩", "|0⟩"],
                   [("X", 1), ("|", "an error"), ("cx", 0, 3), ("cx", 1, 3), ("cx", 1, 4), ("cx", 2, 4), [("m", 3), ("m", 4)]], end_labels=["", "", "", "1 (1,2 differ)", "1 (2,3 differ)"])


def decay():
    """A circuit with many gates: the chance that nothing goes wrong."""
    n = np.logspace(0, 7, 300)
    fig, ax = plt.subplots(figsize=(6.8, 3.3), layout="constrained")
    for p, c, name in [(1e-2, GREY, "1%"), (1e-3, BLUE, "0.1%"), (1e-6, ORANGE, "0.0001%")]:
        ax.semilogx(n, (1 - p) ** n, color=c, lw=2.3)
        ax.text(0.16 / p if p > 1e-5 else 0.13 / p, 0.9, f"  {name}", color=c, ha="left")
    ax.set(xlabel="Number of gates", ylabel="Chance of no error", ylim=(0, 1.03))
    ax.text(1.2, 0.08, "error per gate:", color="black")
    return fig


def repetition():
    p = np.linspace(0.001, 1, 400)
    fig, ax = plt.subplots(figsize=(5.8, 3.7), layout="constrained")
    for d, c in [(1, GREY), (3, BLUE), (7, ORANGE), (21, "#7A4B00")]:
        pl = sum(comb(d, k) * p**k * (1 - p) ** (d - k) for k in range((d + 1) // 2, d + 1))
        ax.plot(p, pl, color=c, lw=2.2, label="one bit" if d == 1 else f"{d} copies")
    ax.axvline(0.5, color="#BBBBBB", lw=1, ls="--")
    ax.set(xlabel="Error of one copy", ylabel="Error after the majority vote", xlim=(0, 1), ylim=(0, 1)), ax.legend(loc="upper left")
    return fig


def threshold():
    """Simple model of a surface code: error = 0.1 (p / 1%)^((d + 1) / 2)."""
    p = np.logspace(-3.3, -1.5, 100)
    fig, ax = plt.subplots(figsize=(6.4, 3.7), layout="constrained")
    for d, c in [(3, GREY), (7, BLUE), (15, ORANGE), (25, "#7A4B00")]:
        y = 0.1 * (p / 0.01) ** ((d + 1) / 2)
        keep = y < 0.6
        ax.loglog(p[keep], y[keep], color=c, lw=2.2)
        k = np.argmin(np.abs(p - 1e-3))
        ax.text(4.6e-4, max(0.1 * (4.9e-4 / 0.01) ** ((d + 1) / 2), 1e-17), f"d = {d}", color=c, ha="right", va="center")
    ax.axvline(0.01, color="#999999", ls="--"), ax.text(0.0107, 2e-15, "threshold\nabout 1%", color=GREY)
    ax.set(xlabel="Error of one physical gate", ylabel="Error of the logical qubit", ylim=(1e-18, 1), xlim=(2.6e-4, 0.035))
    return fig


def surface_code():
    """A distance-3 and a distance-5 patch."""
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.4), gridspec_kw={"width_ratios": [3, 5]})
    for ax, d in zip(axes, [3, 5]):
        for i in range(-1, d):
            for j in range(-1, d):
                inside = 0 <= i < d - 1 and 0 <= j < d - 1
                kind = (i + j) % 2
                edge = (i in (-1, d - 1) and 0 <= j < d - 1 and kind == (1 if i == -1 else 1)) or (j in (-1, d - 1) and 0 <= i < d - 1 and kind == 0)
                if inside:
                    ax.add_patch(Rectangle((i, j), 1, 1, fc="#BBD0EA" if kind else "#F8D9A0", ec="white", lw=1))
                elif edge:
                    c = ((i + 1 if i == -1 else i), j + 0.5) if i in (-1, d - 1) else (i + 0.5, (j + 1 if j == -1 else j))
                    from matplotlib.patches import Wedge
                    ang = {(-1, 0): (90, 270), (1, 0): (-90, 90), (0, -1): (180, 360), (0, 1): (0, 180)}[((i == d - 1) - (i == -1), (j == d - 1) - (j == -1))]
                    ax.add_patch(Wedge(c, 0.5, *ang, fc="#BBD0EA" if kind else "#F8D9A0", ec="white"))
        for i in range(d):
            for j in range(d):
                ax.plot(i, j, "o", color="black", ms=8 if d == 3 else 7)
        ax.set(xlim=(-0.8, d - 0.2), ylim=(-0.8, d - 0.2), aspect="equal", title=f"d = {d}: {d * d} data qubits + {d * d - 1} checks"), ax.axis("off")
    return fig


def lattice():
    """One lattice with a good and a bad basis, and the closest point problem."""
    b1, b2 = np.array([1.0, 0.25]), np.array([-0.2, 1.05])
    c1, c2 = 4 * b1 + 3 * b2, 5 * b1 + 4 * b2
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6))
    pts = np.array([i * b1 + j * b2 for i in range(-12, 13) for j in range(-12, 13)])
    for ax, (u, v), title, c in zip(axes, [(b1, b2), (c1, c2)], ["good basis: short, almost a right angle", "bad basis: long, almost parallel"], [BLUE, ORANGE]):
        ax.plot(*pts.T, "o", color="#999999", ms=3.5)
        arrow_patch(ax, (0, 0), u, c, 2.5), arrow_patch(ax, (0, 0), v, c, 2.5)
        t = np.array([2.45, 2.72])
        ax.plot(*t, "x", color="black", ms=9, mew=2.2)
        ax.set(xlim=(-1.3, 5), ylim=(-0.9, 6), aspect="equal", title=title), ax.axis("off")
    return fig


def least_squares():
    """Guess of each secret number by least squares, without and with the remainder."""
    rng = np.random.default_rng(3)
    q, n, m = 97, 8, 200
    A, s, e = rng.integers(0, q, (m, n)), rng.integers(0, q, n), rng.integers(-2, 3, m)
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.1), sharey=True, layout="constrained")
    for ax, b, title in zip(axes, [A @ s + e, (A @ s + e) % q], ["b = A·s + e", "b = A·s + e mod 97"]):
        guess = np.linalg.lstsq(A, b, rcond=None)[0]
        ax.bar(np.arange(n) - 0.2, s, 0.38, color=BLUE, label="secret s"), ax.bar(np.arange(n) + 0.2, guess, 0.38, color=ORANGE, label="least squares")
        ax.set(title=title, xlabel="position in s", xticks=range(n))
    axes[1].legend(loc="upper right", bbox_to_anchor=(1.02, 1.0))
    axes[0].set(ylabel="value", ylim=(-5, 112))
    return fig


def sizes():
    """Bytes on the wire for one key exchange and one signature."""
    fig, axes = plt.subplots(1, 2, figsize=(9, 2.9), layout="constrained")
    kem = [("X25519", 32, 32), ("ML-KEM-768", 1184, 1088)]
    sig = [("Ed25519", 32, 64), ("FN-DSA-512", 897, 666), ("ML-DSA-65", 1952, 3309), ("SLH-DSA-128s", 32, 7856)]
    for ax, rows, second, title in zip(axes, [kem, sig], ["answer", "signature"], ["Key exchange", "Signatures"]):
        y = np.arange(len(rows))[::-1]
        ax.barh(y, [r[1] for r in rows], color=BLUE, height=0.55, label="public key")
        ax.barh(y, [r[2] for r in rows], left=[r[1] for r in rows], color=ORANGE, height=0.55, label=second)
        for k, r in zip(y, rows):
            ax.text(r[1] + r[2] + (30 if rows is kem else 100), k, f"{r[1] + r[2]:,}", va="center", fontsize=10)
        ax.set_yticks(y, [r[0] for r in rows])
        ax.set(title=title, xlabel="bytes", xlim=(0, 3100 if rows is kem else 9500)), ax.legend(loc="upper right" if rows is kem else "upper right")
    return fig


save_all(__file__, [encode, syndrome_circuit, decay, repetition, threshold, surface_code, lattice, least_squares, sizes])
