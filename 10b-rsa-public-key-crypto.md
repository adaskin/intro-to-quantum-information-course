# **Lecture 10b: Public-Key Cryptography**

*What exactly does Shor's algorithm break?*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 3 – RSA, key exchange and elliptic curves

---

## **Two kinds of cryptography**

| | Secret key | Public key |
| --- | --- | --- |
| Keys | both sides have the same key | a public one and a private one |
| Like | a door with one key | an open padlock that you give to everybody |
| Examples | AES | RSA, Diffie-Hellman, elliptic curves |
| Speed | very fast | slow |
| Used for | the data | sharing the AES key, signatures |

When you open a web page with `https`, public-key cryptography shares a key in the first milliseconds. Then AES encrypts the rest.

**The problem of week 5 again:** how do we share the first key?

---

## **Recap: dividing in clock arithmetic**

$3\cdot7 = 21$ and $21 \bmod 20 = 1$. So modulo 20, the number 7 is the **inverse** of 3:

```math
3^{-1} = 7 \pmod{20}
```

- "Divide by 3" means "multiply by 7".
- It exists only if the two numbers have no common factor.
- Euclid's method finds it fast. In Python: `pow(3, -1, 20)`.

**Check yourself:** what is the inverse of 9 modulo 20?

---

## **RSA: making the keys**

Choose two secret primes $p$ and $q$.

| Step | Small example |
| --- | --- |
| $n = p\cdot q$ | $3\cdot11 = 33$ |
| $\varphi = (p-1)(q-1)$ | $2\cdot10 = 20$ |
| choose $e$ with $\gcd(e,\varphi)=1$ | $e = 3$ |
| $d = e^{-1} \bmod \varphi$ | $d = 7$ |

**Public:** $n=33$ and $e=3$. Everybody may know them.

**Private:** $d=7$. Also $p$, $q$ and $\varphi$ must stay secret.

---

## **RSA: using the keys**

```math
\text{encrypt: } c = m^e \bmod n \qquad\qquad \text{decrypt: } m = c^d \bmod n
```

**By hand:** the message is $m=4$.

```math
c = 4^3 = 64 \to 31 \pmod{33}
```

```math
31^7 = (-2)^7 = -128 \to 4 \pmod{33}
```

(31 is the same as $-2$ on this clock. This makes the work easy.)

---

## **Why does it come back?**

**Euler's theorem:** if $m$ and $n$ have no common factor, then $m^{\varphi} = 1 \pmod n$.

We chose $d$ such that $e\,d = 1 + k\varphi$ for some whole number $k$. So

```math
c^d = m^{ed} = m^{1+k\varphi} = m\cdot\left(m^{\varphi}\right)^k = m \pmod n
```

Around the clock $k$ times, and one step more.

To find $d$ you need $\varphi$, and to find $\varphi$ you need $p$ and $q$. **So whoever can factor $n$ can break RSA.**

---

## **Breaking a small RSA key**

The public key is $n = 2773$, $e = 17$. The attacker finds the order of $a=2$ and does the steps of Part 1:

```text
a = 2, order 1334, factors 47 and 59, private key 157
encrypted: 1793  read by the attacker: 1234
```

- The quantum computer is needed only for the order.
- After that, everything takes microseconds on a normal computer.
- The attacker now has the **private key**, so all old messages with this key are open too.

Full code: [examples/10/public-keys.ipynb](examples/10/public-keys.ipynb)

---

## **Diffie-Hellman: a shared key in public**

Public: a prime $P = 23$ and a number $g = 5$.

| | Alice | Bob |
| --- | --- | --- |
| secret | $a = 6$ | $b = 15$ |
| sends | $A = 5^6 \bmod 23 = 8$ | $B = 5^{15} \bmod 23 = 19$ |
| computes | $19^6 \bmod 23 = \mathbf{2}$ | $8^{15} \bmod 23 = \mathbf{2}$ |

Both get $g^{ab}$. Eve sees 8 and 19, but she needs $a$ or $b$.

**The discrete logarithm problem:** find $a$ from $g^a \bmod P$. For large $P$ it is hard for normal computers.

---

## **Elliptic curves: the same game with points**

![Adding two points on an elliptic curve](images/week10/elliptic-curve.png)

An elliptic curve is the set of points with $y^2 = x^3 + ax + b$.

**Adding:** draw the line through $P$ and $Q$. It meets the curve in a third point. Mirror this point at the $x$ axis.

---

## **A curve with remainders**

Computers use the same formulas modulo a prime. For $y^2 = x^3 + 2x + 2 \pmod{17}$ and $G = (5,1)$:

