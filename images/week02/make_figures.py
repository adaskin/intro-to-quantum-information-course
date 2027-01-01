"""Draws the figures of week 2. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def two_paths():
    """Bullets against waves at a double slit."""
    x = np.linspace(-6, 6, 800)
    envelope = lambda c: np.exp(-((x - c) ** 2) / 6)
    one, two = envelope(-0.6), envelope(0.6)
    fig, axes = plt.subplots(1, 3, figsize=(9, 2.9), sharey=True, layout="constrained")
    wave = np.abs(np.sqrt(one) * np.exp(1j * 2.6 * x) + np.sqrt(two) * np.exp(-1j * 2.6 * x)) ** 2
    for ax, y, title in zip(axes, [(one, two), (one + two,), (wave,)], ["One slit open at a time", "Both open: bullets", "Both open: electrons"]):
        for k, curve in enumerate(y):
            ax.plot(x, curve, color=BLUE, lw=2, ls="-" if k == 0 else "--")
        ax.set(title=title, xlabel="Position on the screen", xticks=[], yticks=[], ylim=(0, 4.2))
    axes[0].set_ylabel("How often it lands there")
    axes[0].text(-2.2, 1.15, "slit 1", color=BLUE, ha="right")
    axes[0].text(2.2, 1.15, "slit 2", color=BLUE)
    axes[1].plot(x, one, color=GREY, lw=1, ls=":"), axes[1].plot(x, two, color=GREY, lw=1, ls=":")
    return fig


def complex_plane():
    fig, ax = plt.subplots(figsize=(4.6, 4.3))
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color="#BBBBBB", ls="--", lw=1)
    arrow_patch(ax, (-1.35, 0), (1.45, 0), GREY, 1.1), arrow_patch(ax, (0, -1.25), (0, 1.4), GREY, 1.1)
    a = np.radians(40)
    c, s = np.cos(a), np.sin(a)
    arrow_patch(ax, (0, 0), (c, s), BLUE, 2.6)
    ax.plot([c, c], [0, s], ":", color=GREY), ax.plot([0, c], [s, s], ":", color=GREY)
    arc = np.linspace(0, a, 30)
    ax.plot(0.32 * np.cos(arc), 0.32 * np.sin(arc), color="black", lw=1.2)
    ax.text(0.36, 0.11, r"$\varphi$")
    ax.text(c + 0.05, s + 0.04, r"$e^{i\varphi}$", color=BLUE, fontsize=14)
    ax.text(c, -0.07, r"$\cos\varphi$", ha="center", va="top"), ax.text(-0.05, s, r"$\sin\varphi$", ha="right", va="center")
    for x, y, text, ha, va in [(1, -0.07, "1", "left", "top"), (-0.06, 1.0, "i", "right", "bottom"), (-1.03, -0.07, "-1", "right", "top"), (-0.06, -1.0, "-i", "right", "top")]:
        ax.text(x + (0.03 if text == "1" else 0), y, text, ha=ha, va=va)
    for p in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        ax.plot(*p, "o", color=ORANGE, ms=6)
    ax.text(1.47, 0.04, "real", ha="right", va="bottom", color=GREY), ax.text(0.05, 1.36, "imaginary", color=GREY)
    ax.set(xlim=(-1.4, 1.55), ylim=(-1.3, 1.45), aspect="equal"), ax.axis("off")
    return fig


def polarizations():
    """Path of the electric field for different phases between H and V."""
    fig, axes = plt.subplots(1, 4, figsize=(9, 2.7))
    t = np.linspace(0, 2 * np.pi, 200)
    cases = [("H + V", 0), ("H + iV", np.pi / 2), ("H − V", np.pi), ("H − iV", -np.pi / 2)]
    names = ["phase 0: diagonal", "phase 90°: circular", "phase 180°: diagonal", "phase −90°: circular"]
    for ax, (title, ph), name in zip(axes, cases, names):
        ax.plot([-1.2, 1.2], [0, 0], color="#CCCCCC", lw=1), ax.plot([0, 0], [-1.2, 1.2], color="#CCCCCC", lw=1)
        x, y = np.cos(t), np.cos(t - ph)
        ax.plot(x, y, color=BLUE, lw=2.4)
        if abs(abs(ph) - np.pi / 2) < 0.1:
            k = 20
            arrow_patch(ax, (x[k], y[k]), (x[k + 4], y[k + 4]), ORANGE, 2.4)
        else:
            arrow_patch(ax, (0, 0), (x[0], y[0]), ORANGE, 2.4)
        ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), aspect="equal", title=title), ax.axis("off")
        ax.text(0, -1.35, name, ha="center", va="top", fontsize=11, color=GREY)
    return fig


def change_of_basis():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.8))
    state = np.radians(25)
    c, s = np.cos(state), np.sin(state)
    for ax, angle, names, title in zip(axes, [0, 45], [("|0⟩", "|1⟩"), ("|+⟩", "|−⟩")], ["Question: 0 or 1?", "Question: + or −?"]):
        a = np.radians(angle)
        e1 = np.array([np.cos(a), np.sin(a)])
        e2 = np.array([-np.sin(a), np.cos(a)]) if angle == 0 else np.array([np.sin(a), -np.cos(a)])
        v = np.array([c, s])
        for e, name in zip([e1, e2], names):
            arrow_patch(ax, (0, 0), tuple(e), GREY, 1.6)
            ax.text(*(e * 1.1), name, ha="center", va="center")
            p = e * (v @ e)
            ax.plot([0, p[0]], [0, p[1]], color=ORANGE, lw=5, solid_capstyle="butt")
            ax.plot([v[0], p[0]], [v[1], p[1]], ":", color=GREY, lw=1.3)
        arrow_patch(ax, (0, 0), (c, s), BLUE, 2.6)
        ax.text(c + 0.04, s + 0.02, "|ψ⟩", color=BLUE)
        p1, p2 = (v @ e1) ** 2, (v @ e2) ** 2
        ax.set(xlim=(-0.25, 1.3), ylim=(-0.95 if angle else -0.25, 1.2), aspect="equal")
        ax.set_title(f"{title}\n{names[0]}: {p1:.0%}   {names[1]}: {p2:.0%}"), ax.axis("off")
    return fig


def bloch_axes(ax, labels=True):
    t = np.linspace(0, 2 * np.pi, 100)
    px = lambda p: (p[1] - 0.38 * p[0], p[2] - 0.30 * p[0])      # simple oblique view: x towards the viewer
    ax.add_patch(Circle((0, 0), 1, fc="#F7F9FC", ec=GREY, lw=1.3))
    eq = np.array([px((np.cos(a), np.sin(a), 0)) for a in t])
    ax.plot(eq[:, 0], eq[:, 1], color="#AAAAAA", lw=1, ls="--")
    for v in [(1.25, 0, 0), (0, 1.2, 0), (0, 0, 1.2)]:
        arrow_patch(ax, (0, 0), px(v), GREY, 1.1)
    if labels:
        for p, name, ha, va in [((0, 0, 1.24), "|0⟩  (z)", "center", "bottom"), ((0, 0, -1.06), "|1⟩", "center", "top"), ((1.3, 0, 0), "|+⟩  (x)", "center", "top"), ((0, 1.24, 0), "|+i⟩  (y)", "left", "center")]:
            ax.text(*px(p), name, ha=ha, va=va)
    ax.set(xlim=(-1.5, 1.9), ylim=(-1.3, 1.5), aspect="equal"), ax.axis("off")
    return px


def bloch_sphere():
    fig, ax = plt.subplots(figsize=(5, 4.3))
    px = bloch_axes(ax)
    th, ph = np.radians(50), np.radians(60)
    v = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
    arrow_patch(ax, (0, 0), px(v), BLUE, 2.8)
    ax.text(px(v)[0] + 0.05, px(v)[1] + 0.03, "|ψ⟩", color=BLUE)
    foot = px((v[0], v[1], 0))
    ax.plot([0, foot[0]], [0, foot[1]], ":", color=GREY), ax.plot([foot[0], px(v)[0]], [foot[1], px(v)[1]], ":", color=GREY)
    a = np.linspace(0, th, 30)
    pts = np.array([px((0.4 * np.sin(u) * np.cos(ph), 0.4 * np.sin(u) * np.sin(ph), 0.4 * np.cos(u))) for u in a])
    ax.plot(pts[:, 0], pts[:, 1], color=ORANGE, lw=2), ax.text(0.10, 0.44, "θ", color=ORANGE, fontsize=14)
    b = np.linspace(0, ph, 30)
    pts = np.array([px((0.5 * np.cos(u), 0.5 * np.sin(u), 0)) for u in b])
    ax.plot(pts[:, 0], pts[:, 1], color=ORANGE, lw=2), ax.text(0.02, -0.33, "φ", color=ORANGE, fontsize=14)
    return fig


def rotations():
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.2))
    starts = [(0, 0, 1), (0, 0, 1), (1, 0, 0)]
    for ax, axis, start, title in zip(axes, "xyz", starts, ["Rx(90°) on |0⟩", "Ry(90°) on |0⟩", "Rz(90°) on |+⟩"]):
        px = bloch_axes(ax, labels=False)
        u = np.linspace(0, np.pi / 2, 40)
        c, s = np.cos(u), np.sin(u)
        x, y, z = start
        path = {"x": [x + 0 * u, y * c - z * s, y * s + z * c], "y": [x * c + z * s, y + 0 * u, -x * s + z * c], "z": [x * c - y * s, x * s + y * c, z + 0 * u]}[axis]
        pts = np.array([px(p) for p in np.array(path).T])
        ax.plot(pts[:, 0], pts[:, 1], color=ORANGE, lw=2.5)
        arrow_patch(ax, (0, 0), tuple(pts[0]), "#8FB0D8", 2.2), arrow_patch(ax, (0, 0), tuple(pts[-1]), BLUE, 2.8)
        for p, n in [((0, 0, 1.3), "z"), ((1.45, 0, 0), "x"), ((0, 1.32, 0), "y")]:
            ax.text(*px(p), n, ha="center", va="center", color=GREY)
        ax.set_title(title)
    return fig


save_all(__file__, [two_paths, complex_plane, polarizations, change_of_basis, bloch_sphere, rotations])
