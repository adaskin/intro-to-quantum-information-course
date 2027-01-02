# **Lecture 12a: Grover Search**

*Two mirrors turn a guess into an answer*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Topic | The math we need |
| --- | --- | --- |
| 1 | Search with two mirrors | mean value, reflections |
| 2 | Why $\sqrt N$, and what it means for security | sine, angles |
| 3 | Amplitude amplification ([Lecture 12b](12b-amplitude-amplification.md)) | eigenvalues of a rotation |

**The story so far:** Shor is extremely fast, because his problem has a hidden period.

**Today:** what can we do when a problem has **no** structure at all?

---

# Part 1 – Search with two mirrors

---

## **Problems that are easy to check**

- **A password:** try one, and you know at once if it is right.
- **A timetable:** hard to make, easy to check.
- **A puzzle:** Sudoku, the shortest route below 100 km, a good set of parameters.

We have $N$ possible answers and a function that checks one answer:

```math
f(x) = 1 \text{ if } x \text{ is right}, \qquad f(x) = 0 \text{ if not}
```

Without any other idea, we try one after another: about $N/2$ checks on average. Grover (1996) needs about $\sqrt N$.

---

## **Step 0: ask all at once**

Start with all $N = 2^n$ answers in equal superposition (week 6):

```math
|s\rangle = H^{\otimes n}|0\ldots0\rangle = \frac{1}{\sqrt N}\sum_x |x\rangle
```

If we measure now, we get a random answer. The chance to be right is only $1/N$.

We need to make the amplitude of the right answer **larger**. But a gate must keep the length of the vector, so all the others must become smaller.

---

## **Mirror 1: the oracle marks the answer**

Phase kickback (week 6) turns the check into a sign:

```math
O|x\rangle = (-1)^{f(x)}|x\rangle
```

The right answer gets a minus. Nothing else changes.

If we measure now, we see **no difference**: $(-a)^2 = a^2$. The mark is there, but it is hidden in the sign.

---

## **Mirror 2: reflect at the mean**

Compute the mean $m$ of all amplitudes. Replace every amplitude $a$ by

```math
a \;\to\; 2m - a
```

- What was a little **above** the mean is now a little **below** it.
- What was **far below** the mean is now **far above** it.

![The amplitudes for N = 8 and the answer 5](images/week12/grover-steps.png)

---

## **By hand: four answers**

$N=4$, and the right answer is $x=2$.

| | $x=0$ | $x=1$ | $x=2$ | $x=3$ | mean |
| --- | --- | --- | --- | --- | --- |
| start | $\frac12$ | $\frac12$ | $\frac12$ | $\frac12$ | |
| mirror 1 | $\frac12$ | $\frac12$ | $-\frac12$ | $\frac12$ | $\frac14$ |
| mirror 2: $\frac12 - a$ | 0 | 0 | **1** | 0 | |

**One check, and the answer is certain.** With a normal computer you need up to three checks.

**Check yourself:** do one step for $N=8$. Start with $a = 1$ for all (we leave out the factor $\frac1{\sqrt8}$).

---

## **The second mirror as a circuit**

"Reflect at the mean" is the matrix $D = 2|s\rangle\langle s| - I$. Why?

- $\langle s|\psi\rangle$ adds all amplitudes and divides by $\sqrt N$: this is $\sqrt N\cdot m$.
- So $2|s\rangle\langle s|\psi\rangle$ has the value $2m$ in every place.

Because $|s\rangle = H^{\otimes n}|0\rangle$, we can build it from $H$ gates and a mark on the number 0:

```math
D = H^{\otimes n}\,\big(2|0\rangle\langle0| - I\big)\,H^{\otimes n}
```

The overall sign of this gate does not matter (global phase).

---

## **The whole circuit**

![Grover circuit for three qubits](images/week12/grover-circuit.png)

- **mark 5** is the oracle. In a real problem, this box computes $f(x)$.
- **mark 0** between two layers of $H$ is the second mirror.
- The gate that marks a number is a $Z$ with several controls, and $X$ gates where the number has a 0.

---

## **In PennyLane**

```python
    for _ in range(steps):
        mark(number)                         # mirror 1: the oracle
        for q in range(n): qml.Hadamard(q)
        mark(0)                              # mirror 2: between H gates
        for q in range(n): qml.Hadamard(q)
```

```text
0 steps: probability of 5 = 0.125
1 steps: probability of 5 = 0.781
2 steps: probability of 5 = 0.945
3 steps: probability of 5 = 0.330
```

**Strange:** three steps are worse than two! Why?

Full code: [examples/12/grover.ipynb](examples/12/grover.ipynb)

---

## **A puzzle as an oracle**

Who comes to dinner? A or B must come. B and C do not come together. D comes only with C. C must come.

```python
    return (a or b) and not (b and c) and (not d or c) and c
```

```text
2 solutions, 2 steps
ABCD = 1010  probability 0.473
ABCD = 1011  probability 0.473
```

**A good question:** "If we can build the oracle, why do we still have to search?" Because the oracle **does not know** the answer. It only knows the rules.

---

# Part 2 – Why the square root?

---

## **Look only at two directions**

There are $N$ amplitudes, but all wrong answers always have the same value. So the state lives in a **plane** with two axes:

- $|w\rangle$: all wrong answers together,
- $|r\rangle$: the right answer(s).

