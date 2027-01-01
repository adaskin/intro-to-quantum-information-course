# **Lecture 10a: Shor's Algorithm**

*A quantum computer finds a period, and a large number falls apart*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Topic | The math we need |
| --- | --- | --- |
| 1 | From the order to the factors | common divisors, remainders |
| 2 | The whole algorithm and its cost | continued fractions |
| 3 | RSA and elliptic curves ([Lecture 10b](10b-rsa-public-key-crypto.md)) | inverse modulo $n$ |

**Last week:** a quantum computer can find the order $r$ of $a$ modulo $N$, the smallest $r>0$ with $a^r \bmod N = 1$.

**Today:** why anybody cares.

---

# Part 1 – From the order to the factors

---

## **Multiplying is easy, factoring is hard**

- $47 \cdot 59 = 2773$: you can do it on paper in a minute.
- $2773 = \;?\cdot?$ You have to try many numbers.

For numbers with 2048 bits (617 decimal digits), multiplication takes microseconds. Nobody knows how to factor such a number with normal computers.

**Much of the security of the internet was built on this difference.**

In 1994 Peter Shor showed that a quantum computer can factor fast.

---

## **The records of classical computers**

![Largest RSA numbers factored with classical computers](images/week10/classical-records.png)

The RSA numbers are public puzzles. RSA-250 took about 2700 years of computer time (one core) in 2020.

---

## **Recap: the greatest common divisor**

$\gcd(a, b)$ is the largest number that divides both. **Euclid's method** is more than 2000 years old and very fast: replace the larger number by the remainder.

$\gcd(91, 35)$:

```math
91 = 2\cdot35 + 21, \qquad 35 = 1\cdot21 + 14, \qquad 21 = 1\cdot14 + 7, \qquad 14 = 2\cdot7 + 0
```

The last remainder before 0 is the answer: **7**.

**This is the important fact:** you do not need the factors to compute a gcd. It is fast even for thousands of digits.

---

## **The idea: find a square root of 1**

Suppose that we have a number $x$ with $x^2 \bmod N = 1$. Then

```math
x^2 - 1 = (x-1)(x+1) \quad\text{is a multiple of } N
```

If $x$ is **not** just $1$ or $N-1$, then $N$ divides neither $(x-1)$ nor $(x+1)$ alone. So each of them holds **a part** of $N$.

**Example:** $N = 15$ and $x=4$: $\;16 \bmod 15 = 1$.

```math
\gcd(4-1,\,15) = 3, \qquad \gcd(4+1,\,15) = 5
```

---

## **The order gives us this x**

If $r$ is even, then

```math
a^r = \left(a^{r/2}\right)^2 = 1 \pmod N \qquad\Rightarrow\qquad x = a^{r/2}
```

**For $N=15$, $a=7$:** the order is $r=4$, so $x = 7^2 \bmod 15 = 4$. Factors: 3 and 5.

**For $N=21$, $a=2$:** the order is $r=6$, so $x = 2^3 = 8$.

```math
\gcd(7,\,21) = 7, \qquad \gcd(9,\,21) = 3
```

---

## **When it does not work**

| Problem | Example | What to do |
| --- | --- | --- |
| $r$ is odd | $N=21$, $a=4$: $r=3$ | choose another $a$ |
| $a^{r/2} = N-1$ | $N=15$, $a=14$: $r=2$, $x = 14$ | choose another $a$ |

In the second case $x+1 = N$, and the gcd gives only 15 and 1.

**How often does this happen?** If $N$ is odd and has at least two different prime factors, then at least half of all $a$ are good.

**Check yourself:** for $N=15$, why is $x = a^{r/2}$ never equal to 1?

---

## **In Python**

```python
    half = pow(a, r // 2, N)
    return gcd(half - 1, N), gcd(half + 1, N)
```

```text
N =  15: 6 of 7 values of a work (86%)
N =  21: 6 of 11 values of a work (55%)
N =  35: 18 of 23 values of a work (78%)
N = 221: 174 of 191 values of a work (91%)
```

Full code: [examples/10/shor.ipynb](examples/10/shor.ipynb)

---

# Part 2 – The whole algorithm

---

## **Five steps, one of them quantum**

