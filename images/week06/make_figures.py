"""Draws the figures of week 6. Run: python make_figures.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from drawing import *


def toffoli():
    return circuit(["a", "b", "c"], [("cx", [0, 1], 2)], end_labels=["a", "b", "c ⊕ ab"])


def oracle():
    return circuit(["|x⟩", "|y⟩"], [("  $U_f$  ", [0, 1])], end_labels=["|x⟩", "|y ⊕ f(x)⟩"])


def kickback():
    return circuit(["a|0⟩+b|1⟩", "|v⟩"], [("ctrl", 0, 1, "U")], end_labels=["a|0⟩ + λb|1⟩", "|v⟩"])


def deutsch_circuit():
    return circuit(["|0⟩", "|−⟩"], [("H", 0), ("  $U_f$  ", [0, 1]), ("H", 0), ("m", 0)], end_labels=["f(0) ⊕ f(1)", "|−⟩"])


def interferometer():
    """The Deutsch circuit for one qubit: H, a phase, H."""
    return circuit(["|0⟩"], [("H", 0), ("$(-1)^{f(x)}$", 0), ("H", 0), ("m", 0)], end_labels=["0 or 1"])


def deutsch_jozsa_circuit():
    return circuit(["|0⟩", "|0⟩", "|0⟩", "|−⟩"],
                   [[("H", 0), ("H", 1), ("H", 2)], ("  $U_f$  ", [0, 1, 2, 3]), [("H", 0), ("H", 1), ("H", 2)], [("m", 0), ("m", 1), ("m", 2)]])


def bernstein_vazirani_circuit():
    return circuit(["|0⟩", "|0⟩", "|0⟩", "|−⟩"],
                   [[("H", 0), ("H", 1), ("H", 2)], ("|", ""), ("cx", 0, 3), ("cx", 2, 3), ("|", "oracle for s = 101      "), [("H", 0), ("H", 1), ("H", 2)], [("m", 0), ("m", 1), ("m", 2)]],
                   end_labels=["1", "0", "1", ""])


LABELS = [f"{k:03b}" for k in range(8)]
H1 = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
H3 = np.kron(np.kron(H1, H1), H1)
START = np.eye(8)[0]


def run(f):
    even = H3 @ START
    signs = even * [(-1) ** f(x) for x in range(8)]
    return [START, even, signs, H3 @ signs]


def dj_constant():
    return amplitude_panels(run(lambda x: 1), ["start", "after H", "after the oracle", "after H again"], LABELS)


def dj_balanced():
    return amplitude_panels(run(lambda x: [0, 1, 1, 0, 1, 0, 0, 1][x]), ["start", "after H", "after the oracle", "after H again"], LABELS)


def bv_steps():
    return amplitude_panels(run(lambda x: bin(x & 0b101).count("1") % 2), ["start", "after H", "after the oracle", "after H again"], LABELS, mark=(5,))


save_all(__file__, [toffoli, oracle, kickback, deutsch_circuit, interferometer, deutsch_jozsa_circuit, bernstein_vazirani_circuit, dj_constant, dj_balanced, bv_steps])
