# **Lecture 4a: Two Qubits and Entanglement**

*Two photons that no longer have separate stories*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Question | Math we need |
| --- | --- | --- |
| 1 (45 min) | How do we write the state of two qubits? | tensor product |
| 2 (45 min) | What can two qubits do that two coins cannot? | Bell states, $4\times4$ matrices |
| 3 (45 min) | Is this only hidden information? | the CHSH game ([Lecture 4b](04b-chsh-bell-test.md)) |

---

# Part 1 – The state of two qubits

---

## **Why one vector per photon is not enough**

Some crystals turn one blue photon into **two red photons**. Measure both with filters at the same angle:

![Results of entangled pairs and of two coins](images/week04/correlations.png)

Each photon alone looks like a fair coin. Only the **pair** has a pattern. We need one vector for the whole pair.

---

## **Start with two coins**

Coin A shows heads with probability 0.6, coin B with 0.2. All four results for the pair:

| | B heads (0.2) | B tails (0.8) |
| --- | --- | --- |
| **A heads (0.6)** | 0.12 | 0.48 |
| **A tails (0.4)** | 0.08 | 0.32 |

For independent coins we **multiply every number of A with every number of B**.

For two qubits we do exactly this, with amplitudes in place of probabilities.

---

## **The tensor product**

```math
\begin{bmatrix} a_0 \\ 
a_1 \end{bmatrix} \otimes \begin{bmatrix} b_0 \\ 
b_1 \end{bmatrix} =
\begin{bmatrix} a_0 b_0 \\ 
a_0 b_1 \\ 
a_1 b_0 \\ 
a_1 b_1 \end{bmatrix}
\begin{matrix} \leftarrow 00 \\ 
\leftarrow 01 \\ 
\leftarrow 10 \\ 
\leftarrow 11 \end{matrix}
```

- The symbol $\otimes$ is read "tensor".
- The positions are the numbers 0, 1, 2, 3 written in binary.
- We also write $|a\rangle\otimes|b\rangle = |a\rangle|b\rangle = |ab\rangle$.

---

## **By hand**

```math
|0\rangle\otimes|1\rangle = \begin{bmatrix} 1 \\ 
0 \end{bmatrix} \otimes \begin{bmatrix} 0 \\ 
1 \end{bmatrix} = \begin{bmatrix} 0 \\ 
1 \\ 
0 \\ 
0 \end{bmatrix} = |01\rangle
```

With kets we multiply out the brackets, as with polynomials:

```math
\frac{|0\rangle + |1\rangle}{\sqrt2} \otimes |0\rangle = \frac{|00\rangle + |10\rangle}{\sqrt2}
```

**Check yourself:** write $|1\rangle\otimes|0\rangle$ as a column. Is $|a\rangle\otimes|b\rangle$ the same as $|b\rangle\otimes|a\rangle$?

---

## **The general state of two qubits**

```math
|\psi\rangle = \alpha_{00}|00\rangle + \alpha_{01}|01\rangle + \alpha_{10}|10\rangle + \alpha_{11}|11\rangle
```

- The four vectors $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ are an orthonormal basis of $\mathbb{C}^4$.
- Measuring both qubits gives the result $ij$ with probability $|\alpha_{ij}|^2$.
- All four probabilities together are 1.

Nothing else changes. It is the same quantum mechanics as in week 2, with longer vectors.

---

## **Every new qubit doubles the vector**

| Qubits | Amplitudes | Memory for the vector |
| --- | --- | --- |
| 2 | 4 | 64 bytes |
| 10 | 1024 | 16 kB |
| 30 | about $10^9$ | 17 GB (a good laptop) |
| 50 | about $10^{15}$ | 18 million GB |

- This is why simulating a large quantum computer is hard.
- It does **not** mean that a quantum computer gives you $2^n$ answers. A measurement gives only $n$ bits.

---

## **Measuring only the first qubit**

Take $|\psi\rangle = \frac12|00\rangle + \frac12|01\rangle + \frac{1}{\sqrt2}|10\rangle$.

1. The first qubit gives 0 in the terms $|00\rangle$ and $|01\rangle$:

```math
P(0) = \tfrac14 + \tfrac14 = \tfrac12
```

2. After the result 0, keep only these terms and make the length 1 again:

```math
\frac{\frac12|00\rangle + \frac12|01\rangle}{\sqrt{1/2}} = |0\rangle \otimes \frac{|0\rangle+|1\rangle}{\sqrt2}
```

**Check yourself:** what is the state of the second qubit after the result 1?

---

## **Gates on two qubits**

A gate $A$ on the first and $B$ on the second qubit is the matrix $A\otimes B$. It follows one rule:

