# **Lecture 5b: Quantum Key Distribution**

*A spy always leaves a mark*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 2 – BB84

---

## **The problem: two people need the same secret bits**

If Alice and Bob share a random secret key $k$, they can send a message $m$ with perfect safety:

```math
c = m \oplus k \qquad\text{and}\qquad c \oplus k = m
```

This is the **one-time pad**. Use every key bit only once.

- The encryption is easy. **Sharing the key is the hard part.**
- Today the internet shares keys with RSA and elliptic curves. Their safety depends on hard math problems (week 10).
- Can we share a key with safety from **physics**?

---

## **The idea**

Two facts that you already know:

1. Measuring a photon in the wrong basis gives a fair coin and changes the photon (week 1).
2. An unknown photon cannot be copied (today).

So if Eve looks at the photons on the way, she **must** disturb some of them. Alice and Bob can find this by comparing a few bits.

Bennett and Brassard, 1984: **BB84**.

---

## **Four states, two bases**

| | bit 0 | bit 1 | Photon direction |
| --- | --- | --- | --- |
| **Basis Z** | $\vert 0\rangle$ | $\vert 1\rangle$ | 0° and 90° |
| **Basis X** | $\vert{+}\rangle$ | $\vert{-}\rangle$ | 45° and 135° |

- Right basis: the bit is read without error.
- Wrong basis: $|\langle 0|{+}\rangle|^2 = \frac12$, a fair coin.

---

## **The protocol**

1. **Send.** Alice chooses a random bit and a random basis for each photon.
2. **Measure.** Bob chooses a random basis for each photon.
3. **Compare the bases** in public, not the bits. Keep only the rounds with the same basis.
4. **Compare some bits** in public and throw them away. Too many errors: stop.
5. **Clean up** the rest and use it as the key.

---

## **Ten rounds**

![Ten rounds of BB84](images/week05/bb84-table.png)

About half of the rounds stay. Without a spy, the kept bits always agree.

**Check yourself:** why is it safe to announce the bases? Why only **after** Bob has measured?

---

## **Eve enters: measure and send on**

Eve measures each photon and sends Bob a new one with her result. She does not know the basis.

Look only at rounds that Alice and Bob keep:

| Eve's basis | Probability | Bob's error |
| --- | --- | --- |
| same as Alice | 1/2 | 0 |
| different | 1/2 | 1/2 (his photon is now in the wrong basis) |

```math
P(\text{error}) = \tfrac12\cdot 0 + \tfrac12\cdot\tfrac12 = \mathbf{25\%}
```

If they compare $k$ bits, Eve stays hidden with probability $(3/4)^k$. For $k=50$ this is less than one in a million.

---

## **Live simulation: BB84**

![The BB84 simulator without a spy](images/week05/sim-bb84.png)

**Open:** [examples/05/bb84.html](examples/05/bb84.html) (download it and open it in a browser)

---

## **The same with Eve**

![The BB84 simulator with a spy on every photon](images/week05/sim-bb84-eve.png)

Set Eve to 100%, 50% and 10%. What error rate do you expect each time? Send 1000 photons and check.

---

## **BB84 in Python**

The physics is one line: right basis gives the bit, wrong basis gives a coin.

```python
    return np.where(basis == chosen, bit, coin)
```

```text
Eve measures   0%: kept 10023 bits, errors 0.0%
Eve measures  50%: kept 9974 bits, errors 12.7%
Eve measures 100%: kept 10050 bits, errors 25.1%
```

Full code: [examples/05/qkd.ipynb](examples/05/qkd.ipynb)

---

## **Small attacks give small errors**

![Error rate against the share of photons that Eve measures](images/week05/eve-error.png)

Real fibres and detectors also make errors, maybe 1–3%. Alice and Bob cannot know the reason, so they **blame every error on Eve**. Then they remove what she could know.

---

# Part 3 – Entangled keys, and from raw bits to a safe key

---

## **E91: keys from entangled pairs**

Artur Ekert, 1991. A source sends one photon of each Bell pair to Alice and one to Bob.

![The measurement angles of E91](images/week05/e91-angles.png)

- **Equal angles** (22.5° and 45°): always equal results. These are key bits.
- **Different angles:** the CHSH test of last week.

---

## **The CHSH test finds the spy**

```text
Eve is away: S = 2.83, key errors 0.0%, 22% of the pairs give key bits
Eve listens: S = 1.40, key errors 24.9%, 22% of the pairs give key bits
```

- If Eve knows the results, they already exist as a list. Then $S \le 2$ (Lecture 4b).
- So $S$ close to $2.83$ proves that **nobody** can know them.
- You do not even have to trust the source of the pairs.

---

## **From raw bits to a key**

After the comparison of bases, two problems are left: a few errors, and a little knowledge that Eve may have.