![The steps of Shor's algorithm](images/week10/shor-steps.png)

1. Choose a random $a$ between 2 and $N-1$.
2. If $\gcd(a,N) > 1$, we are lucky: this is a factor.
3. **Quantum:** run phase estimation with the gate $U_a$ and read a number $k$.
4. Find the order $r$ from $k$, and test it.
5. If $r$ is even and $a^{r/2} \ne N-1$, compute the two gcds. If not, go back to step 1.

---

## **What the quantum computer returns**

![Peaks for N = 21](images/week10/period-21.png)

$N = 21$, $a=2$, nine control qubits, so $Q = 2^9 = 512$. The order is 6, but **we do not know this yet**. We see only one number per run, for example $k = 427$.

```math
\frac{k}{Q} = \frac{427}{512} = 0.834 \approx \frac{s}{r}
```

Which fraction with a small denominator is it?

---

## **Recap: a simple fraction near a number**

Take the whole part, turn the rest upside down, and repeat. This is Euclid's method again.

```math
\frac{427}{512} = \cfrac{1}{1 + \cfrac{85}{427}} = \cfrac{1}{1 + \cfrac{1}{5 + \cfrac{2}{85}}}
```

The rest $\frac{2}{85}$ is small, so drop it:

```math
\frac{427}{512} \approx \cfrac{1}{1 + \cfrac15} = \frac56
```

So we guess $r = 6$. Test: $2^6 = 64$ and $64 \bmod 21 = 1$. **Correct.**

---

## **Continued fractions**

Stopping after each step gives a list of better and better fractions:

```text
427/512 = 0.834  best fractions: 0, 1, 5/6, 211/253, 427/512
```

We know that $r < N = 21$. So we take the last fraction with a denominator below 21: $\frac56$.

**How many control qubits?** Two fractions with denominators below $N$ are at least $\frac1{N^2}$ apart. To see the right one, we need $Q > N^2$: **twice as many control qubits as bits of $N$**. Python does the rest:

```python
        r = Fraction(k, Q).limit_denominator(N - 1).denominator
```

---

## **Run it**

Our program simulates the quantum step with the FFT, so it works only for small numbers.

```text
N = 15: a = 8, read k = 192 of 256, r = 4, factors (3, 5), quantum runs: 1
N = 21: a = 2, read k = 853 of 1024, r = 6, factors (7, 3), quantum runs: 1
N = 35: a = 26, read k = 686 of 4096, r = 6, factors (5, 7), quantum runs: 3
N = 91: a = 72, read k = 6827 of 16384, r = 12, factors (7, 13), quantum runs: 1
average number of quantum runs for N = 91: 3.805
```

A few runs are enough. They fail if $s$ and $r$ have a common factor, or if $a$ is a bad choice. We always know it, because **testing a factor is easy**.

---

## **How fast is it?**

Let $n$ be the number of bits of $N$.

| Method | Steps | $n=2048$ |
| --- | --- | --- |
| Try all divisors | about $2^{n/2}$ | $2^{1024}$ |
| Best classical method (number field sieve) | grows faster than any power of $n$ | far beyond today |
| Shor | about $n^3$ gates | about $10^{10}$ |

The expensive part is not the QFT. It is the arithmetic: computing $a^x \bmod N$ with quantum gates.

**Honest note:** we have no proof that fast classical factoring is impossible. Nobody has found a way, and many have tried.

---

## **Ten billion gates need very good qubits**

A gate of today fails about once in 1000 times. A circuit with $10^{10}$ gates would fail for sure.

The way out is **error correction**: many noisy qubits work together as one good qubit. This is the topic of next week, and it makes the machine much larger.

| | Number of qubits |
| --- | --- |
| Good ("logical") qubits for $n = 2048$ | a few thousand |
| Noisy ("physical") qubits | see the next slide |

---

## **The estimates are falling**

![Estimates of the number of noisy qubits for RSA-2048](images/week10/qubit-estimates.png)

These are **calculations on paper**, not machines. Most of the progress comes from better algorithms and codes. Compare them with care: they make different assumptions about the hardware.

---

## **Where are the experiments?**

- 2001: $N = 15$ with seven nuclear spins in a molecule.
- 2012: $N = 21$ with photons.
- Since then there are many claims of larger numbers. Most of them use special numbers, or use the answer to make the circuit smaller. A [paper of 2025](https://eprint.iacr.org/2025/1237) repeats such "records" with an old home computer, an abacus and a dog.

**So no quantum computer threatens your bank today.** But data that is stored today may still be secret in 15 years. We come back to this next week.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Goal | find $x$ with $x^2 \bmod N = 1$, $x \ne 1, N-1$ |
| From the order | $x = a^{r/2}$, factors $\gcd(x\pm1, N)$ |
| Quantum part | order finding: phase estimation with $U_a$ |
| From $k$ to $r$ | continued fraction of $k/Q$ |
| Cost | about $n^3$ gates, a few runs |
| Problem | needs error correction, so many more qubits |

---

## **Exercises**

1. Compute $\gcd(221, 91)$ with Euclid's method.
2. Factor 15 with $a=2$ and with $a=11$. Show all steps.
3. Factor 35 with $a=2$. (The order is 12.)
4. We read $k = 171$ with $Q=512$ and $N=21$. Find the fraction. Which order do you guess, and is it correct?
5. Why must we test $\gcd(a,N)$ first? What happens with $U_a$ if $a$ and $N$ have a common factor?
6. Shor does not work for $N = 9$ or for even $N$. Find a fast classical way for numbers like $2m$ and $p^k$.
7. **Code:** use fewer control qubits in the notebook. When does the algorithm start to fail?

---

## **AI Tool Demo**

Ask an AI tool: *"Has a quantum computer factored a number with 48 bits?"*

- Ask for the source, and open it.
- Which method was used? Was it Shor's algorithm?
- How many qubits would Shor need for this number?

---

## **Reading**

- Nielsen and Chuang, section 5.3.2 (factoring)
- C. Gidney, [How to factor 2048 bit RSA integers with less than a million noisy qubits](https://arxiv.org/abs/2505.15917) (the first pages)
- [RSA numbers and their records](https://en.wikipedia.org/wiki/RSA_numbers)

**Next part:** [Lecture 10b, RSA and elliptic curves](10b-rsa-public-key-crypto.md)
