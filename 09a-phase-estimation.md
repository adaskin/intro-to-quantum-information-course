# **Lecture 9a: Phase Estimation**

*Reading an eigenvalue, digit by digit*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Question | Math we need |
| --- | --- | --- |
| 1 | How do we measure an eigenvalue of a gate? | eigenvalues, binary fractions (again) |
| 2 | How do we read many digits with few runs? | the inverse QFT |
| 3 | What does this have to do with factoring? | modular arithmetic ([Lecture 9b](09b-order-finding.md)) |

---

# Part 1 – Reading one phase

---

## **The problem**

A gate $U$ and one of its eigenvectors $|v\rangle$ are given:

```math
U|v\rangle = e^{2\pi i\varphi}|v\rangle, \qquad 0 \le \varphi < 1
```

$\varphi$ is the part of a full turn: $\varphi = \frac14$ means 90°.

**Find $\varphi$.**

Why is this useful?

- Chemistry: the phase tells the **energy** of a molecule.
- Factoring: the phase tells the **period** of a function (Part 3).

---

## **Recap: why eigenvectors again?**

Most vectors turn when a matrix acts on them. Eigenvectors keep their direction.

| Gate | Eigenvector | Eigenvalue | $\varphi$ |
| --- | --- | --- | --- |
| $Z$ | $\vert 0\rangle$ / $\vert 1\rangle$ | $1$ / $-1$ | $0$ / $\frac12$ |
| $X$ | $\vert{+}\rangle$ / $\vert{-}\rangle$ | $1$ / $-1$ | $0$ / $\frac12$ |
| $S$ | $\vert 0\rangle$ / $\vert 1\rangle$ | $1$ / $i$ | $0$ / $\frac14$ |
| $T$ | $\vert 0\rangle$ / $\vert 1\rangle$ | $1$ / $e^{i45^\circ}$ | $0$ / $\frac18$ |

Applying the gate twice doubles the phase: $U^2|v\rangle = e^{2\pi i\,2\varphi}|v\rangle$. Today we use this all the time.

---

## **Recap: phase kickback**

Put $|v\rangle$ on the target of a controlled $U$. The control gets the phase (week 6):

```math
\frac{|0\rangle+|1\rangle}{\sqrt2}\,|v\rangle \;\to\; \frac{|0\rangle + e^{2\pi i\varphi}|1\rangle}{\sqrt2}\,|v\rangle
```

The control is now a clock hand that points to $\varphi$. The target is not changed, so **we can use it again and again**.

---

## **First try: one control qubit**

![One control qubit](images/week09/one-control.png)

The last $H$ turns the angle into a probability:

```math
P(0) = \cos^2(\pi\varphi)
```

```text
phase 0.25: P(0) = 0.500
phase  0.3: P(0) = 0.345
phase  0.7: P(0) = 0.345
```

---

## **Two problems with the first try**

1. The phases 0.3 and 0.7 give the same probability. We cannot tell them apart.
2. We read a **probability**, so we need many runs. The error is about $1/\sqrt{\text{runs}}$ (week 1). One more decimal digit needs **100 times** more runs.

We want each run to give us digits, not only one vote.

---

## **Recap: binary fractions**

With three binary digits:

```math
\varphi = 0.\varphi_1\varphi_2\varphi_3 = \frac{\varphi_1}{2} + \frac{\varphi_2}{4} + \frac{\varphi_3}{8}
```

**Example:** $0.101 = \frac12 + \frac18 = 0.625$.

Multiplying by 2 moves the point to the right: $2\varphi = \varphi_1.\varphi_2\varphi_3$. The whole number in front is a full turn, so the clock hand does not show it.

```math
e^{2\pi i\,2\varphi} = e^{2\pi i\,0.\varphi_2\varphi_3}
```

---

## **The trick: use powers of U**

With $\varphi = 0.101$:

![Clock hands for U, U squared and U to the fourth](images/week09/clocks.png)

- $U^4$ shows $0.\varphi_3 = 0.1$: the hand is at 0° or 180°. **One** measurement with $H$ gives the last digit with certainty!
- $U^2$ shows $0.\varphi_2\varphi_3$, and $U$ shows all digits.

Large powers zoom into the last digits.

---

## **Read the digits from the back**

1. Control of $U^4$: the phase is $0.\varphi_3$. Apply $H$, read $\varphi_3 = 1$.
2. Control of $U^2$: the phase is $0.\varphi_2\varphi_3 = 0.01$. We know $\varphi_3$, so turn the hand **back** by $0.0\varphi_3$ (90°). Then apply $H$ and read $\varphi_2 = 0$.
3. Control of $U$: turn back by $0.0\varphi_2\varphi_3$. Apply $H$ and read $\varphi_1 = 1$.

Result: $0.101 = 0.625$. **Three measurements, three digits, no error.**

"$H$, turn back, $H$, turn back, $H$": you have seen this circuit. It is the QFT of week 7, backwards.

---

# Part 2 – The full circuit

---

## **Phase estimation**

![The phase estimation circuit](images/week09/phase-estimation-circuit.png)

1. $H$ on all control qubits.
2. Controlled $U, U^2, U^4, \ldots$: each control becomes a clock hand.
3. The inverse QFT turns the clock hands into digits.
4. Measure.

