"""Shared look and helpers for the lecture figures. Used by the weekNN/make_figures.py scripts."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

BLUE, ORANGE, GREY, YELLOW, PALE = "#1F5FA8", "#C2410C", "#555555", "#F2B705", "#E8EEF6"
plt.rcParams.update({
    "font.size": 12, "axes.labelsize": 12, "axes.titlesize": 12,
    "xtick.labelsize": 10, "ytick.labelsize": 10, "legend.fontsize": 11,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "savefig.dpi": 200, "savefig.bbox": "tight",
})


def save_all(script, figures):
    """Draw every figure function and save it next to the script, with - in place of _."""
    folder = Path(script).resolve().parent
    for draw in figures:
        fig = draw()
        fig.savefig(folder / f"{draw.__name__.replace('_', '-')}.png")
        plt.close(fig)


def arrow_patch(ax, start, end, color="black", lw=2, **kw):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=15, shrinkA=0, shrinkB=0, color=color, lw=lw, **kw))


def amplitude_panels(states, titles, labels=None, mark=(), ylim=1.05, width=2.7, height=2.5, ylabel="Amplitude"):
    """One bar chart of real amplitudes per step of an algorithm. mark: positions drawn in orange."""
    fig, axes = plt.subplots(1, len(states), figsize=(width * len(states), height), sharey=True, layout="constrained", squeeze=False)
    for ax, state, title in zip(axes[0], states, titles):
        x = np.arange(len(state))
        ax.bar(x, np.real(state), color=[ORANGE if k in mark else BLUE for k in x], width=0.75)
        ax.axhline(0, color="black", lw=0.8)
        ax.set(ylim=(-ylim, ylim), title=title)
        if labels is not None:
            ax.set_xticks(x, labels, rotation=90 if len(labels[0]) > 2 and len(labels) > 4 else 0)
        ax.spines["bottom"].set_visible(False), ax.tick_params(axis="x", length=0)
    axes[0][0].set_ylabel(ylabel)
    return fig


def circuit(labels, steps, ax=None, step=1.0, end_labels=None, notes=()):
    """Draw a quantum circuit.

    labels: one text per wire, top to bottom.
    steps: one entry per column, each a gate or a list of gates:
      ("H", 0)                 box with text on a wire
      ("QFT", [0, 1, 2])       box over several wires
      ("cx", 0, 1)             CNOT; several controls as a list: ("cx", [0, 1], 2)
      ("ctrl", 0, 1, "U")      controlled box; the target can be a list of wires
      ("m", 0)                 measurement
      ("|", "text")            dashed line with a note above
      None                     empty column
    """
    n = len(labels)
    width = lambda g: 0.62 if g[0] in ("m", "cx", "|") else max(0.62, 0.17 * len(_plain(g[3] if g[0] == "ctrl" else g[0])) + 0.3)
    columns = [[] if s is None else (s if isinstance(s, list) else [s]) for s in steps]
    xs, x = [], 0.55
    for col in columns:
        w = max([width(g) for g in col] + [0.3])
        xs.append(x + w / 2)
        x += w + 0.38 * step
    if ax is None:
        _, ax = plt.subplots(figsize=(max(2.5, (x + 1.5) * 0.78), n * 0.72 + 0.3))
    y = lambda q: -q * 0.95
    double = {}
    for q, text in enumerate(labels):
        ax.text(-0.1, y(q), text, ha="right", va="center")
        stop = next((xs[i] for i, col in enumerate(columns) for g in col if g[0] == "m" and g[1] == q), None)
        ax.plot([0, x if stop is None else stop], [y(q)] * 2, color="black", lw=1.2, zorder=1)
        double[q] = stop
        if end_labels and end_labels[q]:
            ax.text((x if stop is None else stop + 0.35) + 0.08, y(q), end_labels[q], ha="left", va="center")
    for cx, col in zip(xs, columns):
        for g in col:
            kind, w = g[0], width(g)
            if kind == "m":
                ax.add_patch(Rectangle((cx - 0.31, y(g[1]) - 0.31), 0.62, 0.62, fc="white", ec="black", lw=1.2, zorder=3))
                t = np.linspace(0, np.pi, 40)
                ax.plot(cx + 0.2 * np.cos(t), y(g[1]) - 0.12 + 0.2 * np.sin(t), color="black", lw=1.2, zorder=4)
                ax.plot([cx, cx + 0.17], [y(g[1]) - 0.12, y(g[1]) + 0.17], color="black", lw=1.2, zorder=4)
            elif kind == "cx":
                controls = g[1] if isinstance(g[1], list) else [g[1]]
                ends = controls + [g[2]]
                ax.plot([cx, cx], [y(min(ends)), y(max(ends))], color="black", lw=1.4, zorder=2)
                for c in controls:
                    ax.add_patch(Circle((cx, y(c)), 0.085, fc="black", ec="black", zorder=3))
                ax.add_patch(Circle((cx, y(g[2])), 0.21, fc="white", ec="black", lw=1.4, zorder=3))
                ax.plot([cx - 0.21, cx + 0.21], [y(g[2])] * 2, color="black", lw=1.4, zorder=4)
                ax.plot([cx, cx], [y(g[2]) - 0.21, y(g[2]) + 0.21], color="black", lw=1.4, zorder=4)
            elif kind == "|":
                ax.plot([cx, cx], [0.45, y(n - 1) - 0.45], color=ORANGE, lw=1.3, ls="--", zorder=1)
                ax.text(cx, 0.5, g[1], color=ORANGE, ha="center", va="bottom")
            else:
                text = g[3] if kind == "ctrl" else kind
                wires = g[2] if kind == "ctrl" else g[1]
                wires = wires if isinstance(wires, list) else [wires]
                top, low = y(min(wires)) + 0.31, y(max(wires)) - 0.31
                if kind == "ctrl":
                    for c in g[1] if isinstance(g[1], list) else [g[1]]:
                        ax.plot([cx, cx], [y(c), low if c < min(wires) else top], color="black", lw=1.4, zorder=2)
                        ax.add_patch(Circle((cx, y(c)), 0.085, fc="black", ec="black", zorder=3))
                ax.add_patch(Rectangle((cx - w / 2, low), w, top - low, fc=PALE, ec=BLUE, lw=1.4, zorder=3))
                ax.text(cx, (top + low) / 2, text, ha="center", va="center", zorder=4)
    for nx, ny, text in notes:
        ax.text(nx, ny, text, color=ORANGE, ha="center")
    ax.set(xlim=(-1.1, x + 0.9), ylim=(y(n - 1) - 0.6, 0.95), aspect="equal")
    ax.axis("off")
    return ax.figure


def _plain(text):
    """Length of a label without its TeX commands."""
    import re
    return re.sub(r"\\[a-zA-Z]+|[${}^_\\]", lambda m: "x" if m.group(0)[1:2].isalpha() else "", text)
