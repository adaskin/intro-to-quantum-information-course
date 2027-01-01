# **Lecture 13a: Optimization with Quantum Circuits**

*The training loop of week 3, with a new goal*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Topic | The math we need |
| --- | --- | --- |
| 1 | Optimization: VQE and QAOA | eigenvalues, mean value |
| 2 | Classifiers and kernels ([Lecture 13b](13b-quantum-machine-learning.md)) | inner product as similarity |
| 3 | An honest look at the limits | variance, counting costs |

Shor and Grover need long circuits and error correction. **Can short, noisy circuits be useful too?** This is the question of this week, and the answer is still open.

---

# Part 1 – Optimization with a circuit

---

## **Back to week 3: the loop**

![The variational loop](images/week13/loop.png)

1. A quantum computer runs a circuit $U(\theta)$ with angles $\theta$.
2. We measure many times and compute a mean value.
3. A normal computer changes the angles to make it smaller (or larger). Repeat.

In week 3 the number was the **error of a model**. Today it is an **energy** or a **cost**.

---

## **Recap: the mean value and the eigenvalues**

Write a state with the eigenvectors of $H$: $\;|\psi\rangle = \sum_j c_j|v_j\rangle$. Then (week 3)

```math
\langle H\rangle = \langle\psi|H|\psi\rangle = \sum_j |c_j|^2\lambda_j
```

This is a **weighted average** of the eigenvalues. An average is never below the smallest number:

```math
\langle H\rangle \ge \lambda_{\min}
```

So if we make $\langle H\rangle$ as small as possible, we find the **smallest eigenvalue** and its eigenvector. This is the whole idea of the **variational** method.

---

## **The smallest example**

$H = Z + 0.5X$ and the state $R_y(\theta)|0\rangle$. Then $\langle H\rangle = \cos\theta + 0.5\sin\theta$.

![Energy for all angles](images/week13/energy.png)

```text
eigenvalues: [-1.118  1.118]
trained: theta = 3.605, energy = -1.118
```

**Check yourself:** find the minimum by hand. Set the derivative to zero.

---

## **Why is this useful? Molecules**

In physics and chemistry, $H$ describes the energy. The smallest eigenvalue is the **energy of the molecule at rest**. It tells us how strong a bond is and how fast a reaction goes.

- For $n$ orbitals, the matrix has up to $2^n$ rows. Normal computers can solve it exactly only for small molecules.
- A quantum computer **is** such a system. It needs only $n$ qubits for the state.

This is the **variational quantum eigensolver** (VQE), 2014.

---

## **The hydrogen molecule on two qubits**

```python
h2 = qml.Hamiltonian([-1.05237, 0.39794, -0.39794, -0.01128, 0.18093],
                     [qml.I(0), qml.Z(1), qml.Z(0), qml.Z(0) @ qml.Z(1), qml.X(0) @ qml.X(1)])
```

The circuit makes $\cos\frac\theta2|01\rangle + \sin\frac\theta2|10\rangle$ with one angle:

```text
VQE: -1.85728   exact: -1.85728   (energy of the electrons, in hartree)
```

It works, but this matrix has only 4 rows. For large molecules, nobody has shown yet that VQE beats the best classical methods.

Full code: [examples/13/variational-optimization.ipynb](examples/13/variational-optimization.ipynb)

---

## **A problem without physics: Max-Cut**

Split six people into two teams. A line means "these two do not like each other". We want many lines **between** the teams.

![Two ways to split the group](images/week13/maxcut.png)

Orange lines are cut. There are $2^6 = 64$ splits, and for 100 people there are $2^{100}$. Similar problems: groups in data, chips, schedules, networks.

---

## **From a cost to a Hamiltonian**

Team 0 has $Z=+1$, team 1 has $Z=-1$. For one line between $i$ and $j$:

| Teams | $Z_iZ_j$ | $\frac12(1-Z_iZ_j)$ |
| --- | --- | --- |
| same | $+1$ | 0 |
| different | $-1$ | **1** |

Add this over all lines:

```math
C = \sum_{\text{lines}} \frac{1 - Z_iZ_j}{2}
```

$C$ is a diagonal matrix. Its eigenvectors are the splits $|011010\rangle$, and its eigenvalues are the sizes of the cuts. **The best split is the eigenvector with the largest eigenvalue.**

---

## **QAOA: two kinds of steps**

Start with all splits in equal superposition. Then repeat $p$ times:

1. **Cost step** $e^{-i\gamma C}$: each split gets a phase that depends on its cut.
2. **Mixer step**: $R_x(2\beta)$ on every qubit. The amplitudes mix, and the phases decide who grows and who shrinks.

**Do you recognize it?** It is like Grover: first mark with a phase, then turn phases into sizes. But here the mark says "how good", not only "right or wrong".

There are only $2p$ angles to train.

---

## **One layer, two angles**

![Average cut for all pairs of angles](images/week13/landscape.png)

- Two random teams cut 4.5 lines on average.
- The best angles of one layer (the star) give 5.7.
- The best possible cut is 7.

---

## **More layers**

![Results for random guessing, one layer and four layers](images/week13/qaoa-bars.png)

More layers give a better average, and the chance to see the best split (orange) grows from 3% to 14% and then to 46%.

But more layers need more gates (more noise) and more angles (harder training).

---

## **Compare with a simple classical method**

**Local search:** start with random teams. Move one person if the cut gets larger. Stop when nothing helps.

```text
1 layers: average cut 5.71 of 7, chance of a best cut 0.14
2 layers: average cut 6.03 of 7, chance of a best cut 0.24
4 layers: average cut 6.41 of 7, chance of a best cut 0.46
local search: average cut 6.19, best cut in 27% of the starts
```

Ten lines of Python are about as good as two to four layers, and much faster.

**Always compare with a good and simple classical method.** A quantum result alone says nothing.

---

## **What do we know about QAOA?**

- With more and more layers, it reaches the best answer. This is proven, but the number of layers can be very large.
- With one layer and graphs where everybody has three lines, it reaches at least 69% of the best cut (Farhi, Goldstone, Gutmann, 2014).
- A classical method of 1995 guarantees 87.8% for **all** graphs (Goemans and Williamson).
- Nobody has shown a useful advantage for a real problem yet. Many groups work on it.

**Good topic for a project:** try QAOA and a classical method on the same 20 graphs.

---

## **Exercises**

1. Compute the eigenvalues of $H = Z + 0.5X$ by hand.
2. Three people who all dislike each other: list the cuts of all 8 splits. What is the best?
3. Write $C$ for this triangle as an $8\times8$ diagonal matrix.
4. Show that $|{+}{+}{+}\rangle$ gives an average cut of 1.5 for the triangle.
5. Why does swapping the two teams never change the cut? What does this mean for the results of QAOA?
6. **Code:** make a graph with 8 people and compare QAOA with local search.

---

## **Reading**

- E. Farhi, J. Goldstone, S. Gutmann, [A quantum approximate optimization algorithm](https://arxiv.org/abs/1411.4028) (the first pages)
- M. Cerezo and others, [Variational quantum algorithms](https://arxiv.org/abs/2012.09265) (a review)

**Next part:** [Lecture 13b, quantum machine learning](13b-quantum-machine-learning.md)
