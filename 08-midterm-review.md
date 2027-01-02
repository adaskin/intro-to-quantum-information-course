# **Week 8: Midterm Review**

*Weeks 1–7 on a few pages, with solved problems*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **How to use these pages**

| Part | What | How |
| --- | --- | --- |
| 1 | The toolbox: all formulas you need | read, and mark what is new to you |
| 2 | Ten solved problems | cover the solution, try it first |
| 3 | Practice questions with short answers | with a pen, without a computer |

These problems show the **type** of questions. The real exam may be different.

Last year's exam: [exams/midterm.pdf](exams/midterm.pdf) (weeks and topics were in another order).

---

# Part 1 – The toolbox

---

## **Seven weeks in seven lines**

| Week | Main idea |
| --- | --- |
| 1 | A state is an arrow. A filter is a projection. $P = \cos^2\theta$ |
| 2 | Amplitudes are complex. Gates are unitary. A qubit is a point on a sphere |
| 3 | A measurement average is $\langle\psi\vert M\vert\psi\rangle$. One qubit can be an AI model |
| 4 | Two qubits: tensor product. Entangled pairs win CHSH with 85% |
| 5 | No copying, but teleportation. A spy causes errors (BB84) |
| 6 | Phase kickback writes an eigenvalue into the control qubit |
| 7 | The Fourier transform turns a period into peaks |

---

## **Toolbox: states and measurements**

| Object | Formula |
| --- | --- |
| State | $\vert\psi\rangle = \alpha\vert 0\rangle + \beta\vert 1\rangle$, $\;\vert\alpha\vert^2+\vert\beta\vert^2 = 1$ |
| Bra | $\langle\psi\vert = (\alpha^*, \beta^*)$: row, conjugate |
| Probability of $\vert\phi\rangle$ | $\vert\langle\phi\vert\psi\rangle\vert^2$ |
| After the measurement | the state is $\vert\phi\rangle$ |
| Expectation | $\langle M\rangle = \langle\psi\vert M\vert\psi\rangle = \sum \text{result}\times\text{probability}$ |
| X basis | $\vert\pm\rangle = (\vert 0\rangle \pm \vert 1\rangle)/\sqrt2$ |
| Bloch sphere | $\cos\frac\theta2\vert 0\rangle + e^{i\varphi}\sin\frac\theta2\vert 1\rangle$ |

---

## **Toolbox: gates**

| Gate | Matrix | In words |
| --- | --- | --- |
| $X$ | $\begin{bmatrix}0&1\cr1&0\end{bmatrix}$ | bit flip |
| $Z$ | $\begin{bmatrix}1&0\cr0&-1\end{bmatrix}$ | phase flip |
| $H$ | $\frac{1}{\sqrt2}\begin{bmatrix}1&1\cr1&-1\end{bmatrix}$ | $\vert 0\rangle\leftrightarrow\vert{+}\rangle$, $\;\vert 1\rangle\leftrightarrow\vert{-}\rangle$ |
| $R_y(\theta)$ | $\begin{bmatrix}\cos\frac\theta2&-\sin\frac\theta2\cr\sin\frac\theta2&\cos\frac\theta2\end{bmatrix}$ | rotation |
| CNOT | $\vert c,t\rangle\to\vert c,t\oplus c\rangle$ | flip if the control is 1 |

All gates: $U^\dagger U = I$. They keep lengths and inner products, and the gate on the right acts first.

---

## **Toolbox: algorithms**

| Name | Formula |
| --- | --- |
| Oracle | $U_f\vert x\rangle\vert y\rangle = \vert x\rangle\vert y\oplus f(x)\rangle$ |
| Kickback | $U_f\vert x\rangle\vert{-}\rangle = (-1)^{f(x)}\vert x\rangle\vert{-}\rangle$ |
| $H$ on $n$ qubits | $H^{\otimes n}\vert x\rangle = \frac{1}{\sqrt{2^n}}\sum_y(-1)^{x\cdot y}\vert y\rangle$ |
| QFT | $\vert x\rangle \to \frac{1}{\sqrt N}\sum_k e^{2\pi i xk/N}\vert k\rangle$ |
| Period rule | period $r$ gives peaks at the multiples of $N/r$ |

---

## **Common mistakes**

1. Forgetting the **conjugate** in a bra: $\langle\psi|$ for $\beta = i$ has $-i$.
2. Adding probabilities where you should add **amplitudes** first.
3. Using the angle $\theta$ on the sphere as the angle between vectors. It is **half**.
4. Reading a circuit from left to right and multiplying the matrices in the same order.
5. Saying "entangled" because the state has many terms. Check the determinant.
6. Saying "the computer reads all answers at once". A measurement gives one.

---

# Part 2 – Ten solved problems

---

## **Problem 1: three filters (week 1)**

Light leaves a filter at 0°. It meets a filter at 30° and then one at 90°. What part of it passes? What if the middle filter is removed?

---

## **Solution 1**

