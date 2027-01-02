# **Week 15: Review**

*The whole course on one map, with problems to solve*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **Plan for today**

| Part | What | How |
| --- | --- | --- |
| 1 | Five math ideas, one problem each | solve first, then look |
| 2 | Algorithms and security side by side | compare, and choose the right tool |
| 3 | Exam questions | with a pen, without a computer |

For weeks 1–7 there are ten more solved problems in the [midterm review](08-midterm-review.md).

These problems show the **type** of questions. The real exam may be different.

---

## **The map of the course**

![How the topics lead to each other](images/week15/course-map.png)

Everything comes from three ideas: a state is a **vector**, a gate changes **phases**, and a measurement gives a **mean value**.

---

# Part 1 – Five math ideas

---

## **Idea 1: the inner product**

**How similar are two states?** $P = |\langle\phi|\psi\rangle|^2$

| Week | Where it came back |
| --- | --- |
| 1 | the chance that a photon passes a filter |
| 5 | the wrong basis in BB84 gives 50% |
| 12 | the angle between the start and the right answer |
| 13 | the quantum kernel |

**Problem 1.** $|\psi\rangle = \frac{1}{5}\big(3|0\rangle + 4i|1\rangle\big)$. Find the probabilities of $|0\rangle$, of $|{+}\rangle$ and of $|{+}i\rangle = \frac{1}{\sqrt2}(|0\rangle + i|1\rangle)$.

---

## **Solution 1**

$P(0) = \left|\frac35\right|^2 = \mathbf{0.36}$

```math
\langle{+}|\psi\rangle = \frac{3 + 4i}{5\sqrt2}, \qquad P({+}) = \frac{3^2+4^2}{50} = \mathbf{0.5}
```

```math
\langle{+}i|\psi\rangle = \frac{3 + (-i)(4i)}{5\sqrt2} = \frac{7}{5\sqrt2}, \qquad P({+}i) = \frac{49}{50} = \mathbf{0.98}
```

**Do not forget:** the bra is conjugated. So $i$ becomes $-i$.

---

## **Idea 2: the phase**

**You cannot see a phase directly, but $H$ turns it into a probability.**

| Week | Where it came back |
| --- | --- |
| 2 | interference |
| 6 | kickback writes $(-1)^{f(x)}$ |
| 7, 9 | clock hands, QFT, phase estimation |
| 12 | the mark of the oracle |

**Problem 2.** Start with $|0\rangle$. Apply $H$, then the gate $P(\varphi)$ that multiplies $|1\rangle$ by $e^{i\varphi}$, then $H$ again. Find $P(0)$ for $\varphi = \frac\pi3$.

---

## **Solution 2**

```math
|0\rangle \to \frac{|0\rangle+|1\rangle}{\sqrt2} \to \frac{|0\rangle+e^{i\varphi}|1\rangle}{\sqrt2} \to \frac{1+e^{i\varphi}}{2}|0\rangle + \frac{1-e^{i\varphi}}{2}|1\rangle
```

```math
P(0) = \left|\frac{1+e^{i\varphi}}{2}\right|^2 = \frac{1+\cos\varphi}{2} = \cos^2\frac\varphi2
```

For $\varphi = \frac\pi3$: $\;\cos^2 30^\circ = \mathbf{\frac34}$.

This is phase estimation with **one** control qubit.

---

## **Idea 3: eigenvalues and eigenvectors**

**Directions that a matrix only stretches:** $M|v\rangle = \lambda|v\rangle$

| Week | Where it came back |
| --- | --- |
| 3 | the possible results of a measurement |
| 6, 9 | kickback and phase estimation read an eigenvalue |
| 12 | the rotation of Grover |
| 13 | the smallest eigenvalue (VQE) |

**Problem 3.** $M = \begin{bmatrix}1&2\cr2&1\end{bmatrix}$. Find the eigenvalues and eigenvectors. Compute $\langle M\rangle$ for $|0\rangle$ in two ways. What is the smallest possible $\langle M\rangle$?

---

## **Solution 3**

$\det(M - \lambda I) = (1-\lambda)^2 - 4 = 0$, so $1 - \lambda = \pm2$: $\;\lambda = \mathbf{3}$ and $\lambda = \mathbf{-1}$.

Eigenvectors: $|{+}\rangle$ for 3, $|{-}\rangle$ for $-1$. (Check: $M$ times $(1,1)$ is $(3,3)$.)

