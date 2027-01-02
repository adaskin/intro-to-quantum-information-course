# **Lecture 11a: Noise and Error Correction**

*Many bad qubits can make one good qubit*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Topic | The math we need |
| --- | --- | --- |
| 1 | Noise and error correction | probabilities, parity |
| 2 | Lattices and learning with errors ([Lecture 11b](11b-post-quantum-cryptography.md)) | vectors, least squares |
| 3 | The new standards and how to change | reading a table with care |

**Last week:** Shor needs about $10^{10}$ gates to break RSA-2048.

**Two questions today:** can a quantum computer run so many gates? And what do we use in place of RSA?

---

# Part 1 – Noise and error correction

---

## **What goes wrong?**

Heat, stray fields and imperfect pulses change a qubit a little, all the time.

| Error | Effect on $\alpha\vert0\rangle+\beta\vert1\rangle$ | Gate |
| --- | --- | --- |
| Bit flip | $\alpha\vert1\rangle+\beta\vert0\rangle$ | $X$ |
| Phase flip | $\alpha\vert0\rangle-\beta\vert1\rangle$ | $Z$ |
| Both | $\alpha\vert1\rangle-\beta\vert0\rangle$ | $XZ$ |
| Measurement error | we read 0 but it was 1 | |

Good machines of today: about one error in 1000 two-qubit gates. Your laptop: one error in far more than $10^{15}$ operations.

---

## **Why long circuits fail**

If each gate works with probability $1-p$, then $n$ gates all work with probability

```math
(1-p)^n \approx e^{-pn}
```

![Chance that no error happens](images/week11/decay.png)

With $p = 0.1\%$ we can run about 1000 gates. Shor needs ten billion.

---

## **The classical answer: repeat**

Send every bit three times and take the **majority**:

```math
0 \;\to\; 000 \;\xrightarrow{\text{one error}}\; 010 \;\xrightarrow{\text{majority}}\; 0
```

It fails only if two or three bits flip:

```math
p_{\text{new}} = 3p^2(1-p) + p^3
```

**By hand:** $p = 0.1$ gives $3\cdot0.01\cdot0.9 + 0.001 = 0.028$. Better!

---

## **More copies, if the copies are good enough**

![Error after the majority vote](images/week11/repetition.png)

- Left of the middle: more copies make the error **smaller**.
- Right of the middle: more copies make it **worse**.

There is a **threshold**. Here it is 50%. Quantum codes have one too, but it is much lower.

---

## **Three problems with qubits**

1. **We cannot copy** an unknown qubit (no-cloning, week 5).
2. **We cannot look:** a measurement destroys the superposition.
3. **Errors are continuous:** a qubit can turn by 0.01 degrees. Which correction do we need?

So for some time it was not clear that quantum error correction is possible at all. In 1995 and 1996 Shor and Steane found the way out.

---

## **Problem 1: spread, do not copy**

![Encoding one qubit into three](images/week11/encode.png)

```math
\alpha|0\rangle + \beta|1\rangle \;\to\; \alpha|000\rangle + \beta|111\rangle
```

This is **not** three copies. Three copies would be $(\alpha|0\rangle+\beta|1\rangle)^{\otimes3}$. It is one qubit, spread over three entangled qubits.

---

## **Problem 2: ask only about differences**

![Two extra qubits check the parities](images/week11/syndrome-circuit.png)

We do not ask "are you 0 or 1?". We ask **"are you two different?"** For $|000\rangle$ and $|111\rangle$ the answer is the same. So we learn nothing about $\alpha$ and $\beta$, and nothing is destroyed.

---

## **The answers tell us where**

| 1 and 2 differ | 2 and 3 differ | Error | Repair |
| --- | --- | --- | --- |
| 0 | 0 | none | nothing |
| 1 | 0 | qubit 1 | $X$ on 1 |
| 1 | 1 | qubit 2 | $X$ on 2 |
| 0 | 1 | qubit 3 | $X$ on 3 |

The two bits are called the **syndrome**, like the symptoms of an illness.

**Check yourself:** qubits 1 and 2 both flip. What is the syndrome, and what does the repair do?

---

## **Problem 3: looking makes the error a full one**

Qubit 2 turns by a small angle: $R_x(0.4)$. Then we measure the two check qubits:

```text
checks 00: probability 0.961
checks 01: probability 0.000
checks 10: probability 0.000
checks 11: probability 0.039
```

- With 96%: the syndrome is 00, and the small error is **gone**.
- With 4%: the syndrome is 11, and now it is a **full** flip, which we repair.

**The measurement turns a continuous error into "nothing" or "a flip".** So it is enough to repair $X$ and $Z$.

---

## **The code in PennyLane**

```python
    first, second = qml.measure(3), qml.measure(4)
    qml.cond(first & ~second, qml.X)(wires=0)
    qml.cond(first & second, qml.X)(wires=1)
```