Each step is $\cos^2$ of the angle **between neighbours**:

```math
\cos^2 30^\circ\cdot\cos^2 60^\circ = \tfrac34\cdot\tfrac14 = \tfrac{3}{16}
```

Without the middle filter: $\cos^2 90^\circ = 0$. The extra filter lets light **through**, because it changes the state.

---

## **Problem 2: three measurements (week 2)**

$|\psi\rangle = \frac{1}{5}\left(3|0\rangle + 4i|1\rangle\right)$. Find $P(0)$, $P(+)$ and $P(+i)$, where $|{+}i\rangle = (|0\rangle + i|1\rangle)/\sqrt2$.

---

## **Solution 2**

- $P(0) = |3/5|^2 = 9/25$
- $\langle{+}|\psi\rangle = \frac{3+4i}{5\sqrt2}$, and $|3+4i| = 5$, so $P(+) = \frac{25}{50} = \frac12$
- $\langle{+}i|$ has $-i$ (conjugate!): $\langle{+}i|\psi\rangle = \frac{3 + (-i)(4i)}{5\sqrt2} = \frac{7}{5\sqrt2}$, so $P(+i) = \frac{49}{50}$

On the sphere the state is very close to $+y$, and exactly halfway between $+x$ and $-x$.

---

## **Problem 3: a gate between two Hadamards (week 2)**

Show that $HZH = X$. Use it to find $HXH$ without multiplying matrices.

---

## **Solution 3**

Follow the basis states. First $|0\rangle$:

```math
|0\rangle \xrightarrow{H} |{+}\rangle \xrightarrow{Z} |{-}\rangle \xrightarrow{H} |1\rangle
```

and in the same way $|1\rangle\to|{-}\rangle\to|{+}\rangle\to|0\rangle$. So $HZH$ swaps $|0\rangle$ and $|1\rangle$: it is $X$.

Multiply $HZH = X$ by $H$ from both sides and use $HH = I$: $\;Z = HXH$.

---

## **Problem 4: one qubit as a model (week 3)**

The model applies $R_y(x)$, then $R_y(w)$, to $|0\rangle$ and measures $\langle Z\rangle$.

1. Find the output as a function of $x$ and $w$.
2. The data is $f(x) = \sin x$. Which $w$ fits it exactly?
3. Can the model learn $\cos 2x$?

---

## **Solution 4**

1. Two rotations around the same axis add: $R_y(x+w)|0\rangle$ has $z = \cos(x+w)$. So $f(x) = \cos(x+w)$.
2. $\cos(x - 90^\circ) = \sin x$, so $w = -90^\circ$.
3. No. The data enters once, so only the frequency 1 exists. Encode $x$ twice.

---

## **Problem 5: two qubits (week 4)**

$|\psi\rangle = \frac{1}{\sqrt3}\left(|00\rangle + |01\rangle + |10\rangle\right)$

1. Is it entangled?
2. Measure the first qubit. What are the probabilities and the states after it?

---

## **Solution 5**

1. $\alpha_{00}\alpha_{11} - \alpha_{01}\alpha_{10} = 0 - \frac13 \ne 0$: **entangled**.
2. Result 0 uses $|00\rangle$ and $|01\rangle$: $P(0) = \frac23$, and the second qubit is $\frac{|0\rangle + |1\rangle}{\sqrt2}$.
   Result 1 uses $|10\rangle$: $P(1) = \frac13$, and the second qubit is $|0\rangle$.

The state of the second qubit depends on the result of the first. That is what entangled means.

---

## **Problem 6: CHSH with bad angles (week 4)**

Alice uses 0° ($x=0$) and 45° ($x=1$). Bob uses 30° ($y=0$) and −30° ($y=1$). What is the win rate? Is it better than classical?

---

## **Solution 6**

| $x, y$ | Difference | $P(\text{win})$ |
| --- | --- | --- |
| 0, 0 | 30° | $\cos^2 30^\circ = 0.750$ |
| 0, 1 | 30° | $\cos^2 30^\circ = 0.750$ |
| 1, 0 | 15° | $\cos^2 15^\circ = 0.933$ |
| 1, 1 | 75° | $1-\cos^2 75^\circ = 0.933$ |

Average: **0.842**. Better than 0.75, and a little below the best value 0.854.

---

## **Problem 7: teleportation (week 5)**

Alice teleports $|\psi\rangle = \frac{1}{\sqrt5}(|0\rangle + 2|1\rangle)$ and reads $b_1b_2 = 11$.

1. What is Bob's qubit before his correction?
2. What does he do?
3. What is his density matrix before Alice calls?

---

## **Solution 7**

1. Row 11 of the table: $\alpha|1\rangle - \beta|0\rangle = \frac{1}{\sqrt5}(|1\rangle - 2|0\rangle)$.
2. First $X$: $\frac{1}{\sqrt5}(|0\rangle - 2|1\rangle)$. Then $Z$: $\frac{1}{\sqrt5}(|0\rangle + 2|1\rangle) = |\psi\rangle$.
3. $\rho = I/2$. He sees a fair coin in every basis.

