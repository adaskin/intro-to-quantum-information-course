"""Draws the figures of week 13. Run: python make_figures.py   (needs scikit-learn for the data)"""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *

EDGES = [(0, 1), (0, 4), (0, 5), (1, 5), (2, 3), (2, 4), (2, 5), (3, 4), (4, 5)]
BITS = np.array(list(itertools.product([0, 1], repeat=6)))
CUT = np.array([sum(b[i] != b[j] for i, j in EDGES) for b in BITS])


def loop():
    """The variational loop."""
    fig, ax = plt.subplots(figsize=(8.6, 2.7))
    for x, w, top, low, c in [(0, 2.9, "quantum computer", "runs the circuit U(θ)", YELLOW), (5.6, 2.9, "normal computer", "chooses better angles", PALE)]:
        ax.add_patch(Rectangle((x, 0.3), w, 1.3, fc=c, ec=ORANGE if c == YELLOW else BLUE, lw=1.7))
        ax.text(x + w / 2, 1.12, top, ha="center", va="center", fontsize=14), ax.text(x + w / 2, 0.68, low, ha="center", va="center", fontsize=11, color=GREY)
    arrow_patch(ax, (3.0, 1.35), (5.5, 1.35), "black", 1.8), ax.text(4.25, 1.5, "measured mean ⟨H⟩", ha="center")
    arrow_patch(ax, (5.5, 0.55), (3.0, 0.55), "black", 1.8), ax.text(4.25, 0.2, "new angles θ", ha="center")
    ax.set(xlim=(-0.1, 8.6), ylim=(0, 1.9)), ax.axis("off")
    return fig


def energy():
    """<H> for H = Z + 0.5 X and the state RY(theta)|0>."""
    t = np.linspace(0, 2 * np.pi, 300)
    fig, ax = plt.subplots(figsize=(6.8, 3.1), layout="constrained")
    ax.plot(t, np.cos(t) + 0.5 * np.sin(t), color=BLUE, lw=2.5)
    low = np.sqrt(1.25)
    for v, name in [(low, "largest eigenvalue 1.118"), (-low, "smallest eigenvalue −1.118")]:
        ax.axhline(v, color=GREY, ls="--", lw=1.2), ax.text(0.05 if v < 0 else 2.2, v + 0.07, name, color=GREY)
    ax.plot(np.pi + np.arctan(0.5), -low, "o", color=ORANGE, ms=9)
    ax.set(xlabel="angle θ", ylabel="energy ⟨H⟩", ylim=(-1.35, 1.45), xlim=(0, 2 * np.pi))
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi], ["0", "π/2", "π", "3π/2", "2π"])
    return fig


def maxcut():
    """The graph, a random split and the best split."""
    pos = [(np.cos(a), np.sin(a)) for a in np.pi / 2 - np.arange(6) * np.pi / 3]
    best = BITS[np.argmax(CUT)]
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.5))
    for ax, bits in zip(axes, [np.array([0, 0, 0, 1, 1, 1]), best]):
        for i, j in EDGES:
            on = bits[i] != bits[j]
            ax.plot(*zip(pos[i], pos[j]), color=ORANGE if on else "#BBBBBB", lw=3 if on else 1.8, zorder=1)
        for k, (x, y) in enumerate(pos):
            ax.plot(x, y, "o" if bits[k] else "s", ms=25, color=YELLOW if bits[k] else "#9DB9DA", mec="black", zorder=2)
            ax.text(x, y, str(k), ha="center", va="center", zorder=3)
        ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), aspect="equal"), ax.axis("off")
        ax.set_title(f"{''.join(map(str, bits))}: cut {sum(bits[i] != bits[j] for i, j in EDGES)} of {len(EDGES)}", loc="center")
    return fig


def _qaoa(params):
    state = np.ones(64, dtype=complex) / 8
    for gamma, beta in params:
        state = (state * np.exp(-1j * gamma * CUT)).reshape([2] * 6)
        rx = np.array([[np.cos(beta), -1j * np.sin(beta)], [-1j * np.sin(beta), np.cos(beta)]])
        for q in range(6):
            state = np.moveaxis(np.tensordot(rx, state, axes=(1, q)), 0, q)
        state = state.reshape(64)
    return np.abs(state) ** 2


def landscape():
    """Average cut of one QAOA layer for all pairs of angles."""
    g, b = np.linspace(0, np.pi, 81), np.linspace(0, np.pi / 2, 61)
    Z = np.array([[CUT @ _qaoa([(x, y)]) for x in g] for y in b])
    fig, ax = plt.subplots(figsize=(6.6, 3.3), layout="constrained")
    im = ax.pcolormesh(g, b, Z, cmap="cividis", shading="auto")
    i, j = np.unravel_index(Z.argmax(), Z.shape)
    ax.plot(g[j], b[i], "*", color=ORANGE, ms=16, mec="white")
    ax.set(xlabel="angle γ (cost)", ylabel="angle β (mixer)"), fig.colorbar(im, label="average cut")
    return fig


