# **Lecture 2b: The Bloch Sphere and Rotation Gates**

*A picture of every possible qubit*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 3 – A picture of every qubit

---

## **How many numbers describe a qubit?**

$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ has two complex numbers, so four real ones. But:

- the length is 1: one number less,
- the global phase cannot be seen: one number less.

**Two real numbers are left.** We choose two angles:

```math
|\psi\rangle = \cos\frac{\theta}{2}\,|0\rangle + e^{i\varphi}\sin\frac{\theta}{2}\,|1\rangle
```

with $0\le\theta\le\pi$ and $0\le\varphi<2\pi$.

---

## **Two angles are a point on a globe**

![The Bloch sphere](images/week02/bloch-sphere.png)

- $\theta$ is like latitude: how much $|0\rangle$, how much $|1\rangle$.
- $\varphi$ is like longitude: the relative phase.

---

## **Six important points**

| State | $\theta$ | $\varphi$ | Place |
| --- | --- | --- | --- |
| $\vert 0\rangle$ | 0 | – | north pole |
| $\vert 1\rangle$ | 180° | – | south pole |
| $\vert +\rangle = (\vert 0\rangle + \vert 1\rangle)/\sqrt2$ | 90° | 0 | $+x$ |
| $\vert -\rangle = (\vert 0\rangle - \vert 1\rangle)/\sqrt2$ | 90° | 180° | $-x$ |
| $\vert {+}i\rangle = (\vert 0\rangle + i\vert 1\rangle)/\sqrt2$ | 90° | 90° | $+y$ |
| $\vert {-}i\rangle = (\vert 0\rangle - i\vert 1\rangle)/\sqrt2$ | 90° | 270° | $-y$ |

**Orthogonal states are opposite points.** This is the half angle from week 1: "up" and "down" are 180° apart in space and perpendicular as vectors.

---

## **Reading probabilities from the sphere**

Measuring in the basis $|0\rangle, |1\rangle$:

```math
P(0) = \cos^2\frac{\theta}{2} = \frac{1+z}{2}, \qquad P(1) = \sin^2\frac{\theta}{2} = \frac{1-z}{2}
```

Here $z = \cos\theta$ is the height of the point. The same works for the other axes:

```math
P(+) = \frac{1+x}{2}, \qquad P(+i) = \frac{1+y}{2}
```

On the equator the result 0/1 is completely random. Near the north pole it is almost always 0.

**Check yourself:** where is the state if $P(0) = 1/2$ and $P(+) = 1$? And if $P(0)=P(+)=1/2$?

---

## **Gates turn the sphere**

Every single-qubit gate is a **rotation** of the sphere around some axis.

![Rotations around x, y and z](images/week02/rotations.png)

| Gate | Rotation |
| --- | --- |
| $X, Y, Z$ | 180° around the $x$, $y$ or $z$ axis |
| $H$ | 180° around the axis halfway between $x$ and $z$ |

---

## **Rotation gates**

```math
R_y(\theta) = \begin{bmatrix} \cos\frac\theta2 & -\sin\frac\theta2 \\ 
\sin\frac\theta2 & \cos\frac\theta2 \end{bmatrix}, \qquad
R_z(\theta) = \begin{bmatrix} e^{-i\theta/2} & 0 \\ 
0 & e^{i\theta/2} \end{bmatrix}
```

```math
R_x(\theta) = \begin{bmatrix} \cos\frac\theta2 & -i\sin\frac\theta2 \\ 
-i\sin\frac\theta2 & \cos\frac\theta2 \end{bmatrix}
```

- $R_y$ has only real numbers: it is the arrow rotation of week 1.
- $R_z$ changes only the phase $\varphi$.
- $R_y$ and $R_z$ together reach **every** point: $|\psi\rangle = R_z(\varphi)\,R_y(\theta)|0\rangle$, up to a global phase.

---

## **One formula for all three (optional)**

For $P = X, Y$ or $Z$ we have $P^2 = I$. Put this into the series of the exponential:

```math
e^{-i\theta P/2} = \cos\frac\theta2\, I - i\sin\frac\theta2\, P
```

The even terms give the cosine and the odd terms give the sine, as in $e^{i\varphi} = \cos\varphi + i\sin\varphi$.

