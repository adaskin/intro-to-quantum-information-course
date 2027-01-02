# **Lecture 5a: No-Cloning and Teleportation**

*You cannot copy a qubit, but you can move it*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Question | Math we need |
| --- | --- | --- |
| 1 | Can we copy or move an unknown qubit? What does Bob see alone? | inner products, outer products |
| 2 | How do two people make a secret key with photons? | probabilities ([Lecture 5b](05b-quantum-key-distribution.md)) |
| 3 | How do raw bits become a safe key? | parity, entropy ([Lecture 5b](05b-quantum-key-distribution.md)) |

---

# Part 1 – Copy, move, and look at one half

---

## **Can we copy a qubit?**

Copying a file is free. For qubits we would like a machine that does this for **every** state:

```math
|\psi\rangle|0\rangle \;\to\; |\psi\rangle|\psi\rangle
```

CNOT looks like such a machine: $|0\rangle|0\rangle\to|0\rangle|0\rangle$ and $|1\rangle|0\rangle\to|1\rangle|1\rangle$.

Now give it $|{+}\rangle$:

```text
CNOT on |+>|0>: [0.707 0.    0.    0.707]
two copies:     [0.5 0.5 0.5 0.5]
```

We do not get two copies. We get a Bell pair.

---

## **The no-cloning theorem**

**No gate can copy every unknown state.** The proof has two lines.

Suppose $U$ copies both $|\psi\rangle$ and $|\phi\rangle$. A gate keeps inner products (week 2), so compare them before and after:

```math
\langle\psi|\phi\rangle\,\langle 0|0\rangle = \langle\psi|\phi\rangle\,\langle\psi|\phi\rangle
\quad\Rightarrow\quad s = s^2
```

Only $s = 0$ or $s = 1$ solve this. The machine can copy orthogonal states (like 0 and 1) or one fixed state, and nothing else.

**Check yourself:** for $|0\rangle$ and $|{+}\rangle$ we have $s = 1/\sqrt2$. What goes wrong?

---

## **Why this matters**

- **Bad news:** no backup copy of a qubit, and no simple "repeat three times" code against errors (week 11).
- **Good news:** a spy cannot copy a photon and read it later. This gives us secret keys (today).
- You can still prepare the same state many times **if you know the recipe**. Only unknown states cannot be copied.

---

## **Moving a qubit: the problem**

Alice has an unknown qubit $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$. Bob is far away.

- She cannot measure it to learn $\alpha$ and $\beta$: one measurement gives one bit and destroys the state.
- She can only send **normal bits**, for example by phone.
- But they share a Bell pair from last week.

**Teleportation:** one Bell pair and two normal bits move the state to Bob.

---

## **The circuit**

![The teleportation circuit](images/week05/teleportation-circuit.png)

1. Alice applies CNOT and $H$, the inverse Bell circuit of superdense coding.
2. She measures her two qubits and tells Bob the results $b_1, b_2$.
3. Bob applies $X$ if $b_2 = 1$, then $Z$ if $b_1 = 1$.

---

## **By hand (1): before the measurement**

Start, with Alice's two qubits first and Bob's last:

```math
\tfrac{1}{\sqrt2}\big(\alpha|0\rangle + \beta|1\rangle\big)\big(|00\rangle + |11\rangle\big)
= \tfrac{1}{\sqrt2}\big(\alpha|000\rangle + \alpha|011\rangle + \beta|100\rangle + \beta|111\rangle\big)
```

CNOT from the first to the second qubit:

```math
\tfrac{1}{\sqrt2}\big(\alpha|000\rangle + \alpha|011\rangle + \beta|110\rangle + \beta|101\rangle\big)
```

$H$ on the first qubit: put $|0\rangle\to\frac{|0\rangle+|1\rangle}{\sqrt2}$ and $|1\rangle\to\frac{|0\rangle-|1\rangle}{\sqrt2}$.

---

## **By hand (2): collect the terms**

Group by Alice's two qubits:

```math
\begin{aligned}
\tfrac12\big[\;&|00\rangle(\alpha|0\rangle + \beta|1\rangle) + |01\rangle(\alpha|1\rangle + \beta|0\rangle) \\ 
+\;&|10\rangle(\alpha|0\rangle - \beta|1\rangle) + |11\rangle(\alpha|1\rangle - \beta|0\rangle)\;\big]
\end{aligned}
```

| Alice reads | Bob's qubit is | Bob applies | Result |
| --- | --- | --- | --- |
| 00 | $\alpha\vert 0\rangle + \beta\vert 1\rangle$ | nothing | $\vert\psi\rangle$ |
| 01 | $\alpha\vert 1\rangle + \beta\vert 0\rangle$ | $X$ | $\vert\psi\rangle$ |
| 10 | $\alpha\vert 0\rangle - \beta\vert 1\rangle$ | $Z$ | $\vert\psi\rangle$ |
| 11 | $\alpha\vert 1\rangle - \beta\vert 0\rangle$ | $X$, then $Z$ | $\vert\psi\rangle$ |

Every row has probability 1/4, for every $\alpha$ and $\beta$.

---

## **In PennyLane**

Bob's gates wait for Alice's results:

```python
    qml.CNOT([0, 1]); qml.Hadamard(0)              # Alice
    b1, b2 = qml.measure(0), qml.measure(1)
    qml.cond(b2, qml.X)(2)                         # Bob
    qml.cond(b1, qml.Z)(2)
```

```text
Bob's point:  [0.682, 0.574, 0.454]
sent point:   [0.682, 0.574, 0.454]
```

The point on the Bloch sphere is the same. Full code: [examples/05/teleportation.ipynb](examples/05/teleportation.ipynb)

---

## **What teleportation is not**

