# **Lecture 2a: Complex Numbers and Hilbert Space**

*What do real arrows fail to describe?*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **Today**

Last week an arrow of length 1 explained polarizers and electron spin. Today we meet two experiments that break this model, and we repair it.

1. **Part 1 – Where arrows fail:** circular light, two slits, complex numbers
2. **Part 2 – The repaired model:** Hilbert space, change of basis, unitary matrices
3. **Part 3 – A picture of every qubit:** the Bloch sphere (next file: [02b](02b-bloch-sphere-rotations.md))

**From last week you need:** arrow of length 1, basis, inner product, probability = (inner product)².

---

# Part 1 – Where arrows fail

---

## **Ten-minute recap**

Solve by hand, then compare with your neighbor:

1. A photon in the state $\frac35|H\rangle + \frac45|V\rangle$ meets a horizontal filter. Probability of passing?
2. The same photon meets a filter at 45°. Probability?
3. After it passes the filter at 45°, it meets a horizontal filter. Probability?

*Answers: 9/25, 49/50, 1/2.*

---

## **Problem 1: circular light**

Some light passes a polarizing filter with probability 1/2 at **every** angle. It is not a random mix, because a special device (used in 3D cinema glasses) lets **all** of it pass.

An arrow at angle $\theta$ always passes a filter at the same angle $\theta$. Circular light never does.

**So no arrow describes circular light.** Something is missing from our model.

---

## **Problem 2: two slits**

![Bullets and electrons behind two slits](images/week02/two-paths.png)

We send electrons one at a time toward a wall with two slits.

- With bullets, opening a second slit can only add hits.
- With electrons, there are places where hits **disappear** when the second slit opens.

Two ways of arriving can **cancel** each other. Probabilities are never negative, so they cannot cancel.

---

## **The rule that works: add amplitudes, then square**

For each path, nature uses a number that we call an **amplitude**.

| | Bullets | Electrons |
| --- | --- | --- |
| For each path | probability $p_1, p_2$ | amplitude $a_1, a_2$ |
| Both paths open | $p_1 + p_2$ | $\vert a_1 + a_2\vert^2$ |
| Can it become 0? | no | yes, if $a_2 = -a_1$ |

Amplitudes that add up: **constructive interference**. Amplitudes that cancel: **destructive interference**.

Every quantum algorithm in this course uses this: make wrong answers cancel and right answers add up.

---

## **Plus and minus are not enough**

Moving along the screen, the pattern changes **smoothly** from adding to cancelling. Between $+1$ and $-1$ we need amplitudes that are "partly the same, partly opposite".

On the number line, the only way from $+1$ to $-1$ goes through 0, and amplitude 0 means that the path is closed.

**Idea:** leave the line. Go from $+1$ to $-1$ along a **circle**, always at distance 1 from zero.

---

## **Complex numbers**

![The complex plane and the unit circle](images/week02/complex-plane.png)

A complex number is a point in a plane: $z = a + ib$.

Halfway around the circle from $+1$ to $-1$ we meet a number called $i$. Turning twice by 90° gives $-1$, so $i\cdot i = -1$.

---

## **Two ways to write the same number**

```math
z = a + ib = r\,(\cos\varphi + i\sin\varphi) = r\,e^{i\varphi}
```

- $r = |z| = \sqrt{a^2+b^2}$ is the **size**.
- $\varphi$ is the **phase**: the direction in the plane.

$e^{i\varphi}$ is a short name for "the point on the unit circle at angle $\varphi$":

| $\varphi$ | 0 | 90° ($\pi/2$) | 180° ($\pi$) | 270° ($3\pi/2$) |
| --- | --- | --- | --- | --- |
| $e^{i\varphi}$ | $1$ | $i$ | $-1$ | $-i$ |

---

## **What we do with them**

- **Add:** like arrows. $(1+2i) + (3-i) = 4 + i$
- **Multiply:** sizes multiply, **angles add**. $e^{i\alpha}\,e^{i\beta} = e^{i(\alpha+\beta)}$
- **Conjugate:** mirror on the real axis. $z^* = a - ib = r\,e^{-i\varphi}$
- **Size squared:** $|z|^2 = z^*z = a^2+b^2$

**Check yourself:** compute $|3+4i|^2$, then $i\cdot e^{i\pi/2}$, then $|e^{i\varphi}|^2$.

---

## **Two paths with a phase**

Let both paths have size $\frac12$, and let the second one have an extra phase $\varphi$:

```math
\left|\tfrac12 + \tfrac12 e^{i\varphi}\right|^2 = \tfrac12\,(1+\cos\varphi)
```

- $\varphi = 0$: probability 1. The paths add up.
- $\varphi = 180^\circ$: probability 0. The paths cancel.
- In between, it changes smoothly, as on the screen.

```python
amplitude = first + second * np.exp(1j * np.radians(degrees))
return abs(amplitude)**2
```

Full code: [examples/02/interference.ipynb](examples/02/interference.ipynb)

---

## **Problem 1 is solved too**

![Electric field for different phases between H and V](images/week02/polarizations.png)

