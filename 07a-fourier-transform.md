# **Lecture 7a: Waves, Periods and the Fourier Transform**

*How to find a hidden rhythm*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **This week**

| Part | Question | Math we need |
| --- | --- | --- |
| 1 | How do we find the period of a signal? | complex numbers on a circle, the DFT |
| 2 | How does a quantum computer do it? | binary fractions, phase gates ([Lecture 7b](07b-quantum-fourier-transform.md)) |
| 3 | What can we read from the result? | probabilities of peaks ([Lecture 7b](07b-quantum-fourier-transform.md)) |

**Why now?** Breaking RSA (week 10) is a problem about finding a period. This week we build the tool.

---

# Part 1 – Finding a rhythm

---

## **A sound is a sum of waves**

![A signal with two tones and its spectrum](images/week07/sound.png)

- Left: air pressure against time. Can you see the two tones?
- Right: the same signal, sorted by frequency. Now it is easy: 5 and 12 waves per second.

The **Fourier transform** takes us from left to right. Music apps, MP3, JPEG, radio and medical scanners all use it.

---

## **Signals on a computer are vectors**

We measure the signal at $N$ equal steps and get a list of numbers:

```math
x = (x_0, x_1, \ldots, x_{N-1})
```

This is a vector, like a quantum state. We now look at the same vector in another basis: a basis of **waves**.

(Week 2 did the same with two numbers: the basis $|0\rangle,|1\rangle$ and the basis $|{+}\rangle,|{-}\rangle$.)

---

## **Recap: a turning clock hand**

$e^{i\varphi}$ is an arrow of length 1 with the angle $\varphi$ (week 2).

- Multiply: the angles **add**.
- $e^{i360^\circ} = 1$: a full turn brings you back.

Take $N$ equal steps around the circle. One step is

```math
\omega = e^{2\pi i/N}, \qquad \omega^N = 1
```

$\omega^k$ is the clock hand after $k$ steps.

---

## **The N directions on the circle**

![The roots of unity for N = 4 and N = 8](images/week07/roots.png)

For $N=4$: $\omega^0 = 1,\; \omega^1 = i,\; \omega^2 = -1,\; \omega^3 = -i$.

**Check yourself:** what is $\omega^5$ for $N=4$? What is the sum of all four arrows?

---

## **The idea: turn the signal back**

Is there a wave with $k$ full turns in the signal? Test it:

1. Multiply each number $x_n$ by a clock hand that turns $k$ times **backwards**: $\omega^{-kn}$.
2. Add everything.

```math
X_k = \sum_{n=0}^{N-1} x_n\,\omega^{-kn}
```

This is the **discrete Fourier transform** (DFT).

- If the wave is there, the turning stops. All arrows point the same way, and the sum is large.
- If not, the arrows go around in a circle and cancel.

---

## **Arrows that agree, and arrows that cancel**

![Sums of arrows](images/week07/sum-of-arrows.png)

This picture explains the whole week.

```math
\sum_{n=0}^{N-1}\omega^{mn} = \begin{cases} N & \text{if } m \text{ is a multiple of } N \\ 
0 & \text{otherwise} \end{cases}
```

Constructive and destructive interference again.

---

## **The DFT is a matrix**

For $N=4$, with $\omega^{-1} = -i$:

```math
\begin{bmatrix} X_0 \\ 
X_1 \\ 
X_2 \\ 
X_3 \end{bmatrix} =
\begin{bmatrix} 1 & 1 & 1 & 1 \\ 
1 & -i & -1 & i \\ 
1 & -1 & 1 & -1 \\ 
1 & i & -1 & -i \end{bmatrix}
\begin{bmatrix} x_0 \\ 
x_1 \\ 
x_2 \\ 
x_3 \end{bmatrix}
```

- Row $k$ is a clock hand that turns $k$ steps each time.
- The rows are orthogonal to each other. After division by $\sqrt N$ the matrix is **unitary**, so it can be a quantum gate!
- For $N=2$ it is $\begin{bmatrix}1&1\cr1&-1\end{bmatrix}$. You know this matrix.

---

## **By hand**

The signal $x = (2, 1, 0, 1)$:

- $X_0 = 2+1+0+1 = 4$
- $X_1 = 2 + 1\cdot(-i) + 0 + 1\cdot i = 2$
- $X_2 = 2 - 1 + 0 - 1 = 0$
- $X_3 = 2 + 1\cdot i + 0 + 1\cdot(-i) = 2$