- **First way:** $\langle0|M|0\rangle$ is the top left number: **1**.
- **Second way:** $|0\rangle$ is half $|{+}\rangle$ and half $|{-}\rangle$: $\;\frac12\cdot3 + \frac12\cdot(-1) = \mathbf{1}$.

The smallest mean is the smallest eigenvalue, **$-1$**, for the state $|{-}\rangle$. VQE would find this state.

---

## **Idea 4: the tensor product**

**Two systems: multiply everything with everything.** $n$ qubits need $2^n$ numbers.

| Week | Where it came back |
| --- | --- |
| 4 | Bell states, CHSH |
| 5 | teleportation, what Bob sees alone |
| 7 | the QFT output is a product |
| 11 | the code $\alpha\vert000\rangle+\beta\vert111\rangle$ |

**Problem 4.** Start with $|10\rangle$. Apply $H$ on the first qubit, then CNOT (first qubit is the control). Is the result entangled? What does one qubit alone look like?

---

## **Solution 4**

```math
|10\rangle \to \frac{|0\rangle-|1\rangle}{\sqrt2}\otimes|0\rangle = \frac{|00\rangle - |10\rangle}{\sqrt2} \to \frac{|00\rangle - |11\rangle}{\sqrt2}
```

**Test:** for $a|00\rangle+b|01\rangle+c|10\rangle+d|11\rangle$, a product state has $ad = bc$. Here $ad = -\frac12$ and $bc = 0$. So it is **entangled**.

**One qubit alone:** $\rho = \frac12|0\rangle\langle0| + \frac12|1\rangle\langle1|$, a fair coin in every basis. The minus sign is only visible with **both** qubits.

---

## **Idea 5: counting on a clock**

**Only the remainder matters.** Powers repeat, and the period is the order.

| Week | Where it came back |
| --- | --- |
| 6 | XOR is addition modulo 2 |
| 9 | the order of $a$ modulo $N$ |
| 10 | RSA, Diffie-Hellman |
| 11 | learning with errors |

**Problem 5.** Factor $N=21$ with $a=10$. Then try $a = 5$. What goes wrong?

---

## **Solution 5**

Powers of 10 modulo 21: $\;10, 16, 13, 4, 19, \mathbf{1}$. So $r=6$ and $a^{r/2} = 10^3 \to 13$.

```math
\gcd(13-1,\,21) = \mathbf{3}, \qquad \gcd(13+1,\,21) = \mathbf{7}
```

Powers of 5: $\;5, 4, 20, 16, 17, \mathbf{1}$. Again $r=6$, but $5^3 \to 20 = N-1$.

```math
\gcd(19,\,21) = 1, \qquad \gcd(21,\,21) = 21
```

No factor. This is the bad case: choose another $a$.

---

# Part 2 – Algorithms and security

---

## **All algorithms on one page**

| Algorithm | Question | Trick | Quantum cost | Classical cost |
| --- | --- | --- | --- | --- |
| Deutsch-Jozsa | constant or balanced? | kickback | 1 | $2^{n-1}+1$ |
| Bernstein-Vazirani | which hidden string? | kickback | 1 | $n$ |
| Phase estimation | which eigenvalue? | kickback, QFT | $2^t$ uses of $U$ | depends |
| Shor | which order, which factors? | phase estimation | about $n^3$ gates | no fast way known |
| Grover | which $x$ passes the test? | two mirrors | $\sqrt N$ | $N/2$ |
| VQE, QAOA | what is the best value? | training | not known | good heuristics |

**The first two** are examples for learning (classical: to be certain). **Shor** has a large speedup, **Grover** a small one that is proven.

---

## **The pattern behind all of them**

1. **Superposition:** $H$ on every qubit.
2. **Write phases:** an oracle, a controlled gate, a cost.
3. **Interference:** $H$, inverse QFT, or a mirror. Wrong answers cancel.
4. **Measure**, and check the result with a normal computer.

Step 1 alone is useless: a measurement gives one random value. **Step 3 is where the work happens.**

---

## **Security on one page**

| System | Based on | With a large quantum computer |
| --- | --- | --- |
| RSA, Diffie-Hellman, curves | hidden period | broken (Shor) |
| AES, hash functions | no structure | a little weaker (Grover), use 256 bits |
| ML-KEM, ML-DSA | lattices, LWE | believed safe |
| SLH-DSA | hash functions | believed safe |
| QKD | physics | safe, needs special hardware |