Mix H and V with a **phase** of 90° between them: the electric field turns in a circle.

```math
|R\rangle = \frac{1}{\sqrt2}\left(|H\rangle + i\,|V\rangle\right)
```

---

## **Check: circular light at a filter with angle θ**

The filter has components $\cos\theta, \sin\theta$. The inner product with $|R\rangle$ is

```math
\frac{1}{\sqrt2}\left(\cos\theta + i\sin\theta\right) = \frac{1}{\sqrt2}\,e^{i\theta}
```

The size squared is $\frac12$ for **every** angle $\theta$. This is exactly what we see.

With complex amplitudes the probability rule becomes $|\text{inner product}|^2$.

---

# Part 2 – The repaired model

---

## **Length needs the conjugate**

The state $|R\rangle$ has components $\frac{1}{\sqrt2}, \frac{i}{\sqrt2}$. If we square and add as before:

```math
\left(\tfrac{1}{\sqrt2}\right)^2 + \left(\tfrac{i}{\sqrt2}\right)^2 = \tfrac12 - \tfrac12 = 0
```

A state of length 0 makes no sense. The sum of the **sizes** squared is correct:

```math
\left|\tfrac{1}{\sqrt2}\right|^2 + \left|\tfrac{i}{\sqrt2}\right|^2 = \tfrac12 + \tfrac12 = 1
```

Because $|z|^2 = z^*z$, one of the two vectors must be conjugated.

---

## **Kets and bras**

```math
|\psi\rangle = \begin{bmatrix} \alpha \\ 
\beta \end{bmatrix}, \qquad
\langle\psi| = \begin{bmatrix} \alpha^* & \beta^* \end{bmatrix}
```

A **bra** is the ket laid down and conjugated. Together they make a bra-ket:

```math
\langle\phi|\psi\rangle = \phi_0^*\,\psi_0 + \phi_1^*\,\psi_1
```

- Length: $\langle\psi|\psi\rangle = |\alpha|^2+|\beta|^2 = 1$
- Order matters: $\langle\phi|\psi\rangle = \langle\psi|\phi\rangle^*$
- Orthogonal states: $\langle\phi|\psi\rangle = 0$

---

## **Hilbert space**

> A **Hilbert space** is a vector space with complex numbers as components and an inner product that gives lengths and angles.

(In infinitely many dimensions there is one more condition. We stay finite in this course.)

| Week 1 | This week |
| --- | --- |
| arrows in a plane | vectors with 2 complex components, $\mathbb{C}^2$ |
| shadow $\cos\theta$ | inner product $\langle\phi\vert\psi\rangle$, a complex number |
| probability $\cos^2\theta$ | $\vert\langle\phi\vert\psi\rangle\vert^2$ |

---

## **Which phases can we see?**

**Global phase:** multiply the whole state by $e^{i\gamma}$. Every probability stays the same:

```math
|\langle\phi|e^{i\gamma}\psi\rangle|^2 = |e^{i\gamma}|^2\,|\langle\phi|\psi\rangle|^2 = |\langle\phi|\psi\rangle|^2
```

So $|\psi\rangle$ and $-|\psi\rangle$ are the **same** physical state.

**Relative phase:** the phase between the parts. It **does** matter: $|H\rangle + |V\rangle$ and $|H\rangle - |V\rangle$ are light at 45° and light at −45°.

---

## **Asking a different question: change of basis**

![One state measured in two bases](images/week02/change-of-basis.png)

```math
|+\rangle = \tfrac{1}{\sqrt2}(|0\rangle + |1\rangle), \qquad |-\rangle = \tfrac{1}{\sqrt2}(|0\rangle - |1\rangle)
```

The state does not change. Only the question changes, and with it the components.

---

## **Example: change of basis by hand**

Write $|0\rangle$ with $|+\rangle$ and $|-\rangle$. The components are inner products:

```math
\langle +|0\rangle = \tfrac{1}{\sqrt2}, \quad \langle -|0\rangle = \tfrac{1}{\sqrt2}
\quad\Rightarrow\quad |0\rangle = \tfrac{1}{\sqrt2}|+\rangle + \tfrac{1}{\sqrt2}|-\rangle
```

A definite answer in one basis is a random answer in the other. In week 5 this protects a secret key.

**Your turn:** write $|R\rangle = \frac{1}{\sqrt2}(|0\rangle + i|1\rangle)$ with $|+\rangle$ and $|-\rangle$. What are the two probabilities?

---

## **Changing a state: matrices**

Everything that turns states into states, and respects "add and scale", is a **matrix**. Its columns are the images of $|0\rangle$ and $|1\rangle$.

```math
X = \begin{bmatrix} 0 & 1 \\ 
1 & 0 \end{bmatrix}, \quad
Z = \begin{bmatrix} 1 & 0 \\ 
0 & -1 \end{bmatrix}, \quad
H = \frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 
1 & -1 \end{bmatrix}
```

- $X$ swaps $|0\rangle$ and $|1\rangle$: the quantum NOT.
- $Z$ changes the relative phase: $|+\rangle \leftrightarrow |-\rangle$.
- $H$ (Hadamard) changes the basis: $|0\rangle \leftrightarrow |+\rangle$ and $|1\rangle \leftrightarrow |-\rangle$.

