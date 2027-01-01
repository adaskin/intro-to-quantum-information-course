"""Draws the figures of week 12. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def grover_steps():
    """N = 8, the marked number is 5."""
    state = np.ones(8) / np.sqrt(8)
    marked = state.copy()
    marked[5] *= -1
    after = 2 * marked.mean() - marked
    second = after.copy()
    second[5] *= -1
    states = [state, marked, after, 2 * second.mean() - second]
    fig = amplitude_panels(states, ["start", "first mirror: mark", "second mirror: mean", "after another step"], [str(k) for k in range(8)], mark=[5])
    fig.axes[1].axhline(marked.mean(), color=GREY, ls="--", lw=1.4)
    fig.axes[1].text(-0.4, marked.mean() + 0.17, "mean", color=GREY)
    return fig


def grover_circuit():
    return circuit(["|0⟩", "|0⟩", "|0⟩"], [[("H", 0), ("H", 1), ("H", 2)], ("|", "start"), ("mark 5", [0, 1, 2]), ("|", ""), [("H", 0), ("H", 1), ("H", 2)], ("mark 0", [0, 1, 2]), [("H", 0), ("H", 1), ("H", 2)], ("|", "repeat k times"), [("m", 0), ("m", 1), ("m", 2)]])


def rotation():
    """The two reflections in the plane of wrong and right answers."""
    theta = np.arcsin(1 / np.sqrt(8))
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.6))
    def frame(ax, title):
        t = np.linspace(-0.55, np.pi / 2 + 0.06, 100)
        ax.plot(np.cos(t), np.sin(t), color="#BBBBBB", lw=1.3)
        ax.plot([0, 1.12], [0, 0], color=GREY, lw=1), ax.plot([0, 0], [0, 1.1], color=GREY, lw=1)
        ax.text(1.14, -0.02, "wrong", va="center", color=GREY), ax.text(0, 1.14, "right", ha="center", color=ORANGE)
        ax.set(xlim=(-0.2, 1.5), ylim=(-0.62, 1.28), aspect="equal"), ax.axis("off"), ax.set_title(title, loc="center")
    def vec(ax, a, color, text, lw=2.6, ls="-"):
        arrow_patch(ax, (0, 0), (np.cos(a), np.sin(a)), color, lw, linestyle=ls)
        ax.text(1.07 * np.cos(a), 1.07 * np.sin(a) + (0.03 if a >= 0 else -0.05), text, color=color, va="center")
    def arc(ax, a, b, text, r=0.55):
        t = np.linspace(a, b, 40)
        ax.plot(r * np.cos(t), r * np.sin(t), color="black", lw=1.2)
        m = (a + b) / 2
        ax.text((r + 0.05) * np.cos(m), (r + 0.05) * np.sin(m), text, va="center", fontsize=12)
    frame(axes[0], "start"), vec(axes[0], theta, BLUE, "$|s\\rangle$"), arc(axes[0], 0, theta, "$\\theta$")
    frame(axes[1], "mirror 1: flip the right part"), vec(axes[1], theta, "#9DB9DA", "$|s\\rangle$", 2), vec(axes[1], -theta, BLUE, ""), arc(axes[1], -theta, 0, "$-\\theta$")
    frame(axes[2], "mirror 2: at the start vector"), vec(axes[2], theta, "#9DB9DA", "$|s\\rangle$", 2), vec(axes[2], -theta, "#9DB9DA", "", 2), vec(axes[2], 3 * theta, BLUE, "$3\\theta$")
    return fig


def probability():
    """Chance of a right answer after k steps, for 64 numbers with one solution."""
    theta = np.arcsin(1 / 8)
    k = np.arange(0, 26)
    t = np.linspace(0, 25, 400)
    fig, ax = plt.subplots(figsize=(7.4, 3.2), layout="constrained")
    ax.plot(t, np.sin((2 * t + 1) * theta) ** 2, color="#9DB9DA", lw=1.5)
    ax.plot(k, np.sin((2 * k + 1) * theta) ** 2, "o", color=BLUE)
    ax.plot(6, np.sin(13 * theta) ** 2, "o", color=ORANGE, ms=9)
    ax.text(6.5, 1.06, "stop here: 6 steps", color=ORANGE), ax.text(12.1, 0.3, "too far", ha="center", color=GREY)
    ax.set(xlabel="Number of Grover steps", ylabel="Chance of a right answer", ylim=(0, 1.15), xlim=(-0.5, 25.5))
    return fig


def growth():
    """Average number of checks: N/2 against (pi/4) sqrt(N)."""
    N = np.logspace(0.3, 12, 100)
    fig, ax = plt.subplots(figsize=(6.6, 3.4), layout="constrained")
    ax.loglog(N, N / 2, color=GREY, lw=2.3), ax.loglog(N, np.pi / 4 * np.sqrt(N), color=ORANGE, lw=2.3)
    ax.text(3e7, 3e9, "one after another: N/2", color=GREY, ha="right"), ax.text(3e8, 1.2e3, "Grover: about √N", color=ORANGE)
    ax.set(xlabel="Number of possible answers N", ylabel="Number of checks", ylim=(1, 1e12))
    return fig


def amplify():
    """Runs needed for one good result when one run succeeds with probability a."""
    a = np.logspace(-6, -0.05, 200)
    fig, ax = plt.subplots(figsize=(6.6, 3.4), layout="constrained")
    ax.loglog(a, 1 / a, color=GREY, lw=2.3), ax.loglog(a, np.maximum(1, np.pi / 4 / np.sqrt(a)), color=ORANGE, lw=2.3)
    ax.text(2e-5, 1.2e5, "repeat and hope: 1/a", color=GREY), ax.text(1.5e-6, 18, "amplify: about 1/√a", color=ORANGE)
    ax.set(xlabel="Chance a that one run succeeds", ylabel="Uses of the algorithm", ylim=(0.8, 3e6))
    return fig


def minimum():
    """One run of Duerr-Hoyer minimum finding on 64 random values."""
    rng = np.random.default_rng(11)
    values = rng.integers(10, 1000, 64)
    fig, ax = plt.subplots(figsize=(7.6, 3.1), layout="constrained")
    ax.bar(range(64), values, color="#C9D8EA", width=0.85)
    i = int(np.argsort(values)[40])
    path = [i]
    while values[i] > values.min():
        i = int(rng.choice(np.flatnonzero(values < values[i])))
        path.append(i)
    for n, j in enumerate(path):
        ax.bar(j, values[j], color=ORANGE if n == len(path) - 1 else BLUE, width=0.85)
        ax.text(j, values[j] + 18, str(n), ha="center", color=ORANGE if n == len(path) - 1 else BLUE)
    ax.set(xlabel="position", ylabel="value", ylim=(0, 1080), xlim=(-1, 64))
    return fig


save_all(__file__, [grover_steps, grover_circuit, rotation, probability, growth, amplify, minimum])
