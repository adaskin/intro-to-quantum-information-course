# **Lecture 7b: The Quantum Fourier Transform**

*The Fourier transform as a small circuit*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 2 – From a matrix to a circuit

---

## **The same matrix, as a gate**

On $n$ qubits there are $N = 2^n$ basis states $|0\rangle, |1\rangle, \ldots, |N-1\rangle$ (numbers in binary). The **quantum Fourier transform** is

```math
\text{QFT}\,|x\rangle = \frac{1}{\sqrt N}\sum_{k=0}^{N-1} e^{2\pi i\,xk/N}\,|k\rangle
```

- It is the DFT matrix divided by $\sqrt N$.
- Physicists turn the clock hand **forward** (plus sign) in the QFT. The inverse QFT has the minus sign. The peaks are the same.
- For one qubit ($N=2$): $\text{QFT} = H$.

---

## **A number becomes a wave**

```text
phases of QFT|1> in degrees: [  0  45  90 135 180 225 270 315]
phases of QFT|3> in degrees: [  0 135 270  45 180 315  90 225]
```

- All eight results have the same probability, 1/8.
- The number $x$ is now the **speed of the clock hand**: $|1\rangle$ turns by 45° per step, $|3\rangle$ by 135°.

Compare with week 6: $H^{\otimes n}$ turns a string into a pattern of signs. The QFT turns a number into a pattern of angles.

---

## **The output is a product!**

Two qubits, $N=4$. Write $k$ in binary, $k = 2k_1 + k_2$, and split the exponent:

```math
e^{2\pi i\,xk/4} = e^{2\pi i\,x k_1/2}\;\cdot\; e^{2\pi i\,x k_2/4}
```

One factor belongs to $k_1$ and one to $k_2$, so the sum splits into two separate qubits:

```math
\text{QFT}|x\rangle = \frac{|0\rangle + e^{2\pi i\,x/2}|1\rangle}{\sqrt2}\;\otimes\;\frac{|0\rangle + e^{2\pi i\,x/4}|1\rangle}{\sqrt2}
```

**No entanglement.** Each qubit is a clock hand on the equator, and each one turns half as fast as the one before.

---

## **Recap: binary fractions**

| Decimal | Binary | |
| --- | --- | --- |
| 0.5 | 0.1 | $\frac12$ |
| 0.25 | 0.01 | $\frac14$ |
| 0.75 | 0.11 | $\frac12+\frac14$ |
| 0.625 | 0.101 | $\frac12+\frac18$ |

Dividing by 2 moves the point one place to the left. With $x = x_1x_2$ in binary:

```math
\frac{x}{4} = 0.x_1x_2, \qquad \frac x2 = x_1.x_2
```

Whole turns do not matter on the circle: $e^{2\pi i\,x_1.x_2} = e^{2\pi i\,0.x_2}$.

---

## **What we have to build**

```math
\text{QFT}|x_1x_2\rangle = \frac{|0\rangle + e^{2\pi i\,0.x_2}|1\rangle}{\sqrt2}\;\otimes\;\frac{|0\rangle + e^{2\pi i\,0.x_1x_2}|1\rangle}{\sqrt2}
```

- The phase $0.x_2$ means: no turn if $x_2=0$, half a turn if $x_2=1$. This is exactly $H|x_2\rangle$.
- The phase $0.x_1x_2$: half a turn from $x_1$ (again $H$), **plus** a quarter turn if $x_2=1$.

"Plus a quarter turn if $x_2 = 1$" is a **controlled phase gate**.

---

## **The phase gates**

```math
R_m = \begin{bmatrix} 1 & 0 \\ 
0 & e^{2\pi i/2^m} \end{bmatrix}
```

| Gate | Turn | Other name |
| --- | --- | --- |
| $R_1$ | 180° | $Z$ |
| $R_2$ | 90° | $S$ |
| $R_3$ | 45° | $T$ |

The controlled $R_m$ adds this turn only if both qubits are 1.

---

## **The circuit for three qubits**

![The QFT circuit for three qubits](images/week07/qft-circuit.png)

- First wire: $H$ gives $0.x_1$, then $R_2$ and $R_3$ make it $0.x_1x_2x_3$.
- Second wire: $0.x_2x_3$. Third wire: $0.x_3$.
- The qubits come out in **reverse order**. Swap them, or just read them from bottom to top.

**Check yourself:** follow the input $|101\rangle$. What angle does each qubit have at the end?

---

## **How many gates?**

$n$ Hadamards and $n(n-1)/2$ controlled phases:

```math
n + \frac{n(n-1)}{2} = \frac{n(n+1)}{2}
```

![Number of operations for the FFT and the QFT](images/week07/gate-count.png)

For 40 qubits: 820 gates. The FFT needs about $4\cdot10^{13}$ steps for a signal of the same length.

---

## **So is it a faster FFT? No.**

- The FFT gives you **all** numbers $X_k$ on paper. The QFT puts them into amplitudes, and a measurement gives you **one** $k$.
- You also need the signal as a quantum state at the start. Loading $N$ numbers from a file takes $N$ steps.

The QFT is useful when

1. the state comes from a quantum computation, and
2. we only want to know **where the peaks are**.

Finding a period fits both.

---

## **The circuit in PennyLane**

```python
    for i in range(n):
        qml.Hadamard(i)
        for j in range(i + 1, n):
            angle = 2 * np.pi / 2 ** (j - i + 1)
            qml.ctrl(qml.PhaseShift(angle, wires=i), control=j)
```