```math
(A\otimes B)\,(|a\rangle\otimes|b\rangle) = A|a\rangle \otimes B|b\rangle
```

Put the matrix $B$ into every entry of $A$:

```math
H\otimes I = \frac{1}{\sqrt2}\begin{bmatrix} I & I \\ 
I & -I \end{bmatrix} = \frac{1}{\sqrt2}\begin{bmatrix} 1&0&1&0 \\ 
0&1&0&1 \\ 
1&0&-1&0 \\ 
0&1&0&-1 \end{bmatrix}
```

"A gate on only one qubit" means: the identity $I$ on the other one.

---

## **The CNOT gate**

Gates of the form $A\otimes B$ never let the qubits talk to each other. We need one gate that does.

![The CNOT gate](images/week04/cnot-circuit.png)

**CNOT** flips the target when the control is 1:

```math
|00\rangle\to|00\rangle, \quad |01\rangle\to|01\rangle, \quad |10\rangle\to|11\rangle, \quad |11\rangle\to|10\rangle
```

In other words $|c, t\rangle \to |c,\; t\oplus c\rangle$, where $\oplus$ is XOR.

---

## **CNOT as a matrix**

The columns are the images of $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ (week 2: "read the columns"):

```math
\text{CNOT} = \begin{bmatrix} 1&0&0&0 \\ 
0&1&0&0 \\ 
0&0&0&1 \\ 
0&0&1&0 \end{bmatrix} = \begin{bmatrix} I & 0 \\ 
0 & X \end{bmatrix}
```

- Top left block: control 0, do nothing.
- Bottom right block: control 1, apply $X$.

**A useful fact:** CNOT and the one-qubit gates together can build every quantum circuit.

---

## **The same in Python**

`np.kron` is the tensor product:

```python
print("|0>|1> =", np.kron(zero, one))
print("H on the first qubit:\n", np.kron(H, I).round(2))
```

```text
|0>|1> = [0 1 0 0]
```

Full code: [examples/04/two-qubits.ipynb](examples/04/two-qubits.ipynb)

---

# Part 2 – Entanglement

---

## **Two gates make an entangled pair**

![The Bell circuit](images/week04/bell-circuit.png)

```math
|00\rangle \;\xrightarrow{\;H\text{ on the first}\;}\; \frac{|00\rangle + |10\rangle}{\sqrt2} \;\xrightarrow{\;\text{CNOT}\;}\; \frac{|00\rangle + |11\rangle}{\sqrt2} = |\Phi^+\rangle
```

Measure it: half of the time 00, half of the time 11, and **never** 01 or 10. These are the results of the photon pairs.

---

## **In Python**

```python
bell = CNOT @ np.kron(H, I) @ start
results = rng.choice(["00", "01", "10", "11"], size=1000, p=bell**2)
```

```text
Bell state: [0.707 0.    0.    0.707]
{'00': 471, '11': 529}
```

---

## **This is not a product**

Can we find $a_0, a_1, b_0, b_1$ with

```math
(a_0|0\rangle + a_1|1\rangle)\otimes(b_0|0\rangle + b_1|1\rangle) = \frac{|00\rangle + |11\rangle}{\sqrt2}\;?
```

We need $a_0b_1 = 0$ (there is no $|01\rangle$). So $a_0 = 0$ or $b_1 = 0$.

- If $a_0 = 0$, then $a_0b_0 = 0$, but it must be $1/\sqrt2$.
- If $b_1 = 0$, then $a_1b_1 = 0$, but it must be $1/\sqrt2$.

**Impossible.** A state that is not a product is called **entangled**. The pair has a state, but the single qubits do not have a state of their own.

---

## **A quick test**

Write the four amplitudes as a table:

```math
\begin{bmatrix} \alpha_{00} & \alpha_{01} \\ 
\alpha_{10} & \alpha_{11} \end{bmatrix}
```

The state is a product exactly when the determinant is zero: $\alpha_{00}\alpha_{11} - \alpha_{01}\alpha_{10} = 0$.

| State | Determinant | Entangled? |
| --- | --- | --- |
| $(\vert 00\rangle + \vert 10\rangle)/\sqrt2$ | $0$ | no |
| $(\vert 00\rangle + \vert 11\rangle)/\sqrt2$ | $1/2$ | yes |
| $(\vert 00\rangle + \vert 01\rangle + \vert 10\rangle + \vert 11\rangle)/2$ | $0$ | no |

*For the AI students:* a product is a table of **rank 1**. Entanglement is rank 2, like a joint probability table that does not split into $p(a)\,p(b)$.

---

## **The four Bell states**

