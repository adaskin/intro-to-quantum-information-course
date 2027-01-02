# **Lecture 3: One Qubit as an AI Model**

*Can a single qubit learn sin(x)?*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **Today**

We have a state that we can turn with angles. A machine learning model is a function that we can turn with weights. Let's join the two.

1. **Part 1 – From measurement to a number:** eigenvalues, Hermitian matrices, expectation
2. **Part 2 – The model:** encode, turn, measure, train
3. **Part 3 – What it can and cannot learn:** the limits of one qubit, and gradients

**From last week you need:** the Bloch sphere, $R_x, R_y, R_z$, probability = $|\text{inner product}|^2$.

---

# Part 1 – From measurement to a number

---

## **Recap by hand**

Start with $|0\rangle$ and apply $R_y(60^\circ)$.

1. Write the state with numbers.
2. Find $P(0)$ and $P(1)$.
3. Mark the point on a sketch of the Bloch sphere. What is its height $z$?

*Answers: $0.87|0\rangle + 0.5|1\rangle$; 3/4 and 1/4; $z = 1/2$.*

---

## **Why we need a number**

A model should answer with a **number** such as 0.37. A measurement gives only one of two results.

**Idea:** give each result a value, and take the **average** over many runs.

- result 0 gets the value $+1$
- result 1 gets the value $-1$

```math
\langle Z\rangle = (+1)\cdot P(0) + (-1)\cdot P(1)
```

This average is called the **expectation value**. It lies between $-1$ and $+1$, and it is the height $z$ on the Bloch sphere.

---

## **Each run is random, the average is not**

![Averages of 10, 100 and 1000 shots](images/week03/averages.png)

One run is called a **shot**. With $n$ shots the error of the average shrinks like $1/\sqrt n$: for 10 times more precision we need 100 times more shots.

**Check yourself:** can one experiment with 10 shots give the average 0.5? Can it give −0.2?

---

## **A matrix that holds the question**

Put the values $+1, -1$ and the states $|0\rangle, |1\rangle$ into one object:

```math
Z = (+1)\,|0\rangle\langle 0| + (-1)\,|1\rangle\langle 1| = \begin{bmatrix} 1 & 0 \\ 
0 & -1 \end{bmatrix}
```

Look at what $Z$ does to the two special states:

```math
Z|0\rangle = +1\,|0\rangle, \qquad Z|1\rangle = -1\,|1\rangle
```

The direction does not change, only a number appears in front.

---

## **Eigenvectors and eigenvalues**

> If $M|v\rangle = \lambda|v\rangle$, then $|v\rangle$ is an **eigenvector** of $M$ and the number $\lambda$ is its **eigenvalue**.

Most vectors are turned by a matrix. Eigenvectors are the special ones that are only stretched.

**What they mean for a measurement:**

- the **eigenvalues** are the possible results,
- the **eigenvectors** are the states that give this result with certainty,
- after the result, the state **is** that eigenvector.

We will meet them again in week 6 (phase kickback), week 9 (phase estimation) and week 13 (VQE).

---

## **Example: eigenvectors of X by hand**

Solve $X|v\rangle = \lambda|v\rangle$ with components $a, b$:

```math
\begin{bmatrix} 0 & 1 \\ 
1 & 0 \end{bmatrix}\begin{bmatrix} a \\ 
b \end{bmatrix} = \begin{bmatrix} b \\ 
a \end{bmatrix} = \lambda\begin{bmatrix} a \\ 
b \end{bmatrix}
```

So $b = \lambda a$ and $a = \lambda b$, which gives $\lambda^2 = 1$.

- $\lambda = +1$: $b = a$, the state $|+\rangle$
- $\lambda = -1$: $b = -a$, the state $|-\rangle$

Measuring $X$ asks the question "+ or −?" from last week.

---

## **Hermitian matrices**

Measurement results are real numbers, and different results belong to orthogonal states. The matrices with exactly this property satisfy

```math
M^\dagger = M
```

They are called **Hermitian**. In quantum mechanics, such a matrix is called an **observable**.