---

## **Which matrices are allowed?**

A state must stay a state, so its length must stay 1, for **every** input. This gives one condition:

```math
\langle\psi|U^\dagger U|\psi\rangle = 1 \ \text{ for all } |\psi\rangle \quad\Longleftrightarrow\quad U^\dagger U = I
```

$U^\dagger$ ("U dagger") is the transpose with every number conjugated. Such a matrix is called **unitary**.

- Unitary matrices keep **all** inner products, so they only turn the space.
- They can be undone: $U^{-1} = U^\dagger$. Every quantum gate is reversible.
- Measurement is the one step that is not unitary.

---

## **Example: interference with two gates**

Apply $H$ twice to $|0\rangle$:

```math
|0\rangle \xrightarrow{H} \tfrac{1}{\sqrt2}\left(|0\rangle+|1\rangle\right)
\xrightarrow{H} \tfrac12\big(|0\rangle+|1\rangle\big) + \tfrac12\big(|0\rangle-|1\rangle\big) = |0\rangle
```

There are two paths to $|1\rangle$, with amplitudes $+\frac12$ and $-\frac12$. They **cancel**.

If we **measure** in between, there is no interference, and we get 0 or 1 with probability 1/2 each.

---

## **Looking in the middle destroys the interference**

We run both experiments 10,000 times in [examples/02/interference.ipynb](examples/02/interference.ipynb):

```text
P(0), P(1) after H, H:        [1. 0.]
P(1) if we look in the middle: 0.5
```

This is the two-slit experiment again. If we find out which path was taken, the pattern disappears.

---

## **The postulates, in our words**

> 1. **State:** the state of a closed system is a vector of length 1 in a Hilbert space.
> 2. **Change:** it changes by a unitary matrix: $|\psi'\rangle = U|\psi\rangle$.
> 3. **Measurement:** for the orthonormal basis $|m\rangle$, the result is $m$ with probability $|\langle m|\psi\rangle|^2$, and the state becomes $|m\rangle$.
> 4. **Several systems:** in week 4.

Nothing else is needed. All algorithms and protocols in this course follow from these four sentences.

---

## **Why unitary? (optional)**

In physics, a state changes in time by the **Schrödinger equation**:

```math
i\hbar\,\frac{d}{dt}|\psi(t)\rangle = H_{\text{energy}}\,|\psi(t)\rangle
\quad\Rightarrow\quad |\psi(t)\rangle = e^{-iH_{\text{energy}}t/\hbar}\,|\psi(0)\rangle
```

The energy matrix is Hermitian (next week), and then this exponential is always unitary. A quantum gate is an energy that we switch on for a short time.

---

## **Summary**

| Problem | What repaired it |
| --- | --- |
| paths can cancel | amplitudes instead of probabilities |
| cancelling changes smoothly | complex numbers, phase |
| length must be 1 | conjugate in the inner product |
| circular light | $\vert H\rangle + i\vert V\rangle$ |
| a different question | change of basis |
| states stay states | unitary matrices |

**Check yourself:** why can't we use probabilities to explain two slits?

---

## **Exercises**

1. Compute $(1+i)^2$, $|1+i|$ and $(1+i)^*(1+i)$. Write $1+i$ as $r e^{i\varphi}$.
2. Let $|L\rangle = \frac{1}{\sqrt2}(|0\rangle - i|1\rangle)$. Show that $\langle R|L\rangle = 0$. What goes wrong if you forget the conjugate?
3. A state is $\frac{1}{\sqrt3}|0\rangle + \sqrt{\frac23}\,e^{i\pi/3}|1\rangle$. Find the probabilities in the basis $|0\rangle,|1\rangle$ and in the basis $|+\rangle,|-\rangle$.
4. Is $\frac{1}{\sqrt2}$ times the matrix with rows $(1, i)$ and $(i, 1)$ unitary? What does it do to $|0\rangle$?
5. Show that $HXH = Z$ by multiplying the matrices. Say in words what this means.
6. **Code:** in the example notebook, plot $\left|\frac12+\frac12 e^{i\varphi}\right|^2$ for $\varphi$ from 0 to 360°. Then give the second path the size 0.3 and the first 0.7. Can the two still cancel completely?

---

## **AI Tool Demo**

Ask an AI tool: *"Why do we need complex numbers in quantum mechanics?"* Then check:

- Does it give an **experiment** that fails without phases, or only formulas?
- Ask it to multiply $H\,Z\,H$ step by step, and verify the result with NumPy.

---

## **Reading**

- Nielsen and Chuang, sections 2.1 (linear algebra) and 2.2 (postulates)
- [Quantum Country](https://quantum.country/qcvc), *Quantum computing for the very curious*, first part
- Optional, for the curious: [Geometric Quantum Mechanics](https://arxiv.org/abs/quant-ph/9906086)

**Next:** [02b, the Bloch sphere and rotation gates](02b-bloch-sphere-rotations.md)
