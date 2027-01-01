# **Lecture 9b: Order Finding**

*A question about remainders becomes a question about eigenvalues*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 3 – Finding the order of a number

---

## **Recap: counting with a clock**

$a \bmod N$ is the remainder after dividing by $N$. It is now 9 o'clock. In 5 hours it is 2 o'clock: $14 \bmod 12 = 2$.

**Two rules** make life easy:

```math
(a+b)\bmod N = \big((a\bmod N) + (b\bmod N)\big)\bmod N
```

```math
(a\cdot b)\bmod N = \big((a\bmod N)\cdot(b\bmod N)\big)\bmod N
```

So take the remainder after **every** step, and the numbers stay small.

**By hand:** $7^3 \bmod 15$: $\;7^2 = 49 \to 4$, and $4\cdot7 = 28 \to 13$.

---

## **Powers repeat**

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $7^x \bmod 15$ | 1 | 7 | 4 | 13 | **1** | 7 | 4 |

There are only 15 possible remainders, so the list must repeat.

**The order** of $a$ modulo $N$ is the smallest $r>0$ with

```math
a^r \bmod N = 1
```

The order of 7 modulo 15 is **4**. (We need $\gcd(a,N)=1$: no common factor. Otherwise we never come back to 1.)

---

## **Small orders are easy, large orders are hard**

![Powers of 5 modulo 91](images/week09/powers.png)

- The sequence looks random, so you cannot guess where it returns.
- For a number $N$ with 2048 bits, the order can have about 2000 bits. Trying all $x$ would take longer than the age of the universe.
- If you can find the order, you can factor $N$ and break RSA. That is next week.

---

## **Multiplication as a gate**

Take $N = 15$ and 4 qubits for the numbers 0 to 15. Define

```math
U_a|y\rangle = |a\,y \bmod N\rangle
```

It only moves basis states around, and no two states land on the same place. So it is unitary: a **permutation matrix**.

![Cycles of multiplication by 7 and by 4](images/week09/cycle.png)

After $r$ steps every number is back: $U_a^r = I$.

---

## **Eigenvectors of a cycle: the smallest case**

Take $a=4$: $\;1\to4\to1$. The gate swaps $|1\rangle$ and $|4\rangle$, like $X$ swaps $|0\rangle$ and $|1\rangle$. So we know the eigenvectors:

```math
|u_0\rangle = \frac{|1\rangle + |4\rangle}{\sqrt2}\;\;(\lambda = 1), \qquad |u_1\rangle = \frac{|1\rangle - |4\rangle}{\sqrt2}\;\;(\lambda = -1)
```

The phases are $0$ and $\frac12$: multiples of $\frac1r$ with $r = 2$.

**Check yourself:** what is $|u_0\rangle + |u_1\rangle$?

---

## **Eigenvectors of a cycle: the general case**

If $U^r = I$, then $\lambda^r = 1$. So the eigenvalues are steps on the circle (week 7):

```math
\lambda_s = e^{2\pi i\,s/r}, \qquad s = 0, 1, \ldots, r-1
```

The eigenvectors are waves along the cycle:

```math
|u_s\rangle = \frac{1}{\sqrt r}\sum_{k=0}^{r-1} e^{-2\pi i\,sk/r}\,|a^k \bmod N\rangle
```

$U$ moves every term one place forward. That is the same as multiplying by $e^{2\pi i s/r}$.

---

## **The phase knows the order**

```math
\varphi_s = \frac{s}{r}
```

Phase estimation gives us $\varphi_s$, a fraction with the order $r$ in the denominator. For $a = 7$, $N=15$ (by computer):

```text
phases of the eigenvalues: [0.0, 0.25, 0.5, 0.75]
```

**One problem:** to prepare $|u_s\rangle$ we must already know $r$.

---

## **The beautiful trick**

Add all eigenvectors of the cycle. All waves start with $+1$ at $|1\rangle$, and everywhere else they cancel:

```math
\frac{1}{\sqrt r}\sum_{s=0}^{r-1}|u_s\rangle = |1\rangle
```

So just put the number $|1\rangle$ on the target. This is easy!

Each run then picks one eigenvector at random (Part 2), and we read $s/r$ for a **random $s$**. Every $s$ is fine.