**Key exchange first:** data that is recorded today can be opened later. If $x + y > z$, we are already late.

---

## **Which tool?**

| Problem | Your choice |
| --- | --- |
| 1. Find the energy of a small molecule | ? |
| 2. A function repeats with an unknown period | ? |
| 3. Try all keys of a lock with $10^{12}$ keys | ? |
| 4. Two banks with a fibre between them need keys | ? |
| 5. Classify photos of cats | ? |
| 6. A web server must be safe in 2040 | ? |
| 7. Keep one qubit alive for an hour | ? |

Discuss with your neighbour for five minutes.

---

## **Our answers**

1. VQE, or phase estimation when error correction exists.
2. QFT, as in Shor.
3. Grover: about 785,000 steps. But compare the speed of the clocks.
4. Post-quantum key exchange. QKD is possible too, if the fibre is short enough.
5. A **classical** neural network.
6. ML-KEM, today in a hybrid with an elliptic curve. AES-256 for the data.
7. Error correction, for example a surface code.

Number 5 is not a joke. To say "no quantum computer here" is also a result of this course.

---

# Part 3 – Exam questions

---

## **Short questions (1)**

1. True or false: $Z$ changes $|{+}\rangle$ to $|{-}\rangle$.
2. Is $\frac12|0\rangle + \frac i2|1\rangle$ a valid state?
3. Write the binary fraction $0.1011$ as a decimal number.
4. Grover with $N=256$ and one solution: how many steps?
5. Three copies with $p = 0.05$: what is the error after the majority vote?
6. RSA with $n=55$, $e=7$: find $d$ and encrypt $m=2$.
7. Diffie-Hellman with $P=17$, $g=3$, $a=4$, $b=5$: find the shared key.

---

## **Short questions (2)**

8. LWE with $q=17$ and one secret number $s=2$. Alice gets $u=6$, $v=4$. Which bit is it?
9. Which of these does Shor break: AES-256, RSA-2048, SHA-256, ECDSA?
10. True or false: quantum computers solve NP-complete problems in polynomial time.
11. Why can Alice and Bob find a spy in BB84? Two sentences.
12. True or false: quantum machine learning is proven to be better on real data.
13. Why does a code with many qubits help only if the gates are good enough?
14. Why can we not run Shor for RSA-2048 today?

---

## **Short answers (1–7)**

1. True.
2. No. $\frac14+\frac14 = \frac12$, but the sum must be 1.
3. $\frac12 + \frac18 + \frac1{16} = 0.6875$
4. $\frac\pi4\cdot16 \approx 12.6$, so 12 steps.
5. $3\cdot0.05^2\cdot0.95 + 0.05^3 = 0.00725$
6. $\varphi = 40$ and $7\cdot23 = 161 = 4\cdot40+1$, so $d=23$. And $c = 2^7 = 128 \to 18$.
7. $A = 3^4 \to 13$, $B = 3^5 \to 5$. The key is $5^4 \to 13$, and also $13^5 \to 13$.

---

## **Short answers (8–14)**

8. $4 - 12 = -8 \to 9$. This is near 8 (half of the clock), so the bit is **1**.
9. RSA-2048 and ECDSA.
10. False: no such algorithm is known, and most experts do not expect one. Grover gives only a square root.
11. Eve must measure in a random basis, and a wrong basis changes the photon. So she causes 25% errors in the bits that Alice and Bob compare.
12. False. In careful tests, tuned classical models are as good or better.
13. Above the threshold, every new qubit brings more errors than the code can repair.
14. We need about a million noisy qubits (or fewer with new codes), and they must work for days. Good gates exist, but not this size.

---

## **About last year's final**

[exams/final.pdf](exams/final.pdf) is a good practice. Two notes:

- **Last question (error correction):** the solution says that gate errors are above the threshold. Since 2024 there are experiments **below** it (week 11). Today the main problem is the **number** of good qubits.
- The course had another order last year, and post-quantum security was shorter.

All numbers of today: [examples/15/check-answers.ipynb](examples/15/check-answers.ipynb)

---

## **How to prepare**

1. Draw the map of the course from memory.
2. For each algorithm: say the four steps of the pattern in your own words.
3. Solve the five problems of Part 1 again, with other numbers.
4. Read the "Summary" slide of every week.
5. Ask an AI tool for **new questions**, not for answers. Solve them, and let it check your steps. It can be wrong, so check with the code.

**Good luck!**
