# **Lecture 13b: Quantum Machine Learning**

*What works, what does not, and how to find out*

*Prepared/written with the help of DeepSeek AI and Claude*

---

# Part 2 – Classifiers and kernels

---

## **Two ways to learn with a circuit**

| | Trained circuit | Quantum kernel |
| --- | --- | --- |
| Idea | the circuit **is** the model | the circuit measures **similarity** |
| Quantum part | data gates and trained gates | only data gates |
| Training | gradients, many steps | a classical SVM does it |
| Like | a neural network | a support vector machine |

The task today: two classes of points in the plane (the "two moons" data set), 200 points for training and 200 new points for the test.

---

## **First question: how does the data go in?**

| Method | Qubits for $n$ numbers | Gates | Example |
| --- | --- | --- | --- |
| **Angles** | $n$ | $n$ | $R_x(x_1)$ on qubit 1, $R_x(x_2)$ on qubit 2 |
| **Angles, again and again** | fewer | more layers | week 3: more frequencies |
| **Amplitudes** | $\log_2 n$ | about $n$ | $\sum_k x_k\vert k\rangle$ (and length 1) |

Amplitudes look wonderful: 1000 numbers in 10 qubits! But to write them we need about 1000 gates. **Loading the data can cost more than the whole computation.**

---

## **A circuit as a classifier**

The model of week 3 with two qubits. The sign of $\langle Z\rangle$ gives the class.

```python
    for layer in w:
        for q in range(2):
            qml.RX(x[..., q], wires=q)               # the data
            qml.Rot(*layer[q], wires=q)              # the weights
        qml.CZ([0, 1])
    return qml.expval(qml.Z(0))
```

```text
quantum circuit, 30 weights: 93.5% on new points
```

Full code: [examples/13/quantum-ml.ipynb](examples/13/quantum-ml.ipynb)

---

## **Recap: what is a kernel?**

A kernel $k(x,z)$ is a number that says **how similar** two points are. 1 means equal, 0 means very different.

The most popular one is the RBF kernel: $\;k(x,z) = e^{-\gamma\,\|x-z\|^2}$

A **support vector machine** (SVM) needs only these numbers. It gives a new point the class of the similar training points:

```math
f(x) = \sum_j w_j\,k(x, x_j) + b
```

Every kernel is secretly an **inner product** of two longer vectors: $k(x,z) = \phi(x)\cdot\phi(z)$.

---

## **Quantum states are long vectors**

Encode a point in a state: $|\phi(x)\rangle = U(x)|0\rangle$. The inner product of two states is a similarity:

```math
k(x,z) = |\langle\phi(x)|\phi(z)\rangle|^2
```

![Circuit for a quantum kernel](images/week13/kernel-circuit.png)

**How to measure it:** encode $x$, then undo the encoding of $z$. The probability of 00 is the kernel. If $x=z$, everything is undone, and we always read 00.

---

## **By hand: one qubit**

Encode with $R_y(x)$: $\;|\phi(x)\rangle = \cos\frac x2|0\rangle + \sin\frac x2|1\rangle$.

```math
\langle\phi(x)|\phi(z)\rangle = \cos\tfrac x2\cos\tfrac z2 + \sin\tfrac x2\sin\tfrac z2 = \cos\tfrac{x-z}{2}
```

```math
k(x,z) = \cos^2\tfrac{x-z}{2}
```

For $x=z$: 1. For $x - z = \pi$: 0, the two states are orthogonal.

This kernel is easy to compute without a quantum computer. An interesting one must be **hard** for a normal computer **and useful** for the data. Both together is difficult.

---

## **Two kernels, the same data**

![Borders between the classes for two kernels](images/week13/moons.png)

```text
quantum kernel + SVM: 93.5% on new points
logistic regression:  90.0%
RBF kernel + SVM:     90.0%
neural network, 33 weights: 91.5%
```

**The quantum kernel wins!** ... or does it?

---

## **Check before you celebrate**

With 200 test points, the accuracy has an error of about 2%. So one data set says almost nothing. We repeat it with **ten** new data sets:

```text
RBF kernel:     92.8% (from 90.5% to 95.5%)
quantum kernel: 91.5% (from 87.5% to 93.5%)
```

Now the **classical** kernel is a little better.

**This is the most important slide of today.** With one lucky data set, we could have written a wrong paper.

---

# Part 3 – An honest look

---

## **Problem 1: flat landscapes**

Random deep circuits. How large is a typical gradient?

![Variance of the gradient](images/week13/plateau.png)

With each new qubit, the variance falls by **one half**. With 50 qubits it is about $10^{-15}$: the landscape is completely flat. This is a **barren plateau**.

---

## **Why is it flat?**

A random state of many qubits looks the same from every side. Every mean value is very near 0, and a small change of one angle changes nothing.

**What does it cost?** We estimate the gradient from $S$ runs, with an error of about $\frac{1}{\sqrt S}$. To see a gradient of size $g$, we need

```math
S \approx \frac{1}{g^2}
```