def qaoa_bars():
    """Probability of every split after QAOA with one and with four layers, and for random guessing."""
    from scipy.optimize import minimize
    rng = np.random.default_rng(0)
    rows = [("random guess", np.ones(64) / 64)]
    for layers in [1, 4]:
        runs = [minimize(lambda p: -CUT @ _qaoa(p.reshape(-1, 2)), rng.uniform(0, 0.8, 2 * layers), method="BFGS") for _ in range(8)]
        rows.append((f"{layers} layer" + "s" * (layers > 1), _qaoa(min(runs, key=lambda r: r.fun).x.reshape(-1, 2))))
    fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharey=True, layout="constrained")
    for ax, (name, p) in zip(axes, rows):
        ax.bar(range(8), [p[CUT == c].sum() for c in range(8)], color=[ORANGE if c == CUT.max() else BLUE for c in range(8)])
        ax.set(title=f"{name}: average {CUT @ p:.1f}", xlabel="size of the cut", xticks=range(8), ylim=(0, 1))
    axes[0].set_ylabel("Probability")
    return fig


def kernel_circuit():
    return circuit(["|0⟩", "|0⟩"], [("U(x)", [0, 1]), ("U(z)†", [0, 1]), [("m", 0), ("m", 1)]], end_labels=["0 ?", "0 ?"])


def moons():
    """Training data and the boundaries of two kernels."""
    from sklearn.datasets import make_moons
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC
    X, y = make_moons(400, noise=0.25, random_state=0)
    X = StandardScaler().fit_transform(X)
    A, a = X[:200], y[:200]

    def states(x):
        """The state of the encoding circuit of the notebook for every row of x."""
        bit = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
        z = 1 - 2 * bit
        phase = -(x @ z.T) / 2 - (x[:, :1] * x[:, 1:]) * z.prod(axis=1) / 2
        psi = (np.exp(1j * phase) / 2).reshape(-1, 2, 2)
        c, s = np.cos(x / 2), np.sin(x / 2)
        ry = np.stack([np.stack([c, -s], -1), np.stack([s, c], -1)], -2)
        return np.einsum("nab,ncd,nbd->nac", ry[:, 0], ry[:, 1], psi).reshape(-1, 4)

    quantum = lambda P, Q: np.abs(states(P).conj() @ states(Q).T) ** 2
    u, v = np.meshgrid(np.linspace(-2.5, 2.5, 120), np.linspace(-2.6, 2.6, 120))
    grid = np.column_stack([u.ravel(), v.ravel()])
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), sharey=True, layout="constrained")
    for ax, k, name in zip(axes, [None, quantum], ["RBF kernel", "quantum kernel"]):
        model = SVC(kernel="rbf" if k is None else k, C=1).fit(A, a)
        Z = model.decision_function(grid).reshape(u.shape)
        ax.contourf(u, v, Z, levels=[-99, 0, 99], colors=["#DCE7F3", "#FDE7C4"])
        ax.plot(*A[a == 0].T, "o", color=BLUE, ms=4, label="class 0"), ax.plot(*A[a == 1].T, "^", color=ORANGE, ms=4, label="class 1")
        ax.set(title=name, xlabel="x₁", xlim=(-2.5, 2.5), ylim=(-2.6, 2.6))
    axes[0].set_ylabel("x₂"), axes[0].legend(loc="lower left")
    return fig


def _gradient_variance(n, samples, rng):
    """Variance of one derivative of <Z0 Z1> over random circuits, by the parameter-shift rule."""
    layers, size = 12 * n, 2**n
    signs = np.array([[1 - 2 * ((k >> (n - 1 - q)) & 1) for k in range(size)] for q in range(n)])
    cz = np.prod([np.where((signs[q] < 0) & (signs[q + 1] < 0), -1, 1) for q in range(n - 1)], axis=0)
    gates, w = rng.integers(0, 3, (layers, n)), rng.uniform(0, 2 * np.pi, (layers, n, samples))
    gates[layers // 2, 0] = 0
    out = []
    for shift in [np.pi / 2, -np.pi / 2]:
        angles = w.copy()
        angles[layers // 2, 0] += shift
        state = np.zeros((samples, size), dtype=complex)
        state[:, 0] = 1
        for layer in range(layers):
            for q in range(n):
                t = angles[layer, q] / 2
                c, s = np.cos(t)[:, None, None], np.sin(t)[:, None, None]
                v = state.reshape(samples, 2**q, 2, -1)
                a, b = v[:, :, 0].copy(), v[:, :, 1].copy()
                kind = gates[layer, q]
                if kind == 0: v[:, :, 0], v[:, :, 1] = c * a - 1j * s * b, c * b - 1j * s * a
                elif kind == 1: v[:, :, 0], v[:, :, 1] = c * a - s * b, c * b + s * a
                else: v[:, :, 0], v[:, :, 1] = (c - 1j * s) * a, (c + 1j * s) * b
            state = state * cz
        out.append((np.abs(state) ** 2) @ (signs[0] * signs[1]))
    return np.var((out[0] - out[1]) / 2)


def plateau():
    rng = np.random.default_rng(0)
    ns = np.arange(2, 11)
    v = [np.mean([_gradient_variance(n, 40, rng) for _ in range(6)]) for n in ns]
    fig, ax = plt.subplots(figsize=(6.6, 3.3), layout="constrained")
    ax.semilogy(ns, v, "o", color=BLUE, ms=8, label="random deep circuits"), ax.semilogy(ns, v[0] * 2.0 ** (2 - ns) , "--", color=GREY, label="half for every new qubit")
    ax.set(xlabel="Number of qubits", ylabel="Variance of the gradient"), ax.legend()
    return fig


save_all(__file__, [loop, energy, maxcut, landscape, qaoa_bars, kernel_circuit, moons, plateau])