```text
G, 2G, 3G, ...: [(5, 1), (6, 3), (10, 6), (3, 1), (9, 16), (16, 13)] ...
19 G is the zero point: True
```

The points jump around, and after 19 steps we are back. **Again a cycle!**

- Easy: compute $a\,G$ (double and add, like repeated squaring).
- Hard: find $a$ from $G$ and $a\,G$.

---

## **Key exchange on a curve**

Alice chooses $a=3$, Bob chooses $b=10$:

```text
Alice sends (10, 6)  Bob sends (7, 11)
shared point: (13, 10) (13, 10)
```

It is Diffie-Hellman with points. **Why use curves?** The keys are much shorter for the same classical security:

| Security | RSA | Elliptic curve |
| --- | --- | --- |
| $2^{112}$ steps | 2048 bits | 224 bits |
| $2^{128}$ steps | 3072 bits | 256 bits |

---

## **Shor breaks these too**

We know $g$ and $A = g^a$. Look at the function

```math
f(x, y) = g^x A^y = g^{\,x + a y}
```

If we go from $(x,y)$ to $(x-a,\;y+1)$, the value does not change. So $f$ has a **period in two directions**, and the period contains the secret $a$.

- Put $x$ and $y$ in superposition, compute $f$, apply the QFT to both, and measure.
- The same idea works for points on a curve.

**Short keys are easier for a quantum computer.** A [2026 estimate](https://arxiv.org/abs/2603.28846) needs fewer than 500,000 noisy qubits and some minutes for a 256-bit curve.

---

## **What is broken, what is not?**

| System | Based on | Quantum attack |
| --- | --- | --- |
| RSA | factoring | **broken** by Shor |
| Diffie-Hellman | discrete logarithm | **broken** by Shor |
| Elliptic curves | discrete logarithm on a curve | **broken** by Shor |
| AES | no such structure known | Grover helps a little (week 12) |
| Hash functions (SHA-2, SHA-3) | no such structure known | Grover helps a little |
| One-time pad with QKD | physics | not affected |

"Broken" means: with a large, error-corrected quantum computer. We do not have one yet.

**Shor needs a hidden period.** Where there is no period, it does not help.

---

## **What breaks in real life?**

- **Key exchange:** somebody who records the traffic today can read it later.
- **Signatures:** software updates, certificates, ID cards, payments. An attacker with a quantum computer could sign in your name.

The two problems have different clocks:

| | When must we change? |
| --- | --- |
| Key exchange | **now**, because recorded data waits |
| Signatures | before the first large quantum computer |

Next week we look at the new systems, and at the dates.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| RSA | $c = m^e$, $m = c^d$, and $ed = 1 \pmod\varphi$ |
| Secret of RSA | the factors of $n$ |
| Diffie-Hellman | both compute $g^{ab}$ |
| Elliptic curve | the same with points, shorter keys |
| Shor | finds the hidden period in all three |
| AES and hashes | no known period, still safe |

---

## **Exercises**

1. Make an RSA key with $p=5$, $q=11$, $e=3$. Encrypt $m=2$ and decrypt it again.
2. In the example with $n=33$, show that $\varphi = 20$ and $n = 33$ are enough to find $p$ and $q$. (Write $p+q$ with $n$ and $\varphi$.)
3. Diffie-Hellman with $P=11$, $g=2$, $a=4$, $b=7$: compute the shared key on both sides.
4. Eve sees $A=8$ for $P=23$, $g=5$. Find $a$ by trying. How many steps would you need for a prime with 2048 bits?
5. Check that $(5,1)$ and $(6,3)$ are on the curve $y^2 = x^3+2x+2 \pmod{17}$.
6. **Discussion:** list five devices or services that you use. Which ones need public-key cryptography? Which are difficult to update?

---

## **AI Tool Demo**

Ask an AI tool to explain which cryptography the web page of our university uses. (In the browser: click the lock, then the certificate.)

- Which algorithm shares the key, and which one signs the certificate?
- Ask: *"Is this safe against a quantum computer?"* Compare the answer with the table of today.

---

## **Reading**

- Nielsen and Chuang, section 5.4 (discrete logarithms) and appendix 5 (RSA)
- Cloudflare, [A (relatively easy to understand) primer on elliptic curve cryptography](https://blog.cloudflare.com/a-relatively-easy-to-understand-primer-on-elliptic-curve-cryptography/)

**Next week:** [Noise and error correction](11a-noise-error-correction.md), then the new cryptography.
