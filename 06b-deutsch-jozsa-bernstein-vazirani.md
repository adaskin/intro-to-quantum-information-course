# **Lecture 6b: Deutsch–Jozsa and Bernstein–Vazirani**

*The same trick with many qubits*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 3 – Many inputs, one call

---

## **Hadamard on many qubits**

$H$ on every qubit of $|00\ldots0\rangle$ gives all bit strings with the same amplitude:

```math
H^{\otimes n}|0\ldots0\rangle = \frac{1}{\sqrt{2^n}}\sum_x |x\rangle
```

What does it do with other strings? Two qubits, by hand:

```math
H^{\otimes2}|01\rangle = \frac{|0\rangle+|1\rangle}{\sqrt2}\otimes\frac{|0\rangle-|1\rangle}{\sqrt2} = \frac{|00\rangle - |01\rangle + |10\rangle - |11\rangle}{2}
```

Every output string appears. Only the **signs** change.

---

## **The rule for the signs**

One qubit: $H|x\rangle = \frac{1}{\sqrt2}\sum_y (-1)^{xy}|y\rangle$. The sign is $-1$ only if $x = y = 1$.

Many qubits: multiply the signs, so the exponents add:

```math
H^{\otimes n}|x\rangle = \frac{1}{\sqrt{2^n}}\sum_y (-1)^{x\cdot y}|y\rangle, \qquad x\cdot y = x_1y_1 \oplus x_2y_2 \oplus \cdots \oplus x_ny_n
```

**Count the positions where both strings have a 1.** Odd: minus. Even: plus.

**Check yourself:** what is the sign of $|110\rangle$ in $H^{\otimes3}|101\rangle$?

---

## **The Deutsch–Jozsa problem**

Now $f$ takes $n$ bits and gives one bit. Somebody **promises** that it is one of these:

- **constant:** the same answer for all inputs,
- **balanced:** 0 for exactly half of the inputs, 1 for the other half.

Which one is it?

To be **certain**, a classical computer needs up to $2^{n-1}+1$ calls: after half of the inputs all answers can still be equal. The quantum circuit needs **one** call.

---

## **The circuit**

![The Deutsch-Jozsa circuit](images/week06/deutsch-jozsa-circuit.png)

The same three steps: $H$, oracle with a $|{-}\rangle$ target, $H$.

- Result $00\ldots0$: **constant**.
- Any other result: **balanced**.

---

## **Why it works**

After the oracle:

```math
\frac{1}{\sqrt{2^n}}\sum_x (-1)^{f(x)}|x\rangle
```

What is the amplitude of $|0\ldots0\rangle$ after the last $H$? Every $|x\rangle$ goes to $|0\ldots0\rangle$ with a plus sign, so we add all signs:

```math
\text{amplitude} = \frac{1}{2^n}\sum_x (-1)^{f(x)} = \textbf{the average of the signs}
```

- Constant: all signs are equal, the average is $\pm1$, probability **1**.
- Balanced: half plus and half minus, the average is $0$, probability **0**.

---

## **A constant function, step by step**

![Amplitudes for a constant function](images/week06/dj-constant.png)

All signs flip together. This is a global phase, so the last $H$ goes back to 000.

---

## **A balanced function, step by step**

![Amplitudes for a balanced function](images/week06/dj-balanced.png)

Four signs flip. At 000 the plus and minus parts cancel. This is **destructive interference**.

---

## **Is this a real advantage?**

Be honest. A classical computer can **guess**: ask a few random inputs. If all answers agree, say "constant".

```text
 2 questions: wrong with probability 0.492
 5 questions: wrong with probability 0.060
10 questions: wrong with probability 0.002
to be certain you need 524289 questions for n = 20
```

- With ten questions we are almost sure, for any $n$.
- So the large advantage exists only if we demand zero error.

Deutsch–Jozsa is a **teaching example**. It shows how interference works. Nobody needs to solve this problem.

---

## **Bernstein–Vazirani: find a hidden string**

The black box hides a string $s$ of $n$ bits and computes

```math
f(x) = s\cdot x = s_1x_1 \oplus s_2x_2 \oplus \cdots \oplus s_nx_n
```

**Classical:** ask $100$, then $010$, then $001$. Each call gives one bit of $s$. You need **$n$ calls**, and no classical method is better, because every call gives only one bit.

**Quantum:** one call gives all $n$ bits.

---

## **Why one call is enough**

