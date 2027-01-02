# **Lecture 4b: The CHSH Game**

*A test that no hidden plan can pass*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 3 – Is it only hidden information?

---

## **The simple explanation**

Put one glove in each of two boxes and mail them. Open one: a left glove. You know at once that the other is a right glove.

Nothing strange happened. The answer was in the box all the time.

**Maybe photon pairs are like this.** Each photon carries a hidden list of answers, and quantum mechanics only hides the list from us. Einstein liked this idea (1935).

In 1964 John Bell found a way to **test** it. We use a later version as a game: CHSH (Clauser, Horne, Shimony, Holt, 1969).

---

## **The rules of the game**

- Alice and Bob sit in two rooms. They may agree on any plan before, but they cannot talk during the game.
- A referee sends a random bit $x$ to Alice and a random bit $y$ to Bob.
- Alice answers a bit $a$, Bob answers a bit $b$.

They win if

```math
a \oplus b = x \wedge y
```

| $x$ | $y$ | They win if |
| --- | --- | --- |
| 0 | 0 | same answers |
| 0 | 1 | same answers |
| 1 | 0 | same answers |
| 1 | 1 | **different** answers |

---

## **Play it in class**

Two students leave the room, one to each side. The others send questions.

- "Always answer 0" wins three of the four question pairs: **75%**.
- Can you find a better plan?

---

## **No plan wins all four**

Let $a_0, a_1$ be Alice's answers to $x=0,1$ and $b_0, b_1$ Bob's answers. To win always they need:

```math
a_0\oplus b_0 = 0, \quad a_0\oplus b_1 = 0, \quad a_1\oplus b_0 = 0, \quad a_1\oplus b_1 = 1
```

XOR all four equations. On the left every letter appears **twice**, so the left side is 0. On the right we get 1.

```math
0 = 1 \quad\text{: impossible}
```

So every plan loses at least one pair in four. **The classical limit is 75%.** Random plans do not help, because they are mixtures of fixed plans.

---

## **Check with a computer**

Only 16 plans exist, so we try them all:

```python
scores = [wins(*plan) for plan in itertools.product([0, 1], repeat=4)]
```

```text
best plan wins 3 of 4 question pairs
```

Hidden lists in the photons are also plans. **If nature uses hidden lists, nobody can win more than 75%.**

Full code: [examples/04/chsh.ipynb](examples/04/chsh.ipynb)

---

## **What a Bell pair does at different angles**

Alice measures $|\Phi^+\rangle$ along the angle $\alpha$, Bob along $\beta$.

1. $|\Phi^+\rangle$ looks the same in every rotated basis: $\frac{1}{\sqrt2}\left(|\alpha\rangle|\alpha\rangle + |\alpha^\perp\rangle|\alpha^\perp\rangle\right)$.
2. If Alice gets "along $\alpha$", Bob's photon is now $|\alpha\rangle$.
3. Bob measures a photon at angle $\alpha$ with a filter at $\beta$. This is **Malus's law from week 1**:

```math
P(\text{same answers}) = \cos^2(\alpha - \beta)
```

Only the **difference** of the angles matters.

---

## **Step 1 in detail (optional)**

Put $|\alpha\rangle = c|0\rangle + s|1\rangle$ and $|\alpha^\perp\rangle = -s|0\rangle + c|1\rangle$ with $c = \cos\alpha$, $s = \sin\alpha$:

```math
\begin{aligned}
|\alpha\rangle|\alpha\rangle + |\alpha^\perp\rangle|\alpha^\perp\rangle
&= (c^2+s^2)|00\rangle + (cs - sc)(|01\rangle + |10\rangle) + (s^2+c^2)|11\rangle \\ 
&= |00\rangle + |11\rangle
\end{aligned}
```

The mixed terms cancel, for every angle $\alpha$.

---

## **Choose good angles**

![The four measurement directions](images/week04/chsh-angles.png)

- Three pairs are 22.5° apart. Here we want the **same** answer.
- The pair $x=1, y=1$ is 67.5° apart. Here we want **different** answers.

---

## **The win rate by hand**

| $x$ | $y$ | Angle between them | $P(\text{win})$ |
| --- | --- | --- | --- |
| 0 | 0 | 22.5° | $\cos^2 22.5^\circ = 0.854$ |
| 0 | 1 | 22.5° | $\cos^2 22.5^\circ = 0.854$ |
| 1 | 0 | 22.5° | $\cos^2 22.5^\circ = 0.854$ |
| 1 | 1 | 67.5° | $1 - \cos^2 67.5^\circ = 0.854$ |