```math
|\Phi^{\pm}\rangle = \frac{|00\rangle \pm |11\rangle}{\sqrt2}, \qquad |\Psi^{\pm}\rangle = \frac{|01\rangle \pm |10\rangle}{\sqrt2}
```

- They are orthogonal to each other, so they are another basis of the two-qubit space.
- The Bell circuit takes $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ to $|\Phi^+\rangle, |\Psi^+\rangle, |\Phi^-\rangle, |\Psi^-\rangle$.
- So the **inverse** circuit (CNOT, then $H$) tells us which Bell state we have.

**Check yourself:** show that $\langle\Phi^+|\Phi^-\rangle = 0$.

---

## **One qubit can change the whole pair**

Start with $|\Phi^+\rangle$. Alice has the first qubit and acts only on it:

| Alice applies | The pair becomes |
| --- | --- |
| $I$ | $(\vert 00\rangle + \vert 11\rangle)/\sqrt2 = \vert\Phi^+\rangle$ |
| $X$ | $(\vert 10\rangle + \vert 01\rangle)/\sqrt2 = \vert\Psi^+\rangle$ |
| $Z$ | $(\vert 00\rangle - \vert 11\rangle)/\sqrt2 = \vert\Phi^-\rangle$ |
| $X$, then $Z$ | $(\vert 01\rangle - \vert 10\rangle)/\sqrt2 = \vert\Psi^-\rangle$ |

She can reach all four Bell states without touching Bob's qubit. Four states means **two bits**.

---

## **Superdense coding**

![The superdense coding circuit](images/week04/superdense-circuit.png)

1. Alice and Bob share a Bell pair (long before the message).
2. Alice has two bits $b_1b_2$. She applies $X$ if $b_2=1$, then $Z$ if $b_1=1$.
3. She sends her **one** qubit to Bob.
4. Bob runs the Bell circuit backwards and reads both bits.

---

## **Superdense coding, simulated**

```python
    if b2: qml.X(0)                     # Alice
    if b1: qml.Z(0)
    qml.CNOT([0, 1]); qml.Hadamard(0)   # Bob
```

```text
Alice sends 00, Bob reads 00
Alice sends 01, Bob reads 01
Alice sends 10, Bob reads 10
Alice sends 11, Bob reads 11
```

**Is this magic?** No. Two qubits travelled in total: one early (the pair), one with the message. But the early one carried no message yet.

---

## **Can entanglement send a message alone?**

Suppose Alice measures her half of $|\Phi^+\rangle$. Bob's qubit "jumps" too.

- Bob sees 0 or 1 with probability 1/2, whether Alice measured or not.
- He cannot see any difference until Alice calls him.

**No message travels faster than light.** We prove this next week, when we ask what Bob sees alone.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| Tensor product | multiply every entry with every entry |
| $n$ qubits | $2^n$ amplitudes, but only $n$ bits from a measurement |
| CNOT | flip the target if the control is 1 |
| Entangled | not a product; the determinant is not zero |
| Bell states | four entangled basis states, made with $H$ and CNOT |
| Superdense coding | one Bell pair and one qubit carry two bits |

---

## **Exercises**

1. Compute $|{+}\rangle\otimes|{-}\rangle$ as a column of four numbers. Is it entangled?
2. Is $\frac12(|00\rangle + |01\rangle + |10\rangle - |11\rangle)$ entangled? Use the determinant.
3. Write the matrix $I\otimes H$. Compare it with $H\otimes I$.
4. Apply CNOT to $|{+}\rangle|{-}\rangle$. Which qubit changed, the control or the target? (Keep your answer. It is the main trick of week 6.)
5. In the state $\frac{1}{\sqrt3}(|00\rangle + |01\rangle + |11\rangle)$, measure the first qubit. Give both probabilities and both states after the measurement.
6. Show that $|\Phi^+\rangle = (|{+}{+}\rangle + |{-}{-}\rangle)/\sqrt2$. So the results are also equal in the $+/-$ basis.
7. **Code:** build $(|000\rangle + |111\rangle)/\sqrt2$ with one $H$ and two CNOTs. Sample it 1000 times.

---

## **AI Tool Demo**

Ask an AI tool: *"Is the state (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2 entangled? Explain."*

- Check the answer with the determinant.
- Then ask the same for your own random state with four different numbers.
- Tools often say "entangled" when they see many terms. The number of terms does not decide.

---

## **Reading**

- Nielsen and Chuang, section 1.3.6 (Bell states) and section 2.3 (superdense coding)
- [Quantum computing for the very curious](https://quantum.country/qcvc), the part on multi-qubit states

**Next part:** [Lecture 4b, the CHSH game](04b-chsh-bell-test.md). Could the two photons simply agree on their answers in advance?
