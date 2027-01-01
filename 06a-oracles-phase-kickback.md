# **Lecture 6a: Oracles and Phase Kickback**

*The trick inside almost every quantum algorithm*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Question | Math we need |
| --- | --- | --- |
| 1 | How does a quantum computer call a function? | XOR, reversible functions |
| 2 | How can one call tell us about two inputs? | eigenvectors (again) |
| 3 | Does this work for many qubits? | signs and sums ([Lecture 6b](06b-deutsch-jozsa-bernstein-vazirani.md)) |

---

# Part 1 – Calling a function

---

## **A small question about a function**

Somebody gives you a function with one bit in and one bit out. You can call it, but you cannot read its code (a **black box**).

| | $f(0)$ | $f(1)$ |
| --- | --- | --- |
| $f = 0$ | 0 | 0 |
| $f = 1$ | 1 | 1 |
| $f = x$ | 0 | 1 |
| $f = \text{not } x$ | 1 | 0 |

**Question:** is $f(0) = f(1)$?

A normal computer needs **two** calls. We will need **one**.

---

## **First problem: gates must be reversible**

Every quantum gate $U$ has an inverse $U^\dagger$. So the input must be recoverable from the output.

The AND gate is not like this: if $a \wedge b = 0$, you cannot know $a$ and $b$.

**Solution:** keep the inputs, and write the result on an extra bit.

![The Toffoli gate](images/week06/toffoli.png)

---

## **The Toffoli gate**

Flip the third bit if the first two are both 1:

```math
|a, b, c\rangle \to |a, b, c \oplus ab\rangle
```

- With $c = 0$ the third bit becomes $a \wedge b$.
- Applied twice, it does nothing. It is its own inverse.
- Together with $X$ it can build **every** classical circuit.

So a quantum computer can do everything that a classical computer can do, with a few extra qubits.

---

## **The oracle**

For any function $f$ we can build the gate

```math
U_f|x\rangle|y\rangle = |x\rangle|y\oplus f(x)\rangle
```

![The oracle gate](images/week06/oracle.png)

With $y=0$ the second qubit gives the answer $f(x)$. "Oracle" means: we count calls and do not look inside.

---

## **The four oracles**

| Function | Circuit | Why |
| --- | --- | --- |
| $f = 0$ | nothing | $y\oplus0 = y$ |
| $f = 1$ | $X$ on the second qubit | $y\oplus1$ |
| $f = x$ | CNOT | $y\oplus x$ |
| $f = \text{not }x$ | CNOT, then $X$ | $y\oplus x\oplus1$ |

**Check yourself:** write the $4\times4$ matrix of the oracle for $f = \text{not } x$.

---

## **Can we ask both questions at once?**

Put $|{+}\rangle$ into the first qubit and $|0\rangle$ into the second:

```math
U_f\,\frac{|0\rangle+|1\rangle}{\sqrt2}|0\rangle = \frac{|0, f(0)\rangle + |1, f(1)\rangle}{\sqrt2}
```

Both values are in the state after one call. This is called **quantum parallelism**.

**But:** a measurement gives only one of them, at random. That is no better than one classical call with a random input.

"It tries all answers at once" is a half-truth. We still need **interference** to bring out something useful.

---

# Part 2 – Phase kickback

---

## **Recap: eigenvectors of a gate**

```math
U|v\rangle = \lambda|v\rangle
```

The gate does not turn $|v\rangle$. It only multiplies it by a number. Find them for $X$:

```math
X|{+}\rangle = \frac{|1\rangle + |0\rangle}{\sqrt2} = |{+}\rangle, \qquad X|{-}\rangle = \frac{|1\rangle - |0\rangle}{\sqrt2} = -|{-}\rangle
```

So $|{+}\rangle$ has the eigenvalue $+1$, and $|{-}\rangle$ has $-1$.

---

## **Eigenvalues of a gate are phases**

A gate keeps the length. So $|\lambda| = 1$, and we can write

```math
\lambda = e^{i\varphi}
```

Week 3 had other matrices: **observables** have real eigenvalues (the possible results). **Gates** have eigenvalues on the unit circle (phases). $X$ is both.

**Problem:** alone, $\lambda|v\rangle$ and $|v\rangle$ are the same state. The phase is global, and nobody can see it. How can we read it?

---

## **Use a control qubit**

Apply $U$ only if a control qubit is 1, with the eigenvector $|v\rangle$ on the target:

```math
\big(a|0\rangle + b|1\rangle\big)|v\rangle \;\to\; a|0\rangle|v\rangle + b|1\rangle\,U|v\rangle = \big(a|0\rangle + \lambda b|1\rangle\big)|v\rangle
```

![Phase kickback](images/week06/kickback.png)

The **target** does not change. The **control** gets the eigenvalue. Now the phase is relative, and we can see it.

**This is phase kickback.** Weeks 9, 10 and 12 use the same line.