```text
the sum of all four is |1>: True
```

---

## **The order-finding circuit**

![The order-finding circuit](images/week09/order-circuit.png)

It is phase estimation with $U_a$ and the target $|1\rangle$.

**The large powers are cheap here.** $U_a^{2^j}$ means "multiply by $a^{2^j}$", and a classical computer finds this number by squaring:

```math
7 \to 7^2 = 4 \to 4^2 = 1 \to 1 \pmod{15}
```

For 2048 bits this takes a few thousand squarings, not $2^{2048}$ multiplications. **This is why order finding is fast.**

---

## **What we read**

![Results of order finding](images/week09/order-histogram.png)

- $r=4$ divides $2^6 = 64$: the peaks are exact.
- $r=6$ does not: the peaks are near $64\cdot s/6$.

---

## **Simulate order finding**

```python
            factor = pow(a, 2 ** (t - 1 - q), N)                 # a^(2^j) by repeated squaring
            gate = qml.QubitUnitary(multiply_gate(factor, N, n), wires=range(t, t + n))
            qml.ctrl(gate, control=q)
```

```text
read  0: 0/64 = 0.000 = 0, 7^1 mod 15 = 7
read 48: 48/64 = 0.750 = 3/4, 7^4 mod 15 = 1
read 32: 32/64 = 0.500 = 1/2, 7^2 mod 15 = 4
read 16: 16/64 = 0.250 = 1/4, 7^4 mod 15 = 1
```

Full code: [examples/09/order-finding.ipynb](examples/09/order-finding.ipynb)

---

## **From the result to the order**

| Read | Fraction | Guess for $r$ | Test $7^r \bmod 15$ |
| --- | --- | --- | --- |
| 16 | $16/64 = 1/4$ | 4 | 1: **correct** |
| 48 | $48/64 = 3/4$ | 4 | 1: **correct** |
| 32 | $32/64 = 1/2$ | 2 | 4: wrong, try again |
| 0 | 0 | none | try again |

- If $s$ and $r$ have a common factor, the fraction gets shorter and we see only a part of $r$.
- The test is easy for a classical computer, so a wrong guess costs nothing. Just run again.

---

## **The same story as in week 7**

Another way to see it: before the inverse QFT, suppose that we measure the target and find the number 4. Then the control holds all $x$ with $7^x \bmod 15 = 4$:

```math
|2\rangle + |6\rangle + |10\rangle + |14\rangle + \cdots
```

This is the state of week 7: a **period** $r=4$ with a random start. The QFT turns it into peaks.

"Find a period" and "estimate a phase" are the same algorithm, seen from two sides.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Order | smallest $r$ with $a^r \bmod N = 1$ |
| Gate | $U_a\vert y\rangle = \vert ay \bmod N\rangle$ is a permutation |
| Eigenvalues | $e^{2\pi i s/r}$ |
| Target | $\vert 1\rangle$ is the sum of all eigenvectors |
| Cheap powers | repeated squaring |
| Result | $s/r$ for a random $s$, then test |

---

## **Exercises**

1. Find the order of 2 modulo 7, modulo 9 and modulo 15 by hand.
2. Compute $3^{20} \bmod 7$ with repeated squaring.
3. Draw the cycles of $U_2$ for $N=15$, starting from 1, 3 and 5. What are their lengths?
4. Write the four eigenvectors for $a=7$, $N=15$. Check by hand that $U|u_1\rangle = i|u_1\rangle$.
5. We read 85 with 8 control qubits, and $N=21$. Which order do you guess?
6. Why is $U_a$ not unitary if $a$ and $N$ have a common factor? Try $a=3$, $N=15$.
7. **Code:** run the notebook for $a=2$, $N=21$ with 9 control qubits. Collect 20 results and find the order.

---

## **AI Tool Demo**

Ask an AI tool to write a function that finds the order of $a$ modulo $N$ on a normal computer.

- Measure the time for $N$ with 10, 20 and 30 bits. How does it grow?
- Ask: *"Can you make it fast for 2048 bits?"* A good tool says that no fast classical method is known.

---

## **Reading**

- Nielsen and Chuang, section 5.3.1 (order finding) and appendix 4 (number theory)

**Next week:** [Shor's algorithm](10a-shor-algorithm.md). From the order to the factors.
