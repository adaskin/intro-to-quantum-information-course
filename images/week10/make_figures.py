"""Draws the figures of week 10. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def shor_steps():
    """The parts of Shor's algorithm: only one box is quantum."""
    steps = [("choose a", "random number", 0), ("gcd(a, N)", "lucky factor?", 0), ("order r", "quantum computer", 1), ("fraction", "k/Q → s/r", 0), ("gcd(aʳᐟ² ± 1, N)", "the factors", 0)]
    fig, ax = plt.subplots(figsize=(11, 1.9))
    x = 0
    for i, (top, low, quantum) in enumerate(steps):
        w = 2.9 if i == 4 else 2.5
        ax.add_patch(Rectangle((x, 0), w, 1.1, fc=YELLOW if quantum else PALE, ec=ORANGE if quantum else BLUE, lw=1.6))
        ax.text(x + w / 2, 0.72, top if i < 4 else "$\\gcd(a^{r/2}\\pm 1,\\,N)$", ha="center", va="center", fontsize=13)
        ax.text(x + w / 2, 0.33, low, ha="center", va="center", fontsize=11, color=GREY)
        if i < 4:
            arrow_patch(ax, (x + w + 0.05, 0.55), (x + w + 0.45, 0.55), "black", 1.5)
        x += w + 0.5
    ax.text(7.25, -0.35, "the only quantum step", ha="center", color=ORANGE)
    ax.set(xlim=(-0.1, x - 0.3), ylim=(-0.6, 1.25)), ax.axis("off")
    return fig


def period_21():
    """Result of the quantum part for N = 21, a = 2 with 9 control qubits."""
    Q, r = 512, 6
    P = np.zeros(Q)
    for s in range(r):
        state = (np.arange(Q) % r == s).astype(float)
        P += np.abs(np.fft.fft(state) / Q) ** 2
    fig, ax = plt.subplots(figsize=(8.4, 2.7), layout="constrained")
    ax.bar(range(Q), P, width=2.2, color=BLUE)
    for s in range(r):
        k = round(s * Q / r)
        ax.text(k, P[k] + 0.006, f"{k}", ha="center", color=ORANGE)
    ax.set(xlabel="measured number k (9 control qubits, 0 to 511)", ylabel="Probability", ylim=(0, 0.2), xlim=(-12, 512), title="N = 21, a = 2: peaks near multiples of 512/6")
    return fig


def classical_records():
    """Largest RSA challenge numbers factored with classical computers."""
    data = [(1999, 512, "RSA-155"), (2003, 576, "RSA-576"), (2005, 663, "RSA-200"), (2009, 768, "RSA-768"), (2020, 829, "RSA-250"), (2026.7, 896, "RSA-896")]
    fig, ax = plt.subplots(figsize=(7.2, 3.5), layout="constrained")
    ax.plot([d[0] for d in data], [d[1] for d in data], "o-", color=BLUE, lw=1.6)
    for x, y, name in data:
        ax.text(x, y - 120 if name in ("RSA-576", "RSA-768") else y + 55, name, ha="center", fontsize=10)
    ax.axhline(2048, color=ORANGE, ls="--"), ax.text(1998, 2075, "RSA-2048, used on the internet today", color=ORANGE, va="bottom")
    ax.set(ylim=(300, 2300), xlim=(1997, 2029), xlabel="Year", ylabel="Size of the number (bits)")
    return fig


def qubit_estimates():
    """Published estimates of the physical qubits needed to factor a 2048-bit number."""
    data = [(2012, 1e9, "1 billion\n(Fowler and others)"), (2019, 2e7, "20 million, 8 hours\n(Gidney, Ekerå)"), (2025.4, 1e6, "below 1 million, under a week\n(Gidney)"), (2026.1, 1e5, "below 100 000, other codes\n(Webster and others)")]
    fig, ax = plt.subplots(figsize=(7.6, 3.7), layout="constrained")
    ax.semilogy([d[0] for d in data], [d[1] for d in data], "o-", color=BLUE, lw=1.6)
    for (x, y, t), (dx, ha) in zip(data, [(0.5, "left"), (0.5, "left"), (-0.5, "right"), (-0.5, "right")]):
        ax.text(x + dx, y * (2.2 if ha == "left" else 0.7), t, ha=ha, va="center", fontsize=10.5)
    ax.set(xlim=(2011, 2028), ylim=(2e4, 4e9), xlabel="Year of the estimate", ylabel="Noisy qubits needed")
    return fig


def elliptic_curve():
    """Point addition on y^2 = x^3 - 3x + 4."""
    a, b = -3, 4
    f = lambda x: x**3 + a * x + b
    x = np.linspace(-2.1958, 3, 800)
    y = np.sqrt(np.clip(f(x), 0, None))
    fig, ax = plt.subplots(figsize=(5.4, 4.2))
    ax.plot(x, y, color=BLUE, lw=2.2), ax.plot(x, -y, color=BLUE, lw=2.2)
    P, Q = np.array([-1.9, np.sqrt(f(-1.9))]), np.array([0.4, np.sqrt(f(0.4))])
    m = (Q[1] - P[1]) / (Q[0] - P[0])
    x3 = m * m - P[0] - Q[0]
    R = np.array([x3, P[1] + m * (x3 - P[0])])
    t = np.array([-2.6, 2.6])
    ax.plot(t, P[1] + m * (t - P[0]), color=GREY, lw=1.3)
    ax.plot([x3, x3], [R[1], -R[1]], color=GREY, lw=1.3, ls="--")
    for p, name, dx, dy, c in [(P, "P", -0.28, 0.25, "black"), (Q, "Q", -0.1, 0.35, "black"), (np.array([x3, -R[1]]), "P + Q", -1.15, -0.45, ORANGE)]:
        ax.plot(*p, "o", color=c, ms=8), ax.text(p[0] + dx, p[1] + dy, name, color=c, fontsize=13)
    ax.plot(*R, "o", color=GREY, ms=6)
    ax.set(xlim=(-2.8, 3), ylim=(-4, 4)), ax.axis("off")
    return fig


save_all(__file__, [shor_steps, period_21, classical_records, qubit_estimates, elliptic_curve])