```text
n = 2: circuit = formula: True, gates: 3 + 1 swaps
n = 3: circuit = formula: True, gates: 6 + 1 swaps
n = 5: circuit = formula: True, gates: 15 + 2 swaps
```

PennyLane also has it ready: `qml.QFT(wires=range(n))`. Full code: [examples/07/qft.ipynb](examples/07/qft.ipynb)

---

# Part 3 – Reading a hidden period

---

## **A state with a hidden period**

In week 10 the computer will give us states like this:

```math
\frac{|s\rangle + |s+r\rangle + |s+2r\rangle + \cdots}{\sqrt{\text{number of terms}}}
```

- We want the period $r$.
- The start $s$ is **random**, a new one in every run.

**First idea:** measure. We get $s + jr$ with random $s$ and random $j$: a random number. Running again does not help, because $s$ changes.

---

## **With the QFT**

![Before and after the QFT](images/week07/period-state.png)

The shift $s$ becomes a phase, and the probabilities do not see it. **Every run gives a number near a multiple of $N/r$.**

---

## **Twelve runs**

Period $r=5$, $N=64$, so $N/r = 12.8$:

```text
without the QFT: [3, 8, 8, 13, 18, 18, 18, 38, 38, 43, 48, 53]
with the QFT:    [0, 13, 13, 25, 25, 26, 38, 38, 38, 39, 51, 51]
```

(Here all runs start at $s=3$. With a random $s$ the first line has no pattern at all. The second line does not change.)

---

## **From a peak to the period**

We read $k = 38$ with $N = 64$. We know that $k \approx j\cdot N/r$ with an unknown whole number $j$:

```math
\frac{k}{N} = \frac{38}{64} = 0.594 \approx \frac{j}{r}
```

Which fraction with a **small denominator** is close to 0.594?

- $1/2 = 0.5$, $\;2/3 = 0.667$, $\;3/4 = 0.75$: no.
- $3/5 = 0.6$: yes! So $r = 5$.

In week 10 we do this step with **continued fractions**.

---

## **More qubits, sharper peaks**

The peak sits at the whole number nearest to $j\,N/r$. So we know $j/r$ with an error of about $1/N$.

- Small $N$: many fractions fit.
- Large $N$: only one fraction with a small denominator fits.

**Rule:** take $N$ larger than $r_{\max}^2$, where $r_{\max}$ is the largest period that is possible. That means twice as many qubits as the period has bits.

---

## **Back to week 3: the AI model is a Fourier series**

In week 3, a model that uses the data $L$ times could learn $\cos(kx)$ only for $k \le L$. Now we can see why.

- Each data gate $R_y(x)$ has the eigenvalues $e^{\pm ix/2}$: two clock hands.
- $L$ gates multiply $L$ such phases. In the expectation value, pairs of them combine to $e^{ikx}$ with $|k|\le L$.

```math
f(x) = \sum_{k=-L}^{L} c_k\,e^{ikx}
```

The weights choose the numbers $c_k$. The data gates choose **which $k$ exist**.

---

## **Check with a DFT**

Random weights, 16 points, and a DFT of the output:

```text
1 data layer(s), strength of the frequencies 0 to 5: [0.56 0.14 0.   0.   0.   0.  ]
2 data layer(s), strength of the frequencies 0 to 5: [0.18 0.45 0.15 0.   0.   0.  ]
3 data layer(s), strength of the frequencies 0 to 5: [0.19 0.12 0.16 0.32 0.   0.  ]
```

One data layer: nothing above frequency 1. Two layers: nothing above 2. Three: nothing above 3.

*For the AI students:* this is the "inductive bias" of the model. You can choose it, but you cannot train your way out of it.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| QFT | $\vert x\rangle \to$ a wave whose speed is $x$ |
| Product form | qubit by qubit, with the phases $0.x_n$, $0.x_{n-1}x_n$, … |
| Cost | $n(n+1)/2$ gates for $2^n$ amplitudes |
| Limit | we read one $k$, not the whole spectrum |
| Hidden period | peaks near the multiples of $N/r$, for any start |

---

## **Exercises**

1. Write the $4\times4$ QFT matrix and check that the second column has length 1.
2. Follow $|10\rangle$ through the two-qubit circuit ($H$, controlled $R_2$, $H$, swap). Which column of the $4\times4$ matrix should you get? Compare.
3. Write 0.375 and 0.8125 as binary fractions. What angle does $e^{2\pi i\,0.011}$ have?
4. We read $k=85$ with $N=256$. Which periods below 16 fit?
5. Why is the inverse QFT easy to build when you have the QFT circuit?
6. Show with the product form that $\text{QFT}|0\ldots0\rangle = H^{\otimes n}|0\ldots0\rangle$.
7. **Code:** remove all controlled phases with an angle below 5° from an 8-qubit QFT. Compare the result with the exact one. Why is this good news for real devices?

---

## **AI Tool Demo**

Ask an AI tool: *"Can a quantum computer speed up the FFT of my audio file?"*

The correct answer is no, for two reasons of this lecture (loading and reading). Does the tool name both? If it says yes, give it the slide "So is it a faster FFT?" and ask again.

---

## **Reading**

- Nielsen and Chuang, section 5.1 (the quantum Fourier transform)
- [Effect of data encoding on the expressive power of variational quantum machine learning models](https://arxiv.org/abs/2008.08605), for the Fourier series of week 3

**Next week:** [midterm review](08-midterm-review.md). **After the midterm:** [phase estimation](09a-phase-estimation.md).