This is why you will see $R_x(\theta) = e^{-i\theta X/2}$ in books and in code.

---

## **Live simulation: the Bloch sphere**

![The Bloch sphere simulator after one rotation](images/week02/sim-bloch-rx.png)

**Open:** [examples/02/bloch-sphere.html](examples/02/bloch-sphere.html) (download it and open it in a browser)

---

## **Try these in the simulator**

![The path of two Hadamard gates, and a longer circuit](images/week02/sim-bloch-path.png)

1. Start at $|0\rangle$. Which single rotation takes you to $|+\rangle$?
2. Apply $H$ twice and watch the path.
3. Apply $R_x(90^\circ)$ then $R_z(90^\circ)$. Reset, and use the other order. Is the result the same?
4. Press Measure many times. What happens to the point?

---

## **The order of gates matters**

- $R_x(90^\circ)$, then $R_z(90^\circ)$: the point goes to $|+\rangle$.
- $R_z(90^\circ)$, then $R_x(90^\circ)$: the point goes to $|{-}i\rangle$.

Turning a book around two axes shows the same effect. Matrices do not commute in general: $AB \ne BA$.

---

## **The same in Python**

A rotation is one line, and the point on the sphere is three expectation values:

```python
return np.cos(t) * I - 1j * np.sin(t) * P
```

```text
start:      [0.0, 0.0, 1.0]
Rx then Rz: [1.0, 0.0, 0.0]
Rz then Rx: [0.0, -1.0, 0.0]
```

In a product of matrices the gate on the **right** acts first. In a circuit drawing the gate on the **left** acts first.

Full code: [examples/02/rotations.ipynb](examples/02/rotations.ipynb)

---

## **Our circuit library: PennyLane**

From now on we write circuits as lists of gates:

```python
@qml.qnode(dev)
def circuit(theta, phi):
    qml.RY(theta, wires=0)
    qml.RZ(phi, wires=0)
    return qml.probs(wires=0)
```

```text
0: ──RY(1.05)──RZ(1.57)─┤  Probs
P(0), P(1): [0.75 0.25]
```

**Check yourself:** $\theta = 60^\circ$, so $P(0) = \cos^2 30^\circ$. Does the output agree? Why does $\varphi$ not matter here?

---

## **What the sphere cannot show**

- It shows **one** qubit. Two qubits need 6 real numbers, and no simple picture exists (week 4).
- One measurement does not give you the point. It gives one bit, and the point jumps to one of two opposite places.
- To find the point you need many copies of the state, measured along $x$, $y$ and $z$.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Bloch sphere | every qubit state is a point, given by $\theta$ and $\varphi$ |
| Opposite points | orthogonal states |
| Height $z$ | $P(0) - P(1)$ |
| Gate | rotation of the sphere |
| $R_y, R_z$ | enough to reach every state |

---

## **Exercises**

1. Find $\theta$ and $\varphi$ for $\frac{1}{2}|0\rangle + \frac{\sqrt3}{2}\,i\,|1\rangle$. Mark the point on a sketch.
2. Use the $R_y$ matrix to compute $R_y(90^\circ)|0\rangle$ and $R_y(360^\circ)|0\rangle$. What is surprising in the second one, and why can nobody see it?
3. Show that $R_z(\theta)$ does not change $P(0)$ for any state.
4. Without matrices: what does $X$ do to $|+\rangle$? What does $Z$ do to $|{+}i\rangle$? Use the sphere, then check by multiplying.
5. Verify that $H = \frac{1}{\sqrt2}(X+Z)$. How does this fit with "the axis halfway between $x$ and $z$"?
6. **Code:** choose three random angles, apply $R_x$, $R_y$, $R_z$ to $|0\rangle$, and check that $x^2+y^2+z^2 = 1$. Repeat for 1000 random choices.
7. **Code:** estimate the point of an unknown state from 300 measurements, 100 along each axis. How large is the error?

---

## **Reading**

- Nielsen and Chuang, section 1.2 (qubits) and section 4.2 (single-qubit gates)
- [Quantum gates](https://pennylane.ai/codebook/single-qubit-gates) in the PennyLane Codebook

**Next week:** [one qubit as an AI model](03-one-qubit-ai-model.md). We let an algorithm choose the rotation angles.