```math
|s\rangle = \cos\theta\,|w\rangle + \sin\theta\,|r\rangle, \qquad \sin\theta = \sqrt{\frac{M}{N}}
```

$M$ is the number of right answers. For $N=8$, $M=1$: $\theta = 20.7^\circ$.

---

## **Two mirrors make a rotation**

![The two reflections](images/week12/rotation.png)

- Mirror 1 changes the sign of the $|r\rangle$ part: from $\theta$ to $-\theta$.
- Mirror 2 reflects at $|s\rangle$: from $-\theta$ to $3\theta$.

**Every step turns the vector by $2\theta$.** It is the rotation matrix of week 1. After $k$ steps the angle is $(2k+1)\theta$.

---

## **When do we stop?**

```math
P(\text{right}) = \sin^2\big((2k+1)\theta\big)
```

![Probability for N = 64](images/week12/probability.png)

We want $(2k+1)\theta = 90^\circ$. After this point the vector goes **past** the top, and the chance falls. Grover is like baking a cake: too long is as bad as too short.

---

## **Where the square root comes from**

For large $N$ the angle is small: $\theta \approx \sin\theta = \sqrt{M/N}$. So

```math
k \approx \frac{\pi}{4}\sqrt{\frac{N}{M}}
```

**In one sentence:** the start vector is $\frac{1}{\sqrt N}$ long in the right direction, and each step adds about $\frac{2}{\sqrt N}$. So we need about $\sqrt N$ steps.

| $N$ | One by one (average) | Grover steps |
| --- | --- | --- |
| 64 | 32 | 6 |
| $10^6$ | 500,000 | 785 |
| $10^{12}$ | $5\cdot10^{11}$ | 785,000 |

---

## **The gap grows**

![Number of checks with and without Grover](images/week12/growth.png)

- 100 times more answers: the simple search needs 100 times more checks, Grover only **10** times more.
- For small $N$ there is almost no difference.

---

## **Live simulation: Grover**

![Grover simulator, after the first mirror](images/week12/sim-grover.png)

[Open the Grover simulator](examples/12/grover.html). The left picture shows the vector in the plane. The right one shows all amplitudes.

---

## **Find the best moment**

![Grover simulator, the best moment to measure](images/week12/sim-grover-best.png)

- Press **Next mirror** and watch the two pictures together.
- Go on after the best step. What happens?
- Change the number of solutions from 1 to 4. How does the best number of steps change?

---

## **Can we do better than the square root?**

**No.** Bennett, Bernstein, Brassard and Vazirani proved in 1997: if we can only ask the oracle, every quantum algorithm needs about $\sqrt N$ questions.

What does this mean for hard problems (NP-complete problems, like timetables or routes)?

- With $n$ variables there are $2^n$ answers. Grover needs $2^{n/2}$ steps. This is still **exponential**.
- So superposition alone does not "try all answers at once" and solve everything.
- Good classical methods use the structure of the problem, and they often beat a blind search.

---

## **What does it mean for AES?**

Searching a secret key is a blind search. One Grover step has to run the whole AES. Suppose that one step takes a microsecond:

| Key | Steps | Time |
| --- | --- | --- |
| 56 bits (old DES) | $2\cdot10^{8}$ | 4 minutes |
| 128 bits | $1.4\cdot10^{19}$ | 460,000 years |
| 256 bits | $2.7\cdot10^{38}$ | longer than the age of the universe |

**And Grover does not like teams:** the steps must run one after another. With 100 machines you are only 10 times faster.

So AES stays. People who want to be extra careful use 256-bit keys. Hash functions like SHA-256 stay too.

---

## **Is it a database search?**

Many books say: "Grover searches a phone book." **Be careful.**

- The oracle must read **all** entries in superposition. If the list is normal data, somebody must first load $N$ numbers, and this costs $N$ steps.
- Grover is useful when the check is a **formula** or a **program**, not a list.

**And the clock:** a quantum gate with error correction is much slower than a classical one. A square root is a small advantage, so it pays only for very large and long problems. We do not know yet where this point is.

---

## **Shor and Grover**

| | Shor | Grover |
| --- | --- | --- |
| Problem | hidden period | any problem with a check |
| Speedup | enormous (compared with the best known method) | square root |
| Proof | no proof that a classical computer cannot do it | proven best for blind search |
| Security | RSA and curves must go | longer keys are enough |

---

## **Exercises**

1. Do two Grover steps by hand for $N=8$. Compare with the output of the program.
2. Compute $\theta$ and the best $k$ for $N=16$ with $M=1$, $M=2$ and $M=4$.
3. What happens for $M = N/2$? Draw the vector before and after one step.
4. There is **no** right answer ($M=0$). What do the two mirrors do?
5. Show that $D = 2|s\rangle\langle s| - I$ is unitary.
6. Grover needs 1 hour for a problem on one machine. We have 16 machines and split the answers. How long does it take?
7. **Code:** write the rules of a small timetable (3 lessons, 4 hours) as a check function and search it.

---

## **Reading**

- Nielsen and Chuang, sections 6.1 and 6.6 (search, and why it is optimal)
- L. Grover, [A fast quantum mechanical algorithm for database search](https://arxiv.org/abs/quant-ph/9605043)

**Next part:** [Lecture 12b, amplitude amplification](12b-amplitude-amplification.md)
