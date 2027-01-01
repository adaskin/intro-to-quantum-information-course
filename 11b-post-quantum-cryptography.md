# **Lecture 11b: Post-Quantum Cryptography**

*New locks for normal computers that a quantum computer cannot open*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 2 – Lattices and learning with errors

---

## **What are we looking for?**

Shor breaks RSA, Diffie-Hellman and elliptic curves because they have a **hidden period** (week 10).

So we need a math problem that

1. is easy with a secret and hard without it,
2. has no period that Shor can use,
3. runs on **normal** computers and phones.

This is **post-quantum cryptography** (PQC). Everything in it is classical software. Only the attacker has a quantum computer.

---

## **New problems can also fail**

| Family | Hard problem | What happened |
| --- | --- | --- |
| Lattices | find a near lattice point | main choice today |
| Hash functions | find an input for an output | oldest and most trusted |
| Codes | repair a random code | trusted since 1978, large keys |
| Many equations | solve quadratic equations | Rainbow [broken in 2022](https://eprint.iacr.org/2022/214): "a weekend on a laptop" |
| Maps between curves | find a path | SIKE [broken in 2022](https://spectrum.ieee.org/quantum-safe-encryption-hacked): about one hour on one core |

The last two were broken by **normal** computers. We have no proof that a problem is hard. We trust it after many people have tried for many years.

---

## **Recap: a lattice**

Take two vectors $\vec b_1$ and $\vec b_2$. Week 1: all combinations $x\vec b_1 + y\vec b_2$ with **real** numbers fill the plane.

Now use only **whole** numbers $x$ and $y$. We get a grid of points: a **lattice**.

![One lattice, two bases](images/week11/lattice.png)

Both pictures show the **same** lattice. The left basis is easy to use. The right one is hard to use.

---

## **The hard problem**

**Closest vector problem:** here is a point (the ×). Which lattice point is the nearest?

- With a **good** basis: write the point in this basis and round the two numbers. Done.
- With a **bad** basis: rounding gives a wrong point, far away.
- In 2 dimensions, you can find a good basis by hand. In **500 or more** dimensions, nobody knows a fast way, with or without a quantum computer.

**The plan:** the good basis is the private key, and the bad basis is the public key.

---

## **An old friend: linear regression**

You know this problem from machine learning. We have data $A$ and results $\vec b$, and we look for the weights $\vec s$:

```math
\vec b = A\vec s + \vec e, \qquad \vec e = \text{small errors}
```

Least squares finds $\vec s$ in a moment, even with errors.

**One small change makes it hard: put it on a clock.**

```math
\vec b = A\vec s + \vec e \pmod q
```

This is **learning with errors** (LWE), by Oded Regev, 2005.

---

## **Try it**

![Least squares without and with the remainder](images/week11/least-squares.png)

```text
secret s:              [40 15 55 51 47 63 22 33]
least squares, line:   [40 15 55 51 47 63 22 33]
least squares, clock:  [0 0 0 0 0 0 0 0]
```

200 equations for 8 unknown numbers, $q = 97$. With the clock, least squares learns **nothing**.

---

## **Why is it hard?**

| | Without errors | With errors |
| --- | --- | --- |
| **On a line** | easy: solve the equations | easy: least squares |
| **On a clock** | easy: solve them with remainders | **hard** |

- Least squares needs "a little more input gives a little more output". On the clock, 96 and 0 are neighbours, and this breaks.
- Elimination adds many equations. So the small errors add up, and soon they go around the whole clock.

**The link to lattices:** all the points $A\vec s \bmod q$ form a lattice, and $\vec b$ is a point **near** one of them. To find $\vec s$ is to find the closest lattice point.

---

## **Encrypt one bit: the keys**

Small numbers: $q = 17$, two unknowns, four equations. Secret: $\vec s = (3, 5)$.

| Row of $A$ | $3x+5y$ | mod 17 | error | public $b$ |
| --- | --- | --- | --- | --- |
| $(2, 7)$ | 41 | 7 | $+1$ | **8** |
| $(11, 4)$ | 53 | 2 | $-1$ | **1** |
| $(6, 13)$ | 83 | 15 | $+1$ | **16** |
| $(9, 1)$ | 32 | 15 | $0$ | **15** |

**Public key:** the rows of $A$ and the numbers $b$. **Private key:** $\vec s$. The errors are forgotten.

---

## **Encrypt one bit: send and read**

**Bob sends the bit 1.** He adds some random rows, here rows 1 and 3. For a 1 he also adds half of the clock, $\lfloor 17/2\rfloor = 8$:

```math
\vec u = (2+6,\; 7+13) = (8, 3), \qquad v = 8 + 16 + \mathbf{8} = 32 \to 15
```

**Alice** knows $\vec s$ and subtracts:

```math
v - \vec u\cdot\vec s = 15 - (24 + 15) = -24 \to 10 \pmod{17}
```

Is 10 nearer to **0** or to **8**? To 8, so the bit is **1**. The difference of 2 comes from the two errors.

---

## **Why does it work?**

```math
v - \vec u\cdot\vec s \;=\; \underbrace{(\text{sum of the small errors})}_{\text{near } 0} \;+\; \text{bit}\cdot\frac q2
```

- **Alice** removes $\vec u\cdot\vec s$. Only small errors are left, so she sees the bit.
- **Eve** sees random numbers. To remove $\vec u\cdot\vec s$ she needs $\vec s$.
- The errors must be **small enough** for Alice and **large enough** against Eve.

**Check yourself:** what does Alice compute if Bob sends the bit 0 with the same rows?

---

## **In Python**

```python
    return A[rows].sum(axis=0) % q, (b[rows].sum() + bit * (q // 2)) % q
```

```python
    rest = (v - u @ secret) % q                  # small error + bit * 48
    return int(q // 4 < rest < 3 * q // 4)       # far from 0 on the clock?
```

```text
sent: qubit  received: qubit
numbers sent per bit: 9
```

It works, but it sends 9 numbers for one bit. Real systems are much better.

Full code: [examples/11/lwe.ipynb](examples/11/lwe.ipynb)

---

## **From our toy to ML-KEM**

| | Our toy | ML-KEM-768 |
| --- | --- | --- |
| Clock $q$ | 97 | 3329 |
| Unknown numbers | 8 | 768 |
| Numbers are | single numbers | blocks of 256 (polynomials) |
| Sends | one bit | a key of 256 bits |
| Public key | 180 numbers | 1184 bytes |

The blocks make keys small and the computation fast (with a Fourier transform for whole numbers, week 7!).

But the blocks also add **structure**, and an attacker can look for ways to use it. We come back to this.

---

## **Can an AI learn it?**

LWE is a **learning** problem by name. A small neural network in our notebook tries it:

```text
training loss 0.06, test loss 0.92, loss of always guessing zero: 0.50
```

It remembers the training rows, but it does not find the rule.

Researchers try this with large models. [SALSA](https://arxiv.org/abs/2207.04785) (2022) uses transformers and finds secrets in **small and easy** cases. It does not threaten the real parameters. A good topic for a project!

---

# Part 3 – The new standards

---

## **The standards**

| Name | Use | Based on | Status |
| --- | --- | --- | --- |
| **ML-KEM** (FIPS 203) | share a key | lattices | final, August 2024 |
| **ML-DSA** (FIPS 204) | signature | lattices | final, August 2024 |
| **SLH-DSA** (FIPS 205) | signature | only hash functions | final, August 2024 |
| **FN-DSA** (Falcon) | small signature | lattices | announced, not final |
| **HQC** | share a key | codes | chosen in 2025, not final |

NIST (USA) started an open competition in 2016 with 69 accepted proposals. Everybody could attack them, and most of them fell or were dropped.

Why five? **If one family breaks, we need another one.**

---

## **The price: more bytes**

![Sizes of keys and signatures](images/week11/sizes.png)

- The new systems are **fast**. The computation is not the problem.
- The keys and signatures are larger. This matters for small devices, for radio links and for certificates.

---

## **Harvest now, decrypt later**

Somebody can record your traffic **today** and open it when a quantum computer exists. Ask three questions:

- $x$: how many years must the data stay secret?
- $y$: how many years do we need to change our systems?
- $z$: how many years until a large quantum computer?

```math
\text{If } x + y > z, \text{ we are already late.}
```

**Example:** medical data, $x = 20$; a hospital needs $y = 5$ years. Then even $z = 20$ is too early.

Nobody knows $z$. But we know $x$ and $y$.

---

## **The dates**

NIST published these dates on [30 December 2026](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition). They are earlier than the dates before.

| System | Deprecated | Disallowed |
| --- | --- | --- |
| Curves below 384 bits (P-256, Ed25519) | now | after 2027 |
| RSA-2048 and larger, P-384 | after 2028 | planned after 2032 |
| AES, SHA-2 (256 bits or more), SHA-3 | stay | stay |

**Deprecated:** you may still use it, but you should leave it. **Disallowed:** do not protect anything new with it.

These rules are for the US government, but many companies and countries look at them.

**Before you use this table, open the link.** The dates changed twice in the last three months of 2026.

---

## **News: an attack on lattices?**

In November 2026 researchers at Anthropic published a new quantum algorithm for lattices with a special block structure.

- It is fast only if the number of blocks is **small**, and even then the cost is enormous. The known analysis says that it does **not** break ML-KEM or ML-DSA.
- It gives nothing for lattices without structure, and nothing for normal computers.
- The [review by independent experts](https://cirg.org/statements/1/) and [NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) say: continue to change to the new systems, and go faster.

**What we learn:** this is a young field. Do not build a system that cannot change its algorithm.

---

## **It is already in your browser**

- About **73%** of the web connections that Cloudflare sees from people used post-quantum key exchange at the end of 2026 ([report](https://blog.cloudflare.com/radar-2026-year-in-review/)).
- Most of them use a **hybrid**: an elliptic curve **and** ML-KEM together. An attacker must break both.
- Key exchange is changing fast. Signatures and certificates are slower.

**Look at it yourself:** in the developer tools of your browser, open the security tab. Can you find `X25519MLKEM768`?

---

## **PQC or QKD?**

| | PQC | QKD (week 5) |
| --- | --- | --- |
| Needs | a software update | special hardware and a fibre or satellite link |
| Distance | everywhere | limited |
| Safety from | a hard math problem | physics (and good devices) |
| Signatures | yes | no, it needs them from somewhere else |
| Used by | everybody | a few special networks |

For most users the answer is PQC. Many security agencies say the same.

---

## **How does a company change?**

1. **Make a list.** Where do we use RSA and curves? (This is the longest step.)
2. **Start with key exchange** for data that must stay secret for many years.
3. **Use hybrids** while we learn to trust the new systems.
4. **Plan the slow things:** cars, machines, smart cards, root certificates.
5. **Be agile:** make it easy to change the algorithm again.

---

## **Discussion**

Choose one: a bank, a hospital, a car maker, our university.

- Which data must stay secret for more than 10 years?
- Which devices cannot get a software update?
- What would you change first, and why?

Five minutes in groups, then one sentence from each group.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Lattice | whole-number combinations of basis vectors |
| LWE | linear regression on a clock, with small errors |
| Encryption | hide a bit as half a turn, remove the secret, look: near 0 or not? |
| Standards | ML-KEM for keys, ML-DSA and SLH-DSA for signatures |
| Why now | $x + y > z$: recorded data waits |
| Advice | hybrids, and systems that can change |

---

## **Exercises**

1. Draw the lattice with $\vec b_1 = (2,1)$ and $\vec b_2 = (1,2)$. Find a second basis of the same lattice.
2. Repeat the encryption by hand: send the bit 0 with rows 2 and 4.
3. In the small example, how large may the sum of the errors be before Alice reads a wrong bit?
4. Without errors: find $\vec s$ from $(1,2)\cdot\vec s = 13$ and $(3,1)\cdot\vec s = 14 \pmod{17}$.
5. Your data must stay secret for 12 years, and the change takes 4 years. For which $z$ are you late?
6. SLH-DSA has large signatures. Name a use where this is no problem, and one where it is.
7. **Code:** make the errors larger in the notebook until wrong bits appear. Plot the number of wrong bits.

---

## **AI Tool Demo**

Ask an AI tool: *"By which date must RSA-2048 be replaced?"*

- Does it give the dates from this lecture, or older ones?
- Ask for the source and compare it with the NIST page.
- What do you learn about questions where the answer changed a few weeks ago?

---

## **Reading**

- O. Regev, [The learning with errors problem](https://cims.nyu.edu/~regev/papers/lwesurvey.pdf) (the first pages)
- NIST, [Timelines for the transition](https://csrc.nist.gov/projects/crypto-transitions/timelines)
- Cloudflare, [articles on post-quantum cryptography](https://blog.cloudflare.com/tag/post-quantum/)

**Next week:** [Grover search](12a-grover-search.md). What can a quantum computer do when there is **no** structure?