---

## **Problem 8: BB84 with a spy (week 5)**

Eve measures **every second** photon in a random basis.

1. What error rate do Alice and Bob see in the kept bits?
2. They compare 20 bits. What is the probability that Eve is not noticed?

---

## **Solution 8**

1. A measured photon gives an error with probability $\frac12\cdot\frac12 = \frac14$. Half of the photons are measured: $\frac12\cdot\frac14 = 12.5\%$.
2. Every test bit is fine with probability $0.875$: $\;0.875^{20} \approx 0.07$.

So 20 test bits are not enough. With 100 bits it is $0.875^{100} \approx 10^{-6}$.

---

## **Problem 9: a hidden string (week 6)**

The oracle computes $f(x) = s\cdot x$ with $s = 011$.

1. Draw the circuit of Bernstein–Vazirani with CNOT gates.
2. What is the state of the three qubits just before the last Hadamards?
3. What do we read?

---

## **Solution 9**

1. One CNOT from qubit 2 and one from qubit 3 to the target $|{-}\rangle$. Hadamards on qubits 1–3 before and after.
2. Each CNOT kicks a minus sign back to its control: $\;|{+}\rangle|{-}\rangle|{-}\rangle$.
3. The Hadamards give $|0\rangle|1\rangle|1\rangle$: we read **011** with certainty, after one call.

---

## **Problem 10: a DFT by hand (week 7)**

$x = (0, 1, 0, 1)$ with $N = 4$.

1. What is the period? Where do you expect peaks?
2. Compute $X_0, X_1, X_2, X_3$.
3. Compare with the signal $(1, 0, 1, 0)$.

---

## **Solution 10**

1. Period $r = 2$, so peaks at the multiples of $N/r = 2$: at $k=0$ and $k=2$.
2. Only $x_1$ and $x_3$ count: $X_k = (-i)^k + (-i)^{3k}$.

| $k$ | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| $X_k$ | $2$ | $-i + i = 0$ | $-1-1 = -2$ | $i - i = 0$ |

3. The signal $(1,0,1,0)$ gives $(2, 0, 2, 0)$. The shift changed only a phase ($-1$ at $k=2$).

---

# Part 3 – Practice questions

---

## **Short questions (1)**

1. Is $\frac12|0\rangle + \frac{i}{2}|1\rangle$ a valid state?
2. $P(0) = 0.8$. What is $\langle Z\rangle$?
3. Write $|1\rangle$ with $|{+}\rangle$ and $|{-}\rangle$.
4. Where on the Bloch sphere are the eigenvectors of $X$?
5. Ten polarizers turn in equal steps from 0° to 90° (the first is at 0°, the last at 90°). What part of the light passes after the first one?
6. Compute $(X\otimes H)|00\rangle$.
7. Which Bell state do you get from $|10\rangle$ with $H$ on the first qubit and CNOT?

---

## **Short questions (2)**

8. Why can CNOT not copy $|{+}\rangle$?
9. Alice sends the bits 10 with superdense coding. Which gate does she use?
10. Two density matrices are $|{+}\rangle\langle{+}|$ and $I/2$. Which measurement tells them apart?
11. $f$ has 4 input bits and is constant. What do you read in Deutsch–Jozsa?
12. What does a controlled $Z$ do to $|{+}\rangle|1\rangle$?
13. $N = 64$, peaks at 0, 16, 32, 48. What is the period?
14. Why does the QFT not give you the whole spectrum of a signal?

---

## **Short answers (1–7)**

1. No: $\frac14+\frac14 = \frac12$.
2. $0.8 - 0.2 = 0.6$.
3. $(|{+}\rangle - |{-}\rangle)/\sqrt2$.
4. At $+x$ and $-x$.
5. Nine steps of 10°: $(\cos^2 10^\circ)^9 \approx 0.76$.
6. $|1\rangle|{+}\rangle = (|10\rangle + |11\rangle)/\sqrt2$.
7. $|\Phi^-\rangle$.

---

## **Short answers (8–14)**

8. It gives $(|00\rangle+|11\rangle)/\sqrt2$ and not $|{+}\rangle|{+}\rangle$.
9. $Z$.
10. The $+/-$ basis: always $+$, against 50/50.
11. The string 0000.
12. The control becomes $|{-}\rangle$ (kickback of $-1$).
13. $64/16 = 4$.
14. A measurement gives one $k$ per run.

Check all answers by computer: [examples/08/check-answers.ipynb](examples/08/check-answers.ipynb)

---

## **Prepare with an AI tool**

- Ask: *"Give me five exam questions about phase kickback for a beginner, without answers."*
- Solve them on paper. Then ask for the answers and **compare**.
- If you disagree, decide with a small calculation or with PennyLane. Tools make mistakes too, often with signs and conjugates.

**After the midterm:** [phase estimation](09a-phase-estimation.md)