```text
DFT: [4. 2. 0. 2.]
```

$X_0$ is always the sum of the signal. $X_1$ and $X_3$ say: there is a wave with one turn.

**Why two entries?** A cosine is two clock hands that turn in opposite directions: $\cos\varphi = \frac12(e^{i\varphi} + e^{-i\varphi})$.

---

## **The DFT in Python**

```python
    return np.exp(-2j * np.pi * np.outer(n, n) / N)
```

```text
5 waves per second, strength 1.00
12 waves per second, strength 0.50
```

- The matrix has $N^2$ entries. For $N=10^6$ this is too slow.
- The **FFT** (fast Fourier transform, 1965) uses the structure of the matrix and needs about $N\log_2 N$ steps. It is one of the most used algorithms in the world.

Full code: [examples/07/fourier.ipynb](examples/07/fourier.ipynb)

---

## **Periodic signals**

A signal has the **period** $r$ if it repeats after $r$ steps: $x_{n+r} = x_n$.

![A pulse every four steps, and its transform](images/week07/periodic.png)

**Rule:** period $r$ in, peaks at the multiples of $N/r$ out.

- Short period: peaks far apart.
- Long period: peaks close together.

---

## **Why the peaks are there**

Pulses at $n = 0, r, 2r, \ldots$ Each pulse adds one arrow with the angle

```math
-360^\circ\cdot\frac{k\,n}{N} \quad\text{for } n = 0, r, 2r, \ldots
```

From one pulse to the next, the arrow turns by $360^\circ\cdot kr/N$.

- If $kr/N$ is a whole number, these are full turns. All arrows agree: **peak**.
- So the peaks are at $k = 0,\; N/r,\; 2N/r,\; \ldots$
- For other $k$ the arrows go around and cancel.

---

## **Live simulation: Fourier and periods**

![The Fourier simulator with period 8](images/week07/sim-fourier.png)

**Open:** [examples/07/fourier.html](examples/07/fourier.html) (download it and open it in a browser)

---

## **A period that does not fit**

![The Fourier simulator with period 5](images/week07/sim-fourier-5.png)

$64/5 = 12.8$ is not a whole number. The peaks are at the nearest numbers 13, 26, 38, 51, and they are a little wide.

1. Move the start of the pulses. What changes on the left? What changes in the probabilities?
2. Find a period with only two peaks.
3. Choose a $k$ next to a peak and look at the arrows.

---

## **Shifting the signal does not move the peaks**

![A shifted signal has the same peaks](images/week07/shift.png)

A shift by $s$ steps turns **every** arrow by the same angle. The length of the sum stays the same.

In quantum language: the shift becomes a phase, and the probabilities do not see it. This will save us in Part 3, because there we do not know where the pulses start.

---

## **Summary**

| Idea | In one line |
| --- | --- |
| $\omega = e^{2\pi i/N}$ | one of $N$ equal steps around the circle |
| DFT | $X_k = \sum_n x_n\omega^{-kn}$: turn back and add |
| Unitary | the DFT matrix divided by $\sqrt N$ keeps lengths |
| Period $r$ | peaks at the multiples of $N/r$ |
| Shift | changes only phases |

---

## **Exercises**

1. Compute the DFT of $(1,1,1,1)$, $(1,0,0,0)$ and $(1,0,1,0)$ for $N=4$. Explain each result with the word "period".
2. Show that row 1 and row 2 of the $4\times4$ matrix are orthogonal. Do not forget the conjugate.
3. The signal $2,1,0,1,2,1,0,1$ has $N=8$. Which $k$ have $X_k\neq0$? Use the rule for periods first, then compute.
4. A signal with $N=1024$ has peaks at multiples of 64. What is its period?
5. $N=256$, and the peaks are at 0, 43, 85, 128, 171, 213. What is the period?
6. **Code:** add noise to the two-tone signal. How strong can the noise be before you lose the second tone?

---

## **Reading**

- Nielsen and Chuang, section 5.1 (the first two pages)
- The video [But what is the Fourier Transform?](https://www.youtube.com/watch?v=spUNpyF58BY) by 3Blue1Brown shows the "turn back and add" idea

**Next part:** [Lecture 7b, the quantum Fourier transform](07b-quantum-fourier-transform.md)