After $H$ and the oracle:

```math
\frac{1}{\sqrt{2^n}}\sum_x (-1)^{s\cdot x}|x\rangle
```

Look at the rule for the signs again. This is exactly $H^{\otimes n}|s\rangle$!

$H$ is its own inverse, so one more layer of $H$ gives back

```math
H^{\otimes n}H^{\otimes n}|s\rangle = |s\rangle
```

We read $s$ with certainty.

---

## **See it in the amplitudes**

![Amplitudes for the hidden string 101](images/week06/bv-steps.png)

The hidden string is $s=101$. After the oracle it is only a pattern of signs. The last $H$ turns the pattern into one string.

**A pattern of signs in, a place out.** The Fourier transform of next week does the same with more general phases.

---

## **See it in the circuit**

![The Bernstein-Vazirani circuit for s = 101](images/week06/bernstein-vazirani-circuit.png)

The oracle is one CNOT for every 1 in $s$. Each of these kicks a minus sign back to its control: $|{+}\rangle\to|{-}\rangle$. The last $H$ turns $|{-}\rangle$ into $|1\rangle$.

**Every qubit that was a control reads 1.** That is the whole algorithm.

---

## **Simulate it**

```python
        for q in range(n): qml.Hadamard(q)
        for q in range(n):                             # the oracle
            if s[q] == "1": qml.CNOT([q, n])
        for q in range(n): qml.Hadamard(q)
```

```text
hidden string 101, found 101 with 1 call (classical: 3 calls)
hidden string 0110, found 0110 with 1 call (classical: 4 calls)
hidden string 1101001, found 1101001 with 1 call (classical: 7 calls)
```

Full code: [examples/06/deutsch-jozsa.ipynb](examples/06/deutsch-jozsa.ipynb)

---

## **The recipe of quantum algorithms**

1. **Spread:** $H$ on all qubits makes a superposition of all inputs.
2. **Mark:** the oracle writes information into phases (kickback).
3. **Interfere:** a final transform collects the phases into an answer that we can read.

| Algorithm | Final transform | We read | Week |
| --- | --- | --- | --- |
| Deutsch–Jozsa, Bernstein–Vazirani | $H^{\otimes n}$ | a pattern of signs | 6 |
| Phase estimation, Shor | inverse QFT | a period or a phase | 9, 10 |
| Grover | reflection | a marked item | 12 |

---

## **Summary**

| Idea | In one line |
| --- | --- |
| $H^{\otimes n}\vert x\rangle$ | all strings, with signs $(-1)^{x\cdot y}$ |
| Deutsch–Jozsa | the amplitude of $0\ldots0$ is the average of the signs |
| Bernstein–Vazirani | the signs of $s$ are $H^{\otimes n}\vert s\rangle$ |
| Advantage | exact answers need fewer calls; random guessing makes the gap small |

---

## **Exercises**

1. Write $H^{\otimes2}|11\rangle$ with all four signs. Check with the rule $(-1)^{x\cdot y}$.
2. For $n=2$ and $f(x) = x_1\oplus x_2$, compute all amplitudes after each step of Deutsch–Jozsa.
3. The promise is broken: $f(x) = 1$ only for $x = 101$ ($n=3$). What is the probability to read 000?
4. Draw the Bernstein–Vazirani circuit for $s = 0110$. Which qubits read 1?
5. What happens if the black box computes $f(x) = s\cdot x \oplus 1$?
6. **Simon's problem (harder):** $f(x) = f(x\oplus s)$ for a hidden $s$, and otherwise all values are different. Use one register for $x$ and one for $f(x)$. Measure the second register. Which state is left in the first? Show that after $H^{\otimes n}$ you only read strings $y$ with $y\cdot s = 0$.
7. **Code:** use the notebook to build Simon's problem for $n=3$ and $s = 110$. How many runs do you need to find $s$?

---

## **AI Tool Demo**

Ask an AI tool: *"Explain why quantum computers are fast, in one sentence."*

Most answers say "they try all possibilities at once". Ask: *"Then why can't I read all answers?"* Improve the sentence together until it contains the word **interference**.

---

## **Reading**

- Nielsen and Chuang, section 1.4.4 (Deutsch–Jozsa)
- Simon's problem with a full solution: last year's [lecture 5](last-year/lecture5.md)

**Next week:** [the Fourier transform](07a-fourier-transform.md). From patterns of signs to patterns of waves.
