# **Lecture 12b: Amplitude Amplification**

*Grover works for every algorithm that succeeds sometimes*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 3 – Amplitude amplification

---

## **Algorithms that work sometimes**

Many algorithms give a good result only with a small probability $a$:

- a random guess,
- a random start in optimization,
- a quantum circuit with a good and a bad output.

**The classical way:** repeat until it works. This needs about $\frac1a$ runs.

**The quantum way:** before we measure, make the good amplitude larger. This needs about $\frac{1}{\sqrt a}$ runs.

---

## **From Grover to the general case**

In Grover we start with $H^{\otimes n}$. Now take **any** circuit $A$ (without measurements):

```math
A|0\rangle = \cos\theta\,|\text{bad}\rangle + \sin\theta\,|\text{good}\rangle, \qquad \sin^2\theta = a
```

The same plane, the same two mirrors:

| | Grover | General |
| --- | --- | --- |
| Start | $H^{\otimes n}\vert0\rangle$ | $A\vert0\rangle$ |
| Mirror 1 | sign for right answers | sign for good results |
| Mirror 2 | $H^{\otimes n}$, mark 0, $H^{\otimes n}$ | $A^\dagger$, mark 0, $A$ |

$A^\dagger$ means: run the circuit backwards (week 2).

---

## **How much do we save?**

![Uses of the algorithm](images/week12/amplify.png)

**Example:** $a = 0.0001$. Repeating needs about 10,000 runs. Amplification needs about $\frac{\pi}{4}\cdot100 \approx 79$ steps (each step uses $A$ two times).

---

## **In PennyLane**

```python
        mark(7)                                      # mirror 1: the good result
        qml.adjoint(A)()                             # mirror 2: undo A, mark 0, do A again
        mark(0)
        A()
```

```text
probability of the good result: [0.117, 0.749, 0.971, 0.417, 0.0, 0.408]
formula:                        [0.117, 0.749, 0.971, 0.417, 0.0, 0.408]
```

The circuit $A$ here is a random one with three $R_y$ gates and two CNOTs. It works in the same way.

Full code: [examples/12/amplitude-amplification.ipynb](examples/12/amplitude-amplification.ipynb)

---

## **Eigenvalues again: a rotation**

One step $G$ turns the plane by $2\theta$. What are the eigenvalues of a rotation?

```math
\begin{bmatrix}\cos2\theta & -\sin2\theta\\ \sin2\theta & \cos2\theta\end{bmatrix}\begin{bmatrix}1\\ -i\end{bmatrix} = e^{2i\theta}\begin{bmatrix}1\\ -i\end{bmatrix}
```

So the eigenvalues are $e^{2i\theta}$ and $e^{-2i\theta}$. (A real vector always turns, so the eigenvectors must be complex.)

```text
2 theta = 0.6971   angles of the eigenvalues: [-0.6971, 0.6971]
```

**Check yourself:** compute the first row of the product. Use $\cos x + i\sin x = e^{ix}$.

---

## **Amplitude estimation = Grover + phase estimation**

The eigenvalues of $G$ know $\theta$, and $a = \sin^2\theta$. So use week 9: **phase estimation on $G$ tells us the probability $a$.**

| To know $a$ with error $\varepsilon$ | Number of runs |
| --- | --- |
| Measure many times and count | about $1/\varepsilon^2$ |
| Amplitude estimation | about $1/\varepsilon$ |

**Example:** $\varepsilon = 0.001$: about a million runs, or about a thousand.

Mean values are everywhere: prices in finance, physics simulations, rewards in reinforcement learning. The circuits are long, so this also needs error correction.

---

## **We do not know how many solutions exist**

To stop at the right moment, we need $M$ (or $a$). What if we do not know it?

1. Choose a **random** number of steps below a limit.
2. Measure and check the result.
3. If it is wrong, make the limit a little larger and try again.

This still needs only about $\sqrt{N/M}$ steps (Boyer, Brassard, Høyer and Tapp, 1996).

If nothing is found after about $\sqrt N$ steps, there is probably **no** solution.

---

## **Find the minimum**

Dürr and Høyer, 1996. Keep the best value so far, and search for a smaller one:

![One run of minimum finding](images/week12/minimum.png)

1. Take a random position (0).
2. Grover search with the check "is the value smaller than my best one?"
3. Found one? It is the new best value. Repeat.

The number of smaller values falls by about one half each time, so the last searches cost the most.

---

## **Does it work?**

```text
N =   64: right in 100% of the runs, found after 20 checks on average (one by one: 64)
N =  256: right in 100% of the runs, found after 40 checks on average (one by one: 256)
N = 1024: right in 100% of the runs, found after 100 checks on average (one by one: 1024)
```

When $N$ grows by 4, the number of checks grows by about **2**. This is the square root.

(We simulate the quantum state with NumPy, so our program itself is not faster.)

---

## **Where could AI use this?**

| Task | Idea | Problem |
| --- | --- | --- |
| Nearest neighbour | minimum of distances | the data must be loaded |
| Best hyperparameters | minimum of a loss | one check = one training |
| Feature selection | search over subsets | good classical heuristics exist |
| Mean of a reward | amplitude estimation | long circuits |

Ask two questions for every such idea:

1. Is the check a **program**, or do we have to **load data**?
2. Is a square root enough to win against a fast classical computer?

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Oracle | a check written as a sign |
| Two mirrors | one rotation by $2\theta$ |
| Best number of steps | $\frac\pi4\sqrt{N/M}$, then stop |
| Limit | no quantum algorithm is faster for blind search |
| Amplification | the same for every circuit $A$: $1/\sqrt a$ |
| Estimation | phase estimation on the rotation gives $a$ |
| Minimum | search for something better, again and again |

---

## **Exercises**

1. An algorithm works with $a=0.02$. How many steps do you need? How often must you repeat it classically?
2. Take $a = \frac14$. Show that **one** step gives a certain result. Where did you see this today?
3. Compute the eigenvalues of a rotation by $90^\circ$. Which gate is it?
4. We count 30 good results in 100 runs. How large is the error of $a$, roughly? How many runs for a 10 times smaller error?
5. Why can we not use a circuit $A$ that has a measurement in the middle?
6. **Code:** change $A$ so that the good result has probability about 0.001. Plot the probability for 0 to 60 steps.

---

## **AI Tool Demo**

Ask an AI tool: *"Can a quantum computer with Grover search the internet faster than Google?"*

- Does it speak about loading the data?
- Does it say that an index already makes search fast?
- Write a better answer in three sentences.

---

## **Reading**

- Brassard, Høyer, Mosca, Tapp, [Quantum amplitude amplification and estimation](https://arxiv.org/abs/quant-ph/0005055) (the first pages)
- Dürr and Høyer, [A quantum algorithm for finding the minimum](https://arxiv.org/abs/quant-ph/9607014) (two pages!)

**Next week:** [Optimization with quantum circuits](13a-variational-optimization.md). Back to the AI model of week 3.