---

## **Why the inverse QFT?**

After step 2 the control qubits are

```math
\frac{|0\rangle + e^{2\pi i\,4\varphi}|1\rangle}{\sqrt2}\otimes\frac{|0\rangle + e^{2\pi i\,2\varphi}|1\rangle}{\sqrt2}\otimes\frac{|0\rangle + e^{2\pi i\,\varphi}|1\rangle}{\sqrt2} = \frac{1}{\sqrt8}\sum_{k=0}^{7}e^{2\pi i\,\varphi k}|k\rangle
```

Compare with week 7:

```math
\text{QFT}|x\rangle = \frac{1}{\sqrt8}\sum_{k=0}^{7}e^{2\pi i\,\frac{x}{8}k}|k\rangle
```

They are equal if $\varphi = x/8$. So the inverse QFT gives $|x\rangle$: **the digits of $\varphi$.**

---

## **In PennyLane**

```python
        for q in range(t):                                      # U, U^2, U^4, ... from the last control up
            power = 2 ** (t - 1 - q)
            qml.ctrl(qml.PhaseShift(2 * np.pi * phi * power, wires=t), control=q)
        qml.adjoint(qml.QFT)(wires=range(t))
```

```text
phase 0.625, 3 qubits: result 101 with probability 1.0
```

Full code: [examples/09/phase-estimation.ipynb](examples/09/phase-estimation.ipynb)

---

## **What if the phase does not fit?**

![Results for phases that fit and do not fit](images/week09/histograms.png)

```text
phase 0.3, 3 qubits: best result 2/8 = 0.2500, probability 0.58
phase 0.3, 5 qubits: best result 10/32 = 0.3125, probability 0.57
phase 0.3, 8 qubits: best result 77/256 = 0.3008, probability 0.88
```

We get the nearest numbers with high probability. This is the same picture as a period that does not fit, in week 7.

---

## **Live simulation: phase estimation**

![The phase estimation simulator](images/week09/sim-phase.png)

**Open:** [examples/09/phase-estimation.html](examples/09/phase-estimation.html) (download it and open it in a browser)

---

## **Try these in the simulator**

![Phase 0.3 with five control qubits](images/week09/sim-phase-5.png)

1. Find all phases that are exact with three control qubits.
2. Set $\varphi = 0.3$ and add control qubits one by one. When do you know two decimal digits?
3. Which phase gives the lowest best probability?

---

## **How many qubits, how good?**

- $t$ control qubits give steps of $1/2^t$.
- The nearest result has a probability of at least $4/\pi^2 \approx 0.41$.
- Two or three extra qubits make it much safer. Or repeat and take the most frequent result.

| Method | For an error of $\varepsilon$ we use $U$ |
| --- | --- |
| One control qubit, many runs | about $1/\varepsilon^2$ times |
| Phase estimation | about $1/\varepsilon$ times |

There is no free lunch: $t$ digits need $U^{2^{t-1}}$. It pays off only if we can build **large powers of $U$ cheaply**.

---

## **What if the target is not an eigenvector?**

Write the target with the eigenvectors (they are a basis):

```math
|\psi\rangle = \sum_j c_j |v_j\rangle
```

Each part gets its own phase. The measurement gives $\varphi_j$ with probability $|c_j|^2$.

The target $0.6|0\rangle + 0.8|1\rangle$ and the gate $T$ (phases 0 and $\frac18 = 0.001$), 1000 runs:

```text
{'000': 363, '001': 637}
```

**Every run gives the phase of one eigenvector.** In Part 3 we do not know the eigenvectors, and this fact saves us.

---

## **One control qubit is enough (optional)**

In "Read the digits from the back", every control qubit is measured before the next one is needed. So we can use **the same qubit** again:

1. prepare it in $|{+}\rangle$,
2. apply the controlled power of $U$,
3. turn back by the digits that we know,
4. $H$, measure, reset.

This **iterative** phase estimation needs $t$ rounds but only one control qubit. Experiments use it because qubits are expensive.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Phase of a gate | $U\vert v\rangle = e^{2\pi i\varphi}\vert v\rangle$ |
| Powers | $U^{2^j}$ shows the digits after position $j$ |
| Inverse QFT | turns clock hands into binary digits |
| Precision | $t$ qubits give steps of $1/2^t$ |
| Other targets | each run picks one eigenvector |

---

## **Exercises**

1. Write 0.375 and 0.6875 as binary fractions. Draw the clock hands for $U$, $U^2$, $U^4$ and $U^8$.
2. Do phase estimation by hand for the gate $S$, target $|1\rangle$, two control qubits. Write the state after each step.
3. Which result do you get for the gate $X$ with the target $|0\rangle$ and one control qubit? Explain with eigenvectors.
4. $\varphi = 1/3$ and $t=2$. Compute the four probabilities.
5. How many control qubits do you need for three decimal digits?
6. **Code:** write the iterative version with one control qubit for $\varphi = 0.101101$.

---

## **Reading**

- Nielsen and Chuang, section 5.2 (phase estimation)

**Next part:** [Lecture 9b, order finding](09b-order-finding.md)