| Step | What they do | Result |
| --- | --- | --- |
| 1. Estimate | compare a random sample | the error rate $Q$ |
| 2. Correct | compare parities of blocks | equal keys |
| 3. Shorten | mix the bits with a public matrix | Eve knows nothing |

All messages are public. They must be **authenticated**: otherwise Eve talks to both and plays the other person. For this, they need a short secret key at the start.

---

## **Step 2: find an error with parities**

Parity = XOR of a block. Alice says "the parity of bits 1–8 is 1".

| | 1–8 | 1–4 | 1–2 | bit 1 |
| --- | --- | --- | --- | --- |
| Alice | 1 | 0 | 1 | 1 |
| Bob | 0 | 1 | 0 | 0 |
| Same? | no | no | no | no: bit 1 is wrong |

This is a **binary search** for the error. Each parity tells Eve one bit, so we count them and remove them later.

---

## **Step 3: shorten the key**

Say Eve knows one of two bits $k_1, k_2$, but you do not know which. Use only $k_1\oplus k_2$. **She knows nothing about it.**

The same for long keys: every new bit is the parity of a random half of the old bits.

```python
    matrix = np.random.default_rng(seed).integers(0, 2, (length, len(key)))
    return matrix @ key % 2
```

```text
sifted bits: 1992   errors: 49
after blocks of  64: errors 0, parities made public 438
final key: 1152 bits, equal: True
```

---

## **How much key is left?**

![Secret bits per sifted bit](images/week05/key-rate.png)

```math
\text{rate} = 1 - 2h(Q), \qquad h(Q) = -Q\log_2 Q - (1-Q)\log_2(1-Q)
```

One $h(Q)$ pays for the error correction, one for Eve's knowledge. At **11%** nothing is left: stop and try again.

---

## **QKD in the real world**

- Photons get lost: a fibre loses about half of its light every 15 km. Quantum signals cannot be amplified, because of no-cloning.
- Records: more than 1000 km of fibre with a special protocol (at very low rates), and 12 900 km between China and South Africa with a small satellite that must be trusted.
- Commercial devices exist for city distances.
- Real devices have weak points. Attacks on detectors and light sources have worked.

---

## **Should everybody use QKD?**

| | QKD | Post-quantum cryptography (week 11) |
| --- | --- | --- |
| Safety from | physics, if the devices are good | a math problem believed to be hard |
| Needs | special hardware, fibre or satellite | a software update |
| Gives | keys between two points | keys and signatures, for everybody |

The security agencies of France, Germany, the Netherlands and Sweden wrote together that QKD fits only special cases today, and that post-quantum cryptography should come first.

**Know both.** QKD is the cleanest example of security from physics.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| One-time pad | perfect safety, if the key is random, secret and used once |
| BB84 | random bases, keep the equal ones, test some bits |
| Eve measures all | 25% errors in the kept bits |
| E91 | $S > 2$ proves that no list of results exists |
| From raw to safe | estimate, correct, shorten |
| Limit | no key above 11% errors |

---

## **Exercises**

1. Alice sends 1, 0, 0, 1, 1 in the bases Z, X, X, Z, X. Bob uses Z, Z, X, Z, Z. Which bits do they keep?
2. Eve always measures in the Z basis. Compute the error rate for rounds in Z, in X, and overall.
3. Eve measures 20% of the photons. What error rate do they see? Do they stop?
4. How many test bits do you need to catch a 100% spy with probability 99.9%?
5. Alice uses the same one-time pad key for two messages. What does Eve learn from $c_1\oplus c_2$?
6. Use the formula to compute the key rate for $Q = 2\%$ and $Q = 5\%$.
7. **Code:** let Eve measure at 22.5°, halfway between the bases. How many bits does she guess correctly, and how many errors does she cause?
8. **Code:** add photon loss to the BB84 code: every photon arrives with probability $10^{-0.02 L}$ for $L$ km. How many photons do you send for 256 key bits over 100 km?

---

## **AI Tool Demo**

Ask an AI tool: *"Is QKD unbreakable?"*

- Look for the three conditions: authenticated messages, good devices, a true random source. Does the answer name them?
- Ask it to attack BB84 **without** causing errors, and find the broken assumption in its attack.

---

## **Reading**

- Nielsen and Chuang, section 12.6 (quantum key distribution)
- [Position paper on quantum key distribution](https://cyber.gouv.fr/en/publications/jointly-led-international-publications/position-paper-on-quantum-key-distribution/), by four European security agencies
- [Twin-field QKD over 1000 km of fibre](https://arxiv.org/abs/2303.15795) (2023)

**Next week:** [oracles and phase kickback](06a-oracles-phase-kickback.md). We start with quantum algorithms.