```text
no error      <Z> after the repair: 0.5403   (sent: 0.5403)
X on qubit 1  <Z> after the repair: 0.5403   (sent: 0.5403)
X on qubit 2  <Z> after the repair: 0.5403   (sent: 0.5403)
```

Full code: [examples/11/repetition-code.ipynb](examples/11/repetition-code.ipynb)

---

## **And the phase flips?**

$Z$ changes $|{+}\rangle$ to $|{-}\rangle$. In the $|{\pm}\rangle$ basis, a phase flip **is** a bit flip. So the same code works with three $H$ gates:

```math
\alpha|{+}{+}{+}\rangle + \beta|{-}{-}{-}\rangle
```

- This code repairs $Z$, but not $X$.
- **Shor's code** (1995) puts one code inside the other: $3\times3 = 9$ qubits repair any error on one qubit.

---

## **The surface code**

![Two sizes of the surface code](images/week11/surface-code.png)

- **Black dots:** the qubits that hold the data.
- **Coloured areas:** checks. Yellow and blue check the two kinds of errors. Each one asks its neighbours: "is your parity even?"
- Every check needs only neighbours on a flat chip. This is why it is popular.
- The **distance** $d$ is the width. The code repairs any $\frac{d-1}{2}$ errors.

---

## **The threshold**

![Error of the logical qubit](images/week11/threshold.png)

A simple model for the surface code:

```math
p_{\text{logical}} \approx 0.1\left(\frac{p}{1\%}\right)^{(d+1)/2}
```

Below the threshold, each step from $d$ to $d+2$ divides the error by a fixed number.

---

## **How many qubits for Shor?**

**By hand** with our model. The gates have $p = 0.1\%$, and we want $p_{\text{logical}} = 10^{-12}$:

```math
0.1\cdot\left(\tfrac{1}{10}\right)^{(d+1)/2} = 10^{-12} \;\Rightarrow\; \frac{d+1}{2} = 11 \;\Rightarrow\; d = 21
```

One logical qubit then needs $d^2 + (d^2-1) = 881$ physical qubits.

With about 1400 logical qubits: $1400\cdot881 \approx$ **1.2 million**. This is near the published estimate of [less than one million](https://arxiv.org/abs/2505.15917), which uses a better way to store the qubits that wait.

---

## **Where are we?**

| Year | Machine | Result |
| --- | --- | --- |
| [2024](https://arxiv.org/abs/2408.13687) | superconducting chip, 101 qubits, $d=7$ | each step in $d$ divides the error by 2.14 |
| [2026](https://arxiv.org/abs/2610.24077) | trapped ions, colour code, $d=3,5,7$ | each step in $d$ divides the error by about 12 |

- In the first experiment the logical qubit lived 2.4 times longer than its best physical qubit. So error correction **works**.
- Both are one or a few logical qubits. Breaking RSA needs more than a thousand, and billions of steps.

These numbers change every few months. Check them before you quote them.

---

## **Not every gate is easy**

Inside a code, some gates are cheap: $H$, $S$, CNOT. Circuits with only these gates (**Clifford** gates) can also be simulated fast on a laptop.

For a real speedup we need one more gate, for example $T$ (week 2). In the surface code, a good $T$ gate is expensive: the machine prepares special states for it, the **magic states**.

So the cost of an algorithm is often given as **the number of $T$ or Toffoli gates**.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Noise | long circuits fail like $e^{-pn}$ |
| Encoding | $\alpha\vert000\rangle+\beta\vert111\rangle$, entangled, not copied |
| Syndrome | ask about differences, not about values |
| Small errors | the checks turn them into full flips |
| Threshold | below about 1%, a larger code is better |
| Price | hundreds of physical qubits for one good one |

---

## **Exercises**

1. Compute $p_{\text{new}}$ for three copies with $p = 0.01$ and $p=0.5$.
2. Five copies: how many flips can the majority vote repair? Write the formula for the error.
3. Show that $|000\rangle$ and $|111\rangle$ give the same syndrome when qubit 3 flips.
4. What does the bit-flip code do with a $Z$ error on qubit 1? Compute the state.
5. Use the model of the surface code. The gates have $p = 0.2\%$. Which $d$ gives $10^{-9}$?
6. Why does it not help to use a larger code if $p = 3\%$?
7. **Code:** change the notebook so that it repairs phase flips.

---

## **Reading**

- Nielsen and Chuang, sections 10.1 and 10.2 (the three-qubit codes and Shor's code)
- Google Quantum AI, [Quantum error correction below the surface code threshold](https://arxiv.org/abs/2408.13687) (the figures)

**Next part:** [Lecture 11b, post-quantum cryptography](11b-post-quantum-cryptography.md)
