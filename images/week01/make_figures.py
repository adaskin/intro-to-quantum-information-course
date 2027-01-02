"""Draws the figures of lecture 1. Run: python make_figures.py"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Ellipse, FancyArrowPatch, Polygon, Rectangle

OUT = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.size": 11, "axes.labelsize": 11, "axes.titlesize": 11,
    "xtick.labelsize": 9, "ytick.labelsize": 9, "legend.fontsize": 10,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "savefig.dpi": 200, "savefig.bbox": "tight",
})
BLUE, ORANGE, GREY, BEAM = "#1F5FA8", "#C2410C", "#555555", "#F2B705"


def arrow(angle):
    """Unit vector at this angle (degrees)."""
    a = np.radians(angle)
    return np.array([np.cos(a), np.sin(a)])


def send_photons(filters, n, rng):
    """Fraction of n unpolarized photons that pass all filters."""
    angles = np.radians(rng.uniform(0, 180, n))
    states = np.column_stack([np.cos(angles), np.sin(angles)])
    for f in filters:
        amplitude = states @ arrow(f)
        passes = rng.random(len(states)) < amplitude**2
        states = np.tile(arrow(f), (passes.sum(), 1))
    return len(states) / n


def draw_filter(ax, x, y, angle, label):
    """A round filter; the lines show the direction it lets through."""
    w = h = 1.05
    disk = Ellipse((x, y), w, h, fc="white", ec=GREY, lw=1.5, zorder=3)
    ax.add_patch(disk)
    ux, uy = arrow(angle)
    for s in np.linspace(-0.8, 0.8, 7):
        px, py = -uy * s, ux * s                      # shift sideways
        half = np.sqrt(max(0, 1 - s * s)) * 0.93
        ax.plot([x + w / 2 * (px - ux * half), x + w / 2 * (px + ux * half)],
                [y + h / 2 * (py - uy * half), y + h / 2 * (py + uy * half)],
                color=BLUE, lw=1.3, zorder=4, solid_capstyle="round")
    ax.text(x, y - 0.66, label, ha="center", va="top", color=GREY, fontsize=10)


def three_experiments():
    fig, ax = plt.subplots(figsize=(7, 5.2))
    rows = [("One filter", [(3, 0)], [1, 0.5], "50%"),
            ("Two crossed filters", [(3, 0), (6, 90)], [1, 0.5, 0], "0%"),
            ("One more in between", [(3, 0), (4.5, 45), (6, 90)], [1, 0.5, 0.25, 0.125], "12.5%")]
    for (title, filters, light, result), y in zip(rows, [4.6, 2.3, 0]):
        xs = [1.0] + [f[0] for f in filters] + [8.0]
        for x0, x1, level in zip(xs[:-1], xs[1:], light):
            if level > 0:
                ax.add_patch(Rectangle((x0, y - 0.42 * level), x1 - x0, 0.84 * level, fc=BEAM, ec="none", zorder=1))
        ax.text(0.85, y, "light", ha="right", va="center")
        for x, angle in filters:
            draw_filter(ax, x, y, angle, f"{angle}°")
        ax.add_patch(Rectangle((8.0, y - 0.55), 0.12, 1.1, fc=GREY, ec="none"))
        ax.text(8.35, y, result, ha="left", va="center")
        ax.text(0.2, y + 0.75, title, ha="left", va="bottom")
    ax.text(8.06, 5.35, "screen", ha="center", va="bottom", color=GREY, fontsize=10)
    ax.set(xlim=(0, 9.4), ylim=(-1.1, 5.9), aspect="equal")
    ax.axis("off")
    return fig


def projection():
    theta = 35
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    c, s = arrow(theta)
    kw = dict(arrowstyle="-|>", mutation_scale=16, shrinkA=0, shrinkB=0)
    ax.add_patch(Arc((0, 0), 2, 2, theta1=0, theta2=90, color="#BBBBBB", lw=1, ls="--"))
    ax.add_patch(FancyArrowPatch((0, 0), (1.18, 0), color=GREY, lw=1.2, **kw))
    ax.add_patch(FancyArrowPatch((0, 0), (0, 1.18), color=GREY, lw=1.2, **kw))
    ax.plot([c, c], [0, s], color=GREY, ls=":", lw=1.5)
    ax.plot([0, c], [s, s], color=GREY, ls=":", lw=1.5)
    ax.add_patch(FancyArrowPatch((0, 0), (c, 0), color=ORANGE, lw=4, **kw))
    ax.add_patch(FancyArrowPatch((0, 0), (c, s), color=BLUE, lw=2.5, **kw))
    ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=theta, color="black", lw=1.2))
    ax.text(0.30, 0.085, r"$\theta$", fontsize=11)
    ax.text(c + 0.03, s + 0.03, "photon, length 1", color=BLUE)
    ax.text(c / 2, -0.06, r"shadow on the filter: $\cos\theta$", ha="center", va="top", color=ORANGE)
    ax.text(-0.04, s, r"$\sin\theta$", ha="right", va="center", color=GREY)
    ax.text(1.21, 0, r"$|H\rangle$", va="center")
    ax.text(0, 1.21, r"$|V\rangle$", ha="center", va="bottom")
    ax.set(xlim=(-0.3, 1.5), ylim=(-0.2, 1.35), aspect="equal")
    ax.axis("off")
    return fig


def one_by_one():
    rng = np.random.default_rng(4)
    p = np.cos(np.radians(30)) ** 2
    n = 1000
    clicks = rng.random((3, n)) < p
    fig, (a, b) = plt.subplots(2, 1, figsize=(6, 4.4), height_ratios=[1, 3.2], layout="constrained")
    k = np.arange(1, 41)
    hit = clicks[0, :40]
    a.scatter(k[hit], np.ones(hit.sum()), s=26, color=BLUE)
    a.scatter(k[~hit], np.zeros((~hit).sum()), s=26, facecolors="white", edgecolors=ORANGE, linewidths=1.5)
    a.set(yticks=[0, 1], yticklabels=["absorbed", "passes"], ylim=(-0.5, 1.5), xlim=(0, 41), xlabel="Photon number (first 40)")
    for row, style in zip(clicks, ["-", "--", ":"]):
        b.plot(np.arange(1, n + 1), np.cumsum(row) / np.arange(1, n + 1), style, color=BLUE, lw=1.5)
    b.axhline(p, color=ORANGE, lw=1.5)
    b.text(1080, p, "model:\n" + r"$\cos^2 30°$" + "\n= 0.75", color=ORANGE, va="center")
    b.set(xscale="log", ylim=(0, 1.05), xlim=(1, n), xlabel="Photons sent", ylabel="Fraction that passed")
    b.set_xticks([1, 10, 100, 1000], ["1", "10", "100", "1000"])
    b.text(1000, 0.56, "three runs", color=BLUE, ha="right")
    return fig


def malus():
    rng = np.random.default_rng(1)
    n = 200
    angles = np.arange(0, 181, 15)
    p = np.cos(np.radians(angles)) ** 2
    hits = rng.binomial(n, p) / n
    z = 1.96                                          # 95% Wilson interval
    mid = (hits + z * z / (2 * n)) / (1 + z * z / n)
    half = z * np.sqrt(hits * (1 - hits) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
    t = np.linspace(0, 180, 400)
    ax.plot(t, np.cos(np.radians(t)) ** 2, color=ORANGE, lw=2, label=r"model: $\cos^2\theta$")
    ax.errorbar(angles, hits, yerr=[np.clip(hits - mid + half, 0, None), np.clip(mid + half - hits, 0, None)],
                fmt="o", color=BLUE, ms=5, capsize=3, label="simulation, 200 photons per angle\n(bars: 95% interval)")
    ax.set(xlabel="Angle between photon and filter (degrees)", ylabel="Fraction that passed",
           xticks=np.arange(0, 181, 30), ylim=(-0.05, 1.05), xlim=(-5, 185))
    ax.legend(loc="upper center")
    return fig


def many_filters():
    rng = np.random.default_rng(2)
    shown = [1, 2, 3, 5, 9, 15, 30, 45, 90]
    sim = [send_photons(np.linspace(0, 90, k + 1), 40000, rng) / 0.5 for k in shown]
    fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
    k = np.arange(1, 91)
    ax.plot(k, np.cos(np.radians(90 / k)) ** (2 * k), color=ORANGE, lw=2, label=r"model: $(\cos^2(90°/N))^N$")
    ax.plot(shown, sim, "o", color=BLUE, ms=5, label="simulation")
    ax.set(xlabel="Number of steps N from 0° to 90°", ylabel="Fraction that survives\nthe turn", ylim=(-0.04, 1.05), xlim=(-2, 93))
    ax.legend(loc="lower right")
    return fig


def stern_gerlach():
    fig, ax = plt.subplots(figsize=(7, 4.6))

    def magnet(x, y, name):
        ax.add_patch(Rectangle((x, y - 0.45), 1.25, 0.9, fc="#E8EEF6", ec=BLUE, lw=1.5))
        ax.text(x + 0.625, y, name, ha="center", va="center")

    def line(x0, y0, x1, y1, on=True):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=12, shrinkA=0, shrinkB=0,
                                     color="black" if on else "#8A8A8A", lw=1.5, ls="-" if on else (0, (3, 2))))

    def block(x, y):
        ax.plot([x, x], [y - 0.16, y + 0.16], color="#8A8A8A", lw=3)

    def last(x, y, up, down):
        line(x, y + 0.2, x + 0.75, y + 0.42)
        ax.text(x + 0.85, y + 0.42, up, va="center")
        if down.endswith(" 0%"):
            line(x, y - 0.2, x + 0.75, y - 0.42, on=False)
        else:
            line(x, y - 0.2, x + 0.75, y - 0.42)
        ax.text(x + 0.85, y - 0.42, down, va="center")

    rows = [(4.0, ["Z", "Z"], r"$\uparrow_z$ 100%", r"$\downarrow_z$ 0%"),
            (2.0, ["Z", "X"], r"$\uparrow_x$ 50%", r"$\downarrow_x$ 50%"),
            (0.0, ["Z", "X", "Z"], r"$\uparrow_z$ 50%", r"$\downarrow_z$ 50%")]
    for y, names, up, down in rows:
        line(-0.3, y, 0.6, y)
        x = 0.6
        for i, name in enumerate(names):
            magnet(x, y, name)
            if i < len(names) - 1:
                axis = name.lower()
                line(x + 1.25, y + 0.2, x + 2.25, y + 0.2)
                ax.text(x + 1.75, y + 0.28, rf"$\uparrow_{axis}$", ha="center", va="bottom")
                line(x + 1.25, y - 0.25, x + 1.75, y - 0.25, on=False)
                block(x + 1.8, y - 0.25)
                x += 2.25
        last(x + 1.25, y, up, down)
    ax.text(-0.3, 4.12, "atoms", ha="left", va="bottom", color=GREY, fontsize=10)
    ax.set(xlim=(-0.35, 8.3), ylim=(-0.75, 4.75), aspect="equal")
    ax.axis("off")
    return fig


FIGURES = {"three-experiments": three_experiments, "projection": projection, "one-by-one": one_by_one,
           "malus": malus, "many-filters": many_filters, "stern-gerlach": stern_gerlach}

if __name__ == "__main__":
    for name, draw in FIGURES.items():
        draw().savefig(OUT / f"{name}.png")
