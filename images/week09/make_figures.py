"""Draws the figures of week 9. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def one_control():
    return circuit(["|0⟩", "|v⟩"], [("H", 0), ("ctrl", 0, 1, "U"), ("H", 0), ("m", 0)], end_labels=["0 or 1", "|v⟩"])


def phase_estimation_circuit():
    return circuit(["|0⟩", "|0⟩", "|0⟩", "|v⟩"],
                   [[("H", 0), ("H", 1), ("H", 2)], ("ctrl", 2, 3, "U"), ("ctrl", 1, 3, "$U^2$"), ("ctrl", 0, 3, "$U^4$"), ("  QFT$^{-1}$  ", [0, 1, 2]), [("m", 0), ("m", 1), ("m", 2)]],
                   end_labels=["$\\varphi_1$", "$\\varphi_2$", "$\\varphi_3$", "|v⟩"])


def order_circuit():
    return circuit(["|0⟩", "|0⟩", "|0⟩", "|1⟩"],
                   [[("H", 0), ("H", 1), ("H", 2)], ("ctrl", 2, 3, "·a"), ("ctrl", 1, 3, "·a²"), ("ctrl", 0, 3, "·a⁴"), ("  QFT$^{-1}$  ", [0, 1, 2]), [("m", 0), ("m", 1), ("m", 2)]])


def clocks():
    """The control qubits as clock hands for the phase 0.625 = 0.101 in binary."""
    phi = 0.625
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.9))
    for ax, p in zip(axes, [1, 2, 4]):
        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(np.cos(t), np.sin(t), color="#CCCCCC", lw=1.4)
        arrow_patch(ax, (0, 0), (1, 0), "#BBBBBB", 1.6)
        a = 2 * np.pi * ((p * phi) % 1)
        arrow_patch(ax, (0, 0), (np.cos(a), np.sin(a)), BLUE, 3)
        name = "U" if p == 1 else f"$U^{p}$"
        ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), aspect="equal", title=f"{name}: {p}·0.625 = {p * phi:g}\nhand at {np.degrees(a):.0f}°"), ax.axis("off")
    return fig


def qpe(phi, t):
    x = np.arange(2**t)
    return np.abs(np.exp(2j * np.pi * np.outer(phi - x / 2**t, x)).sum(1) / 2**t) ** 2


def histograms():
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 2.9), layout="constrained")
    for ax, (phi, t) in zip(axes, [(0.625, 3), (0.3, 3), (0.3, 6)]):
        P = qpe(phi, t)
        x = np.arange(2**t) / 2**t
        ax.bar(x, P, width=0.75 / 2**t, color=BLUE)
        ax.axvline(phi, color=ORANGE, lw=1.4, ls="--")
        ax.set(title=f"phase {phi}, {t} qubits", xlabel="measured number / $2^t$", ylim=(0, 1.05))
    axes[0].set_ylabel("Probability")
    return fig


def cycle():
    """Multiplying by 7 mod 15: two of the cycles."""
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.2))
    for ax, a, start in zip(axes, [7, 4], [1, 1]):
        nums, v = [start], a * start % 15
        while v != start:
            nums.append(v)
            v = v * a % 15
        r = len(nums)
        ang = [np.pi / 2 - 2 * np.pi * k / r for k in range(r)]
        for k, n in enumerate(nums):
            x, y = np.cos(ang[k]), np.sin(ang[k])
            ax.add_patch(Circle((x, y), 0.23, fc=YELLOW if n == 1 else PALE, ec=BLUE, lw=1.5, zorder=3))
            ax.text(x, y, n, ha="center", va="center", zorder=4, fontsize=14)
            nx, ny = np.cos(ang[(k + 1) % r]), np.sin(ang[(k + 1) % r])
            ax.add_patch(FancyArrowPatch((x, y), (nx, ny), arrowstyle="-|>", mutation_scale=16, shrinkA=21, shrinkB=21, color=ORANGE, lw=1.8, connectionstyle=f"arc3,rad={-0.25 if r > 2 else -0.35}"))
        ax.set(xlim=(-1.5, 1.5), ylim=(-1.45, 1.45), aspect="equal", title=f"multiply by {a} (mod 15): order {r}"), ax.axis("off")
    return fig


def powers():
    fig, ax = plt.subplots(figsize=(7.6, 2.8), layout="constrained")
    x = np.arange(0, 37)
    y = [pow(5, int(k), 91) for k in x]
    ax.plot(x, y, "-", color="#BBBBBB", lw=1), ax.plot(x, y, "o", color=BLUE, ms=5)
    ones = [k for k in x if y[k] == 1]
    ax.plot(ones, [1] * len(ones), "o", color=ORANGE, ms=8)
    ax.set(xlabel="x", ylabel="$5^x$ mod 91", xticks=range(0, 37, 6))
    ax.set_title("looks random, but it comes back to 1 every 12 steps", loc="left")
    return fig


def order_histogram():
    t, r = 6, 4
    P = sum(qpe(s / r, t) for s in range(r)) / r
    t2, r2 = 6, 6
    Q = sum(qpe(s / r2, t2) for s in range(r2)) / r2
    fig, axes = plt.subplots(1, 2, figsize=(9, 2.7), sharey=True, layout="constrained")
    for ax, V, title in zip(axes, [P, Q], ["order r = 4: peaks at 0, 1/4, 2/4, 3/4", "order r = 6: peaks near 0, 1/6, 2/6, …"]):
        ax.bar(range(64), V, color=BLUE), ax.set(title=title, xlabel="measured number (6 qubits, 0 to 63)", xticks=range(0, 64, 8))
    axes[0].set_ylabel("Probability")
    return fig


save_all(__file__, [one_control, phase_estimation_circuit, order_circuit, clocks, histograms, cycle, powers, order_histogram])