If $g^2$ falls like $2^{-n}$, we need $2^n$ runs. The quantum advantage is gone.

---

## **The other side of the coin**

We can avoid flat landscapes: short circuits, local measurements, circuits with symmetry, a good start.

**But:** the same structure often makes the circuit **easy to simulate** on a normal computer. Cerezo and others showed this for many known cases, and ask: [does no barren plateau mean that we can simulate it classically?](https://arxiv.org/abs/2312.09121) (2025)

| Circuit | Trainable? | Hard to simulate? |
| --- | --- | --- |
| Random and deep | no | yes |
| Simple structure | yes | often no |
| **What we need** | **yes** | **yes** |

To find circuits for the last row is an open research question.

---

## **Problem 2: gradients are expensive**

The parameter-shift rule (week 3) needs **two circuits for every weight**, and every circuit needs many runs.

**By hand:** 1000 weights, 1000 runs per circuit:

```math
2\cdot1000\cdot1000 = 2 \text{ million runs for one gradient step and one data point}
```

Backpropagation in a neural network gives **all** gradients for the price of a few forward passes. This is why networks with billions of weights are possible.

---

## **What do careful tests say?**

- **Bowles, Ahmed, Schuld** ([2024](https://arxiv.org/abs/2403.07059)): 12 popular quantum models on 160 data sets. Simple classical models were usually **better**. And when the entanglement was removed, the quantum models were often just as good.
- **Siraj, Habib, Ruban** ([2026](https://arxiv.org/abs/2611.05442)): medical data, equal conditions for all. The quantum kernel was **as good as** the RBF kernel, but not better.

So for normal data (images, tables, text) there is no sign of an advantage today. All these tests are small, because we simulate the circuits. Nobody knows what happens with 1000 good qubits.

---

## **Where could it help?**

- **Data with a hidden period.** There is a proof of an advantage for a data set made from the discrete logarithm ([2021](https://arxiv.org/abs/2010.02174)). The data is artificial, but the proof is real. Shor again!
- **Data that is quantum.** If the data comes from a quantum experiment, a quantum computer can learn from it with far fewer experiments ([2022](https://arxiv.org/abs/2112.00778)).
- **Chemistry and materials:** use a quantum computer to **make** training data for a classical AI model.

**The rule of this course:** a quantum computer needs structure that fits to it.

---

## **The other direction: AI for quantum**

This works **today**, and it is a good field for AI engineers:

- **Decoders:** a neural network reads the syndromes of the surface code and finds the error (week 11). Google's AlphaQubit ([2024](https://www.nature.com/articles/s41586-024-08148-8)) made fewer mistakes than the standard decoders in tests.
- **Calibration:** find the best pulses for hundreds of qubits.
- **Circuit design:** make circuits shorter.
- **Writing and checking code** with AI tools, as in our AI Tool Demos.

---

## **How to read a QML paper**

Ask these questions. They are also useful for your project:

1. Which **classical** model is the comparison? Was it tuned with the same care?
2. How **large** is the data? How many data sets and random seeds?
3. Real machine or simulation? With noise? With a finite number of runs?
4. What is the cost of **loading the data**?
5. What happens if you remove the **entanglement**?
6. Does it still work with more qubits?

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Variational method | the mean value is never below the smallest eigenvalue |
| VQE, QAOA | train a circuit for an energy or a cost |
| Quantum kernel | similarity = overlap of two states |
| Barren plateau | deep random circuits have no useful gradient |
| Gradient cost | two circuits for every weight |
| Today | no advantage for normal data; AI for quantum works |

---

## **Exercises**

1. Compute $k(x,z)$ for two qubits with $R_y(x_1)$ and $R_y(x_2)$. Write it as a product.
2. Draw the kernel $\cos^2\frac{x-z}{2}$ and the RBF kernel for $z=0$. What is the difference for large $x$?
3. Write $(0.6, 0, 0, 0.8)$ as amplitudes of two qubits. Is this state entangled?
4. A model is right for 186 of 200 points. Estimate the error of this accuracy.
5. The variance is $0.5\cdot2^{-n}$. How many runs do you need to see the gradient for 20 qubits?
6. **Code:** remove the CZ gate from the classifier in the notebook. Use ten data sets. Is there a difference?
7. **Discussion:** your manager wants to "use quantum AI for our customer data". What do you answer?

---

## **AI Tool Demo**

Ask an AI tool: *"Write a quantum classifier that beats a classical model on this data."*

- Which classical model does it use for the comparison? Is it a weak one?
- Ask it to repeat the test with ten random seeds.
- Use the checklist of today on its answer.

---

## **Reading**

- J. Bowles, S. Ahmed, M. Schuld, [Better than classical?](https://arxiv.org/abs/2403.07059) (sections 1 and 2)
- M. Schuld and N. Killoran, [Is quantum advantage the right goal for quantum machine learning?](https://arxiv.org/abs/2203.01340)

**Next week:** [your project presentations](14-project-presentations.md)