- **Not a copy.** Alice's qubit is now 0 or 1. The state moved.
- **Not faster than light.** Without the two bits, Bob has one of four states and does not know which.
- **Not moving matter.** Only the state moves. Bob needs his own qubit.

It is used to connect quantum computers and to apply difficult gates inside error-corrected machines.

---

## **What does Bob see without the phone call?**

Bob has one of these states, each with probability 1/4:

```math
\alpha|0\rangle + \beta|1\rangle, \quad \alpha|1\rangle + \beta|0\rangle, \quad \alpha|0\rangle - \beta|1\rangle, \quad \alpha|1\rangle - \beta|0\rangle
```

A ket describes **one** state. For "one of these, with probabilities" we need a new object.

---

## **Recap: the outer product**

Row times column is a number. **Column times row is a matrix:**

```math
|\psi\rangle\langle\psi| = \begin{bmatrix} \alpha \\ 
\beta \end{bmatrix}\begin{bmatrix} \alpha^* & \beta^* \end{bmatrix} = \begin{bmatrix} |\alpha|^2 & \alpha\beta^* \\ 
\beta\alpha^* & |\beta|^2 \end{bmatrix}
```

The diagonal holds the probabilities of 0 and 1. The other two numbers hold the phase.

---

## **The density matrix**

For a state $|\psi_k\rangle$ that appears with probability $p_k$:

```math
\rho = \sum_k p_k\, |\psi_k\rangle\langle\psi_k|
```

| | $\vert{+}\rangle$ for sure | $\vert 0\rangle$ or $\vert 1\rangle$ by a coin |
| --- | --- | --- |
| $\rho$ | $\frac12\begin{bmatrix}1&1\cr1&1\end{bmatrix}$ | $\frac12\begin{bmatrix}1&0\cr0&1\end{bmatrix}$ |
| measure 0/1 | 50 / 50 | 50 / 50 |
| measure $+/-$ | always $+$ | 50 / 50 |

**A superposition is not a hidden coin.** The numbers outside the diagonal show the difference.

---

## **Everything we can measure is in $\rho$**

```math
P(\phi) = \langle\phi|\rho|\phi\rangle
```

Two mixtures with the same $\rho$ cannot be told apart by any experiment.

For Bob without the phone call, add the four outer products with weight 1/4. The cross terms cancel:

```math
\rho_{\text{Bob}} = \frac12\begin{bmatrix} 1 & 0 \\ 
0 & 1 \end{bmatrix} = \frac{I}{2}
```

There is no $\alpha$ and no $\beta$ left. **Bob alone sees a fair coin, whatever Alice sent.**

---

## **One half of a pair: the partial trace**

Bob's density matrix for a shared state: sum over everything that Alice can find.

1. Split the state by Alice's qubit: $|0\rangle\otimes|u\rangle + |1\rangle\otimes|v\rangle$.
2. Then $\rho_{\text{Bob}} = |u\rangle\langle u| + |v\rangle\langle v|$.

For $|\Phi^+\rangle$: $|u\rangle = \frac{1}{\sqrt2}|0\rangle$ and $|v\rangle = \frac{1}{\sqrt2}|1\rangle$, so again $\rho_{\text{Bob}} = I/2$.

```python
    return np.trace(rho, axis1=0, axis2=2)         # sum over Alice's index
```

---

## **No signals through entanglement**

Alice measures her half, or she does not. Bob's matrix is the same:

```text
half of a Bell pair:
 [[0.5 0. ]
 [0.  0.5]]
after Alice measured:
 [[0.5 0. ]
 [0.  0.5]]
```

**This is the proof we promised last week:** whatever Alice does on her side, Bob sees no change. The pattern appears only when they compare their results.

---

## **How entangled is a pair? (optional)**

Look at the eigenvalues $p_1, p_2$ of Bob's matrix:

```math
S = -p_1\log_2 p_1 - p_2\log_2 p_2
```

```text
sqrt(1)|00> + sqrt(0.0)|11>: entropy 0.00
sqrt(0.9)|00> + sqrt(0.1)|11>: entropy 0.47
sqrt(0.5)|00> + sqrt(0.5)|11>: entropy 1.00
```

- Product state: 0. Bell state: 1.
- It is the same entropy as in machine learning, applied to eigenvalues.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| No-cloning | only orthogonal states can be copied, because $s = s^2$ |
| Teleportation | one Bell pair and two bits move one unknown qubit |
| Density matrix | $\rho = \sum p_k\vert\psi_k\rangle\langle\psi_k\vert$, for a state we do not know fully |
| Partial trace | what one side sees alone |
| No signal | Bob's $\rho$ does not change with Alice's action |

---

## **Exercises**

1. Use linearity: a machine copies $|0\rangle$ and $|1\rangle$. What does it do with $(|0\rangle + |1\rangle)/\sqrt2$? Compare with two copies.
2. Repeat the teleportation by hand for $|\psi\rangle = |{-}\rangle$. What does Bob hold in the case 10 before his correction?
3. Write the density matrix of $|{+}i\rangle$, and of "$|{+}\rangle$ or $|{-}\rangle$ by a coin". Which one equals $I/2$?
4. Compute Bob's density matrix for $\frac12|00\rangle + \frac{\sqrt3}{2}|11\rangle$. What are the probabilities for 0 and 1?
5. Compare teleportation and superdense coding: what is used and what is sent in each?
6. **Code:** remove Bob's corrections in the notebook. Where is his point on average, and why?
7. **Code:** teleport one half of a second Bell pair. Check that the other half is now entangled with Bob's qubit.

---

## **Reading**

- Nielsen and Chuang, section 1.3.7 (teleportation), box 12.1 (no-cloning) and section 2.4 (density matrices)

**Next part:** [Lecture 5b, quantum key distribution](05b-quantum-key-distribution.md)
