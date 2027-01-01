"""Draws the figures of week 7. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def sound():
    """A mix of two tones and its spectrum."""
    N = 200
    t = np.arange(N) / N
    x = np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 12 * t)
    X = np.abs(np.fft.fft(x)) / N * 2
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 2.7), layout="constrained")
    axes[0].plot(t, x, color=BLUE, lw=2)
    axes[0].set(xlabel="Time (s)", ylabel="Signal", title="what the microphone sees")
    axes[1].bar(np.arange(21), X[:21], color=ORANGE, width=0.7)
    axes[1].set(xlabel="Frequency (waves per second)", ylabel="Strength", title="what the Fourier transform sees", xticks=[0, 5, 10, 12, 15, 20])
    return fig


def roots():
    fig, axes = plt.subplots(1, 2, figsize=(7, 3.2))
    for ax, N in zip(axes, [4, 8]):
        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(np.cos(t), np.sin(t), color="#CCCCCC", lw=1.2)
        for k in range(N):
            a = 2 * np.pi * k / N
            arrow_patch(ax, (0, 0), (np.cos(a), np.sin(a)), ORANGE if k == 1 else BLUE, 1.8)
            ax.text(1.22 * np.cos(a), 1.2 * np.sin(a), f"$\\omega^{{{k}}}$", ha="center", va="center", color=ORANGE if k == 1 else "black")
        ax.set(xlim=(-1.45, 1.45), ylim=(-1.4, 1.4), aspect="equal", title=f"N = {N}"), ax.axis("off")
    return fig


def sum_of_arrows():
    """Arrows for a matching and a wrong frequency, put head to tail."""
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.5), gridspec_kw={"width_ratios": [2.3, 1]})
    for ax, k, title in zip(axes, [0, 1], ["all arrows agree: the sum is N", "arrows turn: the sum is 0"]):
        p = np.array([0.0, 0.0])
        for n in range(8):
            a = 2 * np.pi * k * n / 8
            q = p + [np.cos(a), np.sin(a)]
            arrow_patch(ax, p, q, BLUE, 2)
            p = q
        ax.set_title(title), ax.axis("off"), ax.set_aspect("equal")
        ax.set(**({"xlim": (-0.2, 8.3), "ylim": (-1.2, 1.2)} if k == 0 else {"xlim": (-1.3, 1.8), "ylim": (-0.3, 2.8)}))
    return fig


def periodic():
    """A signal with period 4 and its DFT."""
    N, r = 16, 4
    x = (np.arange(N) % r == 0).astype(float)
    X = np.abs(np.fft.fft(x))
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 2.5), layout="constrained")
    axes[0].bar(range(N), x, color=BLUE), axes[1].bar(range(N), X, color=ORANGE)
    axes[0].set(title="signal: a pulse every r = 4 steps", xlabel="n", xticks=range(0, N, 2), yticks=[0, 1])
    axes[1].set(title="DFT: a peak every N/r = 4 steps", xlabel="k", xticks=range(0, N, 2))
    return fig


def shift():
    """Shifting the signal changes only the phases of the DFT."""
    N, r = 16, 4
    fig, axes = plt.subplots(2, 2, figsize=(8.2, 3.9), layout="constrained")
    for row, s in zip(axes, [0, 3]):
        x = (np.arange(N) % r == s).astype(float) / 2
        row[0].bar(range(N), x**2, color=BLUE), row[1].bar(range(N), np.abs(np.fft.fft(x) / 4) ** 2, color=ORANGE)
        row[0].set(title=f"before the QFT, first pulse at {s}", xticks=range(0, N, 2), ylabel="P"), row[1].set(title="after the QFT", xticks=range(0, N, 2))
    return fig


def qft_circuit():
    return circuit(["$x_1$", "$x_2$", "$x_3$"],
                   [("H", 0), ("ctrl", 1, 0, "$R_2$"), ("ctrl", 2, 0, "$R_3$"), ("H", 1), ("ctrl", 2, 1, "$R_2$"), ("H", 2)],
                   end_labels=["$k_3$", "$k_2$", "$k_1$"])


def period_state():
    """A state with a hidden period: the register after the function register was measured."""
    N, r, s = 64, 5, 3
    state = (np.arange(N) % r == s).astype(float)
    state /= np.linalg.norm(state)
    P = np.abs(np.fft.fft(state) / np.sqrt(N)) ** 2
    fig, axes = plt.subplots(2, 1, figsize=(7.6, 4), layout="constrained")
    axes[0].bar(range(N), state**2, color=BLUE), axes[1].bar(range(N), P, color=ORANGE)
    axes[0].set(title="before the QFT: a pulse every 5 steps, unknown start", ylabel="P", xticks=range(0, N, 8))
    axes[1].set(title="after the QFT: peaks near multiples of 64/5 = 12.8", ylabel="P", xticks=range(0, N, 8), xlabel="measured number")
    for j in range(5):
        axes[1].text(j * 12.8, 0.208, f"{j}·12.8", ha="center", fontsize=10, color=GREY)
    axes[1].set_ylim(0, 0.24)
    return fig


def gate_count():
    n = np.arange(2, 41)
    fig, ax = plt.subplots(figsize=(6, 3.3), layout="constrained")
    ax.semilogy(n, n * 2.0**n, color=GREY, lw=2.5), ax.semilogy(n, n * (n + 1) / 2, color=BLUE, lw=2.5)
    ax.text(40.5, 40 * 2.0**40, "FFT\n$n\\,2^n$", va="center", color=GREY), ax.text(40.5, 820, "QFT\n$n(n+1)/2$", va="center", color=BLUE)
    ax.set(xlabel="Number of qubits n (signal length $N = 2^n$)", ylabel="Operations", xlim=(2, 40))
    return fig


save_all(__file__, [sound, roots, sum_of_arrows, periodic, shift, qft_circuit, period_state, gate_count])
