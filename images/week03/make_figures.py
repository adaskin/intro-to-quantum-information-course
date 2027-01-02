"""Draws the figures of week 3. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *
from scipy.optimize import minimize


def rot(axis, t):
    c, s = np.cos(t), np.sin(t)
    return {"x": np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), "y": np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]), "z": np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[axis]


def model(x, weights):
    """Height of the Bloch point after one or more blocks RY(x), RZ, RY, RX."""
    out = []
    for xi in x:
        p = np.array([0, 0, 1.0])
        for w in weights.reshape(-1, 3):
            p = rot("x", w[2]) @ rot("y", w[1]) @ rot("z", w[0]) @ rot("y", xi) @ p
        out.append(p[2])
    return np.array(out)


def fit(target, blocks, seed=0):
    x = np.linspace(-np.pi, np.pi, 40)
    best = min((minimize(lambda w: np.mean((model(x, w) - target(x)) ** 2), np.random.default_rng(seed + k).uniform(-1, 1, 3 * blocks)) for k in range(6)), key=lambda r: r.fun)
    return best.x, best.fun


def model_circuit():
    return circuit(["|0⟩"], [("$R_y(x)$", 0), ("|", "data | weights"), ("$R_z(w_1)$", 0), ("$R_y(w_2)$", 0), ("$R_x(w_3)$", 0), ("m", 0)], end_labels=["⟨Z⟩"])


def two_encodings():
    block = [("$R_y(x)$", 0), ("$R(w_1, w_2, w_3)$", 0)]
    return circuit(["|0⟩"], block + [("$R_y(x)$", 0), ("$R(w_4, w_5, w_6)$", 0), ("m", 0)], end_labels=["⟨Z⟩"])


def averages():
    rng = np.random.default_rng(3)
    z = np.cos(np.radians(60))
    fig, ax = plt.subplots(figsize=(6.4, 3.3), layout="constrained")
    for shots, c, y in [(10, "#9DB8DA", 0), (100, "#5D8AC4", 1), (1000, BLUE, 2)]:
        means = 2 * rng.binomial(shots, (1 + z) / 2, 60) / shots - 1
        ax.scatter(means, y + rng.uniform(-0.25, 0.25, 60), s=18, color=c)
    ax.axvline(z, color=ORANGE, lw=2)
    ax.text(z + 0.02, 2.55, "⟨Z⟩ = 0.5", color=ORANGE)
    ax.set(yticks=[0, 1, 2], yticklabels=["10 shots", "100 shots", "1000 shots"], ylim=(-0.5, 2.9), xlabel="Average of the results (each point is one experiment)", xlim=(-0.45, 1.1))
    return fig


def height_of_a_point():
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.7))
    t = np.linspace(0, 2 * np.pi, 200)
    for ax, w, title in zip(axes, [0, -np.pi / 2], ["Read the height: cos(x)", "Turn by −90° first: sin(x)"]):
        ax.plot(np.cos(t), np.sin(t), color="#BBBBBB", lw=1.2)
        arrow_patch(ax, (0, -1.15), (0, 1.3), GREY, 1.1), arrow_patch(ax, (-1.15, 0), (1.3, 0), GREY, 1.1)
        ax.text(0.05, 1.24, "z", color=GREY), ax.text(1.26, 0.06, "x axis", color=GREY)
        x = np.radians(50)
        p0, p = (np.sin(x), np.cos(x)), (np.sin(x + w), np.cos(x + w))
        if w:
            arrow_patch(ax, (0, 0), p0, "#9DB8DA", 2.2)
        arrow_patch(ax, (0, 0), p, BLUE, 2.8)
        ax.plot([p[0], 0], [p[1], p[1]], ":", color=GREY)
        ax.plot([0, 0], [0, p[1]], color=ORANGE, lw=5, solid_capstyle="butt")
        ax.set(xlim=(-1.35, 1.7), ylim=(-1.25, 1.45), aspect="equal", title=title), ax.axis("off")
    return fig


def fits():
    x = np.linspace(-np.pi, np.pi, 200)
    data = np.linspace(-np.pi, np.pi, 40)
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True, layout="constrained")
    for ax, target, blocks, title in zip(axes, [np.sin, lambda v: np.cos(2 * v), lambda v: np.cos(2 * v)], [1, 1, 2], ["sin(x), data used once", "cos(2x), data used once", "cos(2x), data used twice"]):
        w, loss = fit(target, blocks)
        ax.plot(data, target(data), "o", color="#9DB8DA", ms=5, label="data")
        ax.plot(x, model(x, w), color=ORANGE, lw=2.4, label="trained model")
        ax.set(title=f"{title}\nmean squared error {abs(loss):.2f}", xlabel="x", xticks=[-np.pi, 0, np.pi], xticklabels=["−π", "0", "π"], ylim=(-1.15, 1.15))
    axes[0].legend(loc="upper left", fontsize=9), axes[0].set_ylabel("y")
    return fig


save_all(__file__, [model_circuit, two_encodings, averages, height_of_a_point, fits])