---

## **Example: CNOT with a target in minus**

CNOT is "controlled $X$", and $X|{-}\rangle = -|{-}\rangle$:

```math
\text{CNOT}\;|{+}\rangle|{-}\rangle = \frac{|0\rangle - |1\rangle}{\sqrt2}|{-}\rangle = |{-}\rangle|{-}\rangle
```

The control turned from $|{+}\rangle$ to $|{-}\rangle$. This was exercise 4 in Lecture 4a.

```text
control: <X> = -1.0   target: <X> = -1.0
```

"The control never changes" is true only for the states $|0\rangle$ and $|1\rangle$.

---

## **Kickback with an oracle**

Put $|{-}\rangle$ on the second qubit of $U_f$:

- If $f(x) = 0$: nothing happens.
- If $f(x) = 1$: the gate $X$ acts on $|{-}\rangle$ and gives $-1$.

Both cases in one line:

```math
U_f|x\rangle|{-}\rangle = (-1)^{f(x)}|x\rangle|{-}\rangle
```

The oracle now writes its answer into the **sign** of $|x\rangle$. The second qubit stays as it was, so we can forget it.

---

## **Deutsch's algorithm**

![The circuit of Deutsch's algorithm](images/week06/deutsch-circuit.png)

1. $H$ makes both inputs.
2. The oracle writes the signs $(-1)^{f(0)}$ and $(-1)^{f(1)}$.
3. $H$ compares the signs by interference.

---

## **By hand**

After the oracle, the first qubit is

```math
\frac{(-1)^{f(0)}|0\rangle + (-1)^{f(1)}|1\rangle}{\sqrt2} = (-1)^{f(0)}\,\frac{|0\rangle + (-1)^{f(0)\oplus f(1)}|1\rangle}{\sqrt2}
```

- Equal values: this is $|{+}\rangle$ (times a global sign). $H$ gives $|0\rangle$.
- Different values: this is $|{-}\rangle$. $H$ gives $|1\rangle$.

**We read $f(0)\oplus f(1)$ with one call and without error.**

We do not learn $f(0)$ or $f(1)$. That information went into the global sign and is lost.

---

## **Simulate it**

```python
    qml.X(1); qml.Hadamard(1)          # target |->
    qml.Hadamard(0)
    oracle(name)                       # one call
    qml.Hadamard(0)
```

```text
f = 0      f(0) and f(1) are equal
f = 1      f(0) and f(1) are equal
f = x      f(0) and f(1) are different
f = not x  f(0) and f(1) are different
```

Full code: [examples/06/kickback.ipynb](examples/06/kickback.ipynb)

---

## **You have seen this before**

Week 2: two paths, a phase on one of them, and two paths again. The phase decides where the photon goes.

![The same circuit for one qubit](images/week06/interferometer.png)

Deutsch's algorithm is this experiment. The oracle sets the phases.

---

## **Kickback shows more than signs**

Take a phase gate with $U|1\rangle = e^{i\varphi}|1\rangle$ and put $|1\rangle$ on the target. The control starts in $|{+}\rangle$:

```text
phase   0 degrees: control at angle 0 on the equator
phase  45 degrees: control at angle 45 on the equator
phase  90 degrees: control at angle 90 on the equator
phase 180 degrees: control at angle 180 on the equator
```

The control is now a **clock hand** that shows the eigenvalue. In week 9 we use many controls to read it with many digits.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Reversible | keep the inputs, XOR the result on an extra qubit |
| Oracle | $U_f\vert x\rangle\vert y\rangle = \vert x\rangle\vert y\oplus f(x)\rangle$ |
| Eigenvalue of a gate | a phase $e^{i\varphi}$ |
| Phase kickback | target in an eigenvector: the control gets the eigenvalue |
| Deutsch | one call gives $f(0)\oplus f(1)$ |

---

## **Exercises**

1. Build OR from Toffoli and $X$ gates. Hint: $a \vee b = \neg(\neg a \wedge \neg b)$.
2. Show that $U_f$ is its own inverse.
3. Find the eigenvectors and eigenvalues of the gate $S = \begin{bmatrix}1&0\cr0&i\end{bmatrix}$. Put each one on the target of a controlled $S$. What happens to a control in $|{+}\rangle$?
4. Repeat "By hand" for $f = \text{not } x$ with all signs written out.
5. In Deutsch's algorithm the target starts in $|{+}\rangle$ by mistake. What do we read, for each $f$?
6. CNOT with $H$ on both qubits before and after is again a CNOT. In which direction? Prove it with kickback.
7. **Code:** leave out the last $H$ in the notebook. Explain the probabilities.

---

## **Reading**

- Nielsen and Chuang, sections 1.4.2 and 1.4.3 (quantum parallelism and Deutsch's algorithm)

**Next part:** [Lecture 6b, many qubits](06b-deutsch-jozsa-bernstein-vazirani.md)