| | Hermitian | Unitary |
| --- | --- | --- |
| Condition | $M^\dagger = M$ | $U^\dagger U = I$ |
| Eigenvalues | real numbers | points on the unit circle |
| Role | a question (measurement) | an action (gate) |

$X$, $Y$, $Z$ and $H$ are both.

---

## **The expectation in one line**

Write $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$. Then

```math
\langle\psi|Z|\psi\rangle = |\alpha|^2 - |\beta|^2 = P(0) - P(1) = \langle Z\rangle
```

This works for every observable $M$: the average result is $\langle M\rangle = \langle\psi|M|\psi\rangle$.

```text
exact <Z>: 0.5
    10 shots: 0.4
   100 shots: 0.38
  1000 shots: 0.48
 10000 shots: 0.503
```

---

# Part 2 – The model

---

## **The task: regression**

Given examples $(x_i, y_i)$, find a function $f$ with $f(x_i)\approx y_i$ that also works for **new** $x$.

Here $y = \sin(x)$. We know the answer, so we can see exactly what the model can do.

| Neural network | One-qubit model |
| --- | --- |
| input $x$ | angle of a rotation |
| weights | angles of other rotations |
| output | $\langle Z\rangle$ |
| training | the same: loss and gradient |

---

## **The circuit**

![The one-qubit model](images/week03/model-circuit.png)

1. **Encode** the data: $R_y(x)$ turns the qubit by the angle $x$.
2. **Turn** with trainable angles $w_1, w_2, w_3$. Three rotations can make any rotation of the sphere.
3. **Measure** $\langle Z\rangle$. This is the prediction $f(x)$.

---

## **Training**

**Loss:** how wrong are we on average?

```math
L(w) = \frac1N\sum_i \big(f(x_i; w) - y_i\big)^2
```

**Gradient:** in which direction does the loss grow fastest? Take a small step the other way:

```math
w \leftarrow w - \eta\,\nabla L(w)
```

**Honest evaluation:** keep 20% of the data away from training, and measure the loss on it at the end.

---

## **The model in PennyLane**

```python
for layer in w:
    qml.RY(x, wires=0)            # encode the data
    qml.RZ(layer[0], wires=0)     # turn with the weights
    qml.RY(layer[1], wires=0)
    qml.RX(layer[2], wires=0)
return qml.expval(qml.PauliZ(0))  # the prediction
```

The training step is the same as for a neural network in PyTorch:

```python
loss = torch.mean((model(x[train], w) - y[train])**2)
loss.backward()
optimizer.step()
```

Full code: [examples/03/one-qubit-model.ipynb](examples/03/one-qubit-model.ipynb)

---

## **Result: one qubit learned sin(x)**

```text
sin(x),  data used once:  test loss 0.000
```

The model has only three weights, and it fits points that it has never seen.

**Check yourself:** what would a neural network need for the same task?

---

# Part 3 – What it can and cannot learn

---

## **Now try cos(2x)**

Before we run it, **guess**: will it work?

```text
cos(2x), data used once:  test loss 0.477
```

Always answering 0 gives a loss of about 0.5, so the model learned almost nothing. More training does not help. Why?

---

## **The Bloch sphere tells us why**

![The height of the turned point](images/week03/height-of-a-point.png)

- After $R_y(x)$ the point is $(\sin x,\ 0,\ \cos x)$.
- The weights turn the whole sphere. The height after the turn is the overlap of this point with one **fixed** direction $(a, b, c)$.

```math
f(x) = a\,\sin x + c\,\cos x, \qquad a^2 + c^2 \le 1
```

---

## **What this means**

Whatever we train, the model is a mix of $\sin x$ and $\cos x$. It is one wave with **frequency 1**.

- $\sin(x)$: choose $a = 1,\ c = 0$. Perfect.
- $\cos(2x)$: has frequency 2. Impossible. The best answer is $f = 0$, with loss $\frac12$.
- $2\sin(x)$: right frequency but too large, because $a^2+c^2\le1$. We must scale the output.