```math
P(\text{win}) = \cos^2 22.5^\circ = \frac{1}{2} + \frac{\sqrt2}{4} \approx 85.4\% \;>\; 75\%
```

**Quantum players beat every hidden plan.**

---

## **Simulate the game**

Alice and Bob share a pair, turn their detectors, and measure:

```python
    qml.Hadamard(0); qml.CNOT([0, 1])      # the Bell pair
    qml.RY(-2 * alice[x], wires=0)         # Alice turns her detector
    qml.RY(-2 * bob[y], wires=1)           # Bob turns his
```

```text
won 0.8561 of 10000 rounds
```

"Measure along the angle $\alpha$" means: turn the state back by $\alpha$, then measure 0 or 1. The factor 2 is the half angle of $R_y$.

---

## **More rounds, clearer answer**

![Share of won rounds against the number of rounds](images/week04/chsh-win-rate.png)

After 20 rounds you cannot tell. After 1000 rounds the two strategies are clearly apart. This is how a real Bell test works: **statistics, not one surprising event.**

---

## **The version in books: the number S**

Write the answers as $+1$ and $-1$ and let $E(x,y)$ be the average of their product. Then

```math
S = E(0,0) + E(0,1) + E(1,0) - E(1,1)
```

| | Limit of $S$ | Win rate $= \frac12 + \frac S8$ |
| --- | --- | --- |
| hidden plans | $2$ | 75% |
| quantum mechanics | $2\sqrt2 \approx 2.83$ | 85.4% |

"They measured $S > 2$" means: no hidden plan can explain the data. No choice of angles, and no other state, gives more than $2\sqrt2$.

---

## **Real experiments**

- 1972: first tests by Freedman and Clauser. 1982: Aspect changes the directions while the photons fly.
- 2015: tests in Delft, Vienna and Boulder close the main loopholes in the same experiment: the rooms are too far apart to talk, and enough photons are detected.
- 2022: Nobel Prize in Physics for Clauser, Aspect and Zeilinger.

**Nature wins more than 75%.** The answers are not waiting in the boxes.

---

## **What we can and cannot conclude**

- We **can** say: no model works where each photon carries its own list of answers and nothing travels between the rooms.
- We **cannot** say: "Alice sends a signal to Bob." Each of them alone still sees a fair coin.
- We **can use it**: if Alice and Bob win more than 75%, nobody else knows their answers in advance. Next week this becomes a way to share secret keys.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Hidden plan | the answers exist before the questions |
| Classical limit | 75%, because $0 \ne 1$ |
| Bell pair at two angles | same answers with probability $\cos^2(\alpha-\beta)$ |
| Quantum limit | $\cos^2 22.5^\circ \approx 85.4\%$, or $S = 2\sqrt2$ |
| Use | a test that the answers are really new and secret |

---

## **Exercises**

1. Which of the 16 plans win three pairs? Count them by hand for $a_0 = 0$, then use symmetry.
2. Alice uses 0° and 45°. Bob uses 0° and 45° too. Compute the win rate. Is it above 75%?
3. Show that the win rate and $S$ are connected by $P = \frac12 + \frac S8$. Hint: $E = P(\text{same}) - P(\text{different})$.
4. They share the product state $|0\rangle|0\rangle$ and use the quantum angles. What is the win rate now?
5. Noise makes the pair completely random with probability $p$. For which $p$ is the win rate exactly 75%?
6. **Code:** in the notebook, give Bob the angle 30° in place of 22.5°. Compute the win rate by hand and by simulation.
7. **Code:** play 50 rounds, 1000 times. How often does the quantum strategy look worse than 75%?

---

## **AI Tool Demo**

Ask an AI tool to write a classical CHSH strategy that wins 80%.

- If it gives you code, run it with **random** questions. Does one player's function see the other player's question?
- Almost every "better" strategy breaks the rule that the two sides cannot talk. Finding this mistake in code is a good exercise in reading code.

---

## **Reading**

- Nielsen and Chuang, section 2.6 (EPR and the Bell inequality)
- [The Nobel Prize in Physics 2022, popular science background](https://www.nobelprize.org/prizes/physics/2022/popular-information/)

**Next week:** [teleportation](05a-teleportation-no-cloning.md) and [quantum key distribution](05b-quantum-key-distribution.md). We use entanglement and the "measurement disturbs" rule to do something useful.