The problem is not the training and not the data. It is the **model family**. In machine learning this is called limited **expressivity**.

---

## **A fix: use the data twice**

![Encoding the data twice](images/week03/two-encodings.png)

If we encode $x$ twice, angles can add up: $\cos(x + x) = \cos(2x)$.

```text
cos(2x), data used once:  test loss 0.477
cos(2x), data used twice: test loss 0.000
```

---

## **Three trained models**

![sin(x), cos(2x) with one and with two encodings](images/week03/fits.png)

With $L$ encodings the model can hold the frequencies $0, 1, \dots, L$. It is a **Fourier series**. We come back to this in week 7, when we know the Fourier transform.

---

## **How do we get a gradient from a quantum computer?**

On a simulator, PyTorch uses the chain rule through all matrices. On a real device we cannot look inside the circuit.

Each rotation angle enters as a single wave, $f(w) = A\cos w + B\sin w + C$. For such a function there is an **exact** rule:

```math
\frac{df}{dw} = \frac{f(w + 90^\circ) - f(w - 90^\circ)}{2}
```

This is the **parameter-shift rule**: run the same circuit twice, with the angle shifted. The cost is 2 circuits for every weight, for every step.

---

## **Check the rule**

```text
chain rule:      -0.15137
parameter shift: -0.15137
```

A neural network gets all gradients for about the price of **one** extra run (backpropagation). A quantum model pays **two runs per weight**. Remember this in week 13.

---

## **An honest summary of our AI model**

- It works, and it shows every part of a quantum machine learning model: encode, turn, measure, train.
- A classical computer simulates it in a few lines. There is **no** quantum advantage here.
- Its limits come from how the data enters. This stays true for larger models.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Observable | Hermitian matrix that holds the question |
| Eigenvalues | the possible results |
| Eigenvectors | states with a certain result |
| Expectation | $\langle\psi\vert M\vert\psi\rangle$, the average result |
| Model | encode $x$, turn with weights, measure $\langle Z\rangle$ |
| Expressivity | data used $L$ times gives frequencies up to $L$ |

---

## **Exercises**

1. Find the eigenvalues and eigenvectors of $Y$ by hand. Check that the eigenvectors are orthogonal. (Do not forget the conjugate.)
2. For $|\psi\rangle = \frac35|0\rangle + \frac45|1\rangle$ compute $\langle Z\rangle$ and $\langle X\rangle$. Check with the Bloch sphere that $x^2+z^2 = 1$.
3. Show that every Hermitian $2\times2$ matrix can be written as $a_0I + a_1X + a_2Y + a_3Z$ with real numbers.
4. How many shots do you need to know $\langle Z\rangle$ with an error of about 0.01?
5. The circuit encodes with $R_z(x)$ instead of $R_y(x)$. What can it learn now? Think with the sphere first, then test it.
6. **Code:** in the example notebook, train one, two and three layers on $\sin(x) + \frac12\cos(3x)$, scaled so that it stays between −1 and 1. Explain the three losses.
7. **Code:** add noise to the training data. Do more layers always give a better test loss?

More practice for weeks 1–3: [homework 1](hws-projects/hw1.md).

---

## **AI Tool Demo**

Ask an AI tool to write a PennyLane circuit that learns $\cos(3x)$ with one qubit. Before you run it, **predict** from today's rule whether it can work:

- How many times does it encode $x$?
- Does it keep a test set?
- If the loss stays high, ask the tool why, and compare its answer with our explanation.

---

## **Reading**

- [Effect of data encoding on the expressive power of variational quantum machine learning models](https://arxiv.org/abs/2008.08605), Schuld, Sweke and Meyer (2021)
- [Quantum models as Fourier series](https://pennylane.ai/qml/demos/tutorial_expressivity_fourier_series), PennyLane demo
- [Data re-uploading for a universal quantum classifier](https://arxiv.org/abs/1907.02085), Pérez-Salinas and others (2020)

**Next week:** [two qubits and entanglement](04a-two-qubits-entanglement.md)
