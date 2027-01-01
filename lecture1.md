# **Lecture 1: From the Physical World to Vectors**

*How a pair of sunglasses leads us to the qubit*

*Prepared/written with the help of DeepSeek AI and Claude*

---

## **Today**

We start with an experiment that has a surprising result. Then we build the mathematics that explains it, one piece at a time. At the end, that mathematics turns out to be the mathematics of a **qubit**.

1. **Part 1 – What we see:** polarizing filters, and why the obvious explanation fails
2. **Part 2 – The model:** arrows, basis, projection, inner product
3. **Part 3 – Test and generalize:** a photon simulator, electron spin, and the qubit

You need only sine, cosine and the Pythagorean theorem today. Complex numbers and matrices come next week, when we need them.

---

# Part 1 – What we see

---

## **Before we start: four questions**

Discuss with the person next to you:

1. What do you think a quantum computer does differently?
2. Would it make your laptop's programs faster?
3. Do real quantum computers exist?
4. What could they be useful for?

We will come back to these during the semester.

---

## **A first honest answer**

- A quantum computer is **not** a faster version of your laptop. For most programs it gives no advantage.
- For **some** problems it needs far fewer steps: factoring numbers (week 10), searching (week 12), simulating molecules.
- Real machines exist, but they still make many errors (week 11).
- Whether they will help AI is an **open question**. We will study the arguments on both sides (week 13).

The schedule, projects and grading are in the [course page](README.md).

---

## **Light and polarizing filters**

Light is a wave that vibrates **sideways** to the direction it travels. The direction of this vibration is called its **polarization**.

- Light from the sun or a lamp is a mix of all directions. We call it **unpolarized**.
- A **polarizing filter** has a direction. Light that leaves the filter vibrates in that direction.
- Polarized sunglasses are such filters. So are the layers inside an LCD screen.

**Try it:** look at a laptop screen through polarized sunglasses and tilt your head.

---

## **Three experiments**

For each one, **guess first**: how much of the light reaches the screen?

1. One filter at 0°
2. A filter at 0°, then a filter at 90°
3. The same two filters, with a third one at 45° **between** them

**Live simulation:** open [sims/polarizers.html](sims/polarizers.html) in a browser. Write down your guess before you press Start.

---

## **What happens**

![Light through one, two and three polarizing filters](images/lec1/three-experiments.png)

*The height of the beam shows how much light is left. These are ideal filters; real ones also lose some light.*

We **added** a filter and got **more** light. Why?

---

## **The obvious explanation: a filter is a sieve**

Maybe every piece of light already has a fixed direction, and the filter only **sorts**: it lets some pass and stops the rest.

- Experiment 1: half pass. Fine.
- Experiment 2: everything left is "0° light", and the second filter stops all of it. Fine.
- Experiment 3: one more sieve can only remove **more**. The sieve model still predicts 0%.

We measure 12.5%. **The sieve model is wrong.** A filter does not only sort the light. It also **changes** what passes.

---

## **One photon at a time**

Light arrives in small packets called **photons**. We can make a lamp so weak that photons arrive one by one.

What does a **single** photon do at a filter?

- It passes completely, or it is absorbed completely. We never see half a photon.
- For a photon polarized at 30° to the filter, we cannot predict which of the two will happen.
- If we repeat it many times, the **fraction** that passes is always close to the same number.

---

## **Random one by one, regular on average**

![Single photons at a filter: random one by one, regular on average](images/lec1/one-by-one.png)

*Simulated photons, polarized at 30° to the filter. Top: each result is random. Bottom: the fraction settles near 0.75 in every run.*

---

## **What our model must explain**

| | Observation |
| --- | --- |
| A | Each photon gives one of **two** results: pass or absorbed |
| B | A single result is random, but the **probability** is fixed by the angle |
| C | The same filter twice: everything that passed once passes again |
| D | Crossed filters (0° and 90°): nothing passes |
| E | A filter at 45° **between** crossed filters: light passes again |

**Check yourself:** which of these does the sieve model already explain? Which ones does it get wrong?

---

# Part 2 – Building the model

---

## **Step 1: a direction is an arrow**

A polarization is a direction in a plane. The simplest mathematical object with a direction is an **arrow**, that is, a **vector**.

We write vectors with the symbol $|\ \rangle$, called a **ket**. What is inside is only a name:

- $|H\rangle$: horizontal, 0°
- $|V\rangle$: vertical, 90°
- $|D\rangle$: diagonal, 45°
- $|\psi\rangle$ ("psi"): any polarization

---

## **Step 2: two arrows are enough to build all others**

To reach any point on a map you need only two directions: so much east, so much north. In the same way:

```math
|\psi\rangle = a\,|H\rangle + b\,|V\rangle
```

- $|H\rangle$ and $|V\rangle$ form a **basis**.
- The numbers $a$ and $b$ are the **components**. In quantum mechanics we call them **amplitudes**.

Written as columns of numbers:

```math
|H\rangle = \begin{bmatrix} 1 \\ 
0 \end{bmatrix}, \quad
|V\rangle = \begin{bmatrix} 0 \\ 
1 \end{bmatrix}, \quad
|\psi\rangle = \begin{bmatrix} a \\ 
b \end{bmatrix}
```

---

## **Step 3: the components are cosine and sine**

![A unit arrow and its projection on the filter direction](images/lec1/projection.png)

An arrow of length 1 at angle $\theta$ has the components

```math
|\psi\rangle = \cos\theta\,|H\rangle + \sin\theta\,|V\rangle = \begin{bmatrix} \cos\theta \\ 
\sin\theta \end{bmatrix}
```

The component along the filter is the "shadow" of the arrow on the filter's direction. This shadow is called the **projection**.

---

## **Step 4: from arrows to probabilities**

A horizontal filter meets a photon at angle $\theta$. What is the probability that it passes?

**First try:** use the shadow, $\cos\theta$. This cannot be right:

- it is negative for $\theta = 120^\circ$, and a probability is never negative;
- "passes" and "absorbed" must add up to 1, but $\cos 45^\circ + \sin 45^\circ \approx 1.41$.

**Second try:** use the **square** of the shadow.

```math
P(\text{pass}) = \cos^2\theta, \qquad P(\text{absorbed}) = \sin^2\theta
```

---

## **Why squares work**

The Pythagorean theorem for an arrow of length 1 says

```math
\cos^2\theta + \sin^2\theta = 1
```

- For **geometry**, this says that the arrow has length 1.
- For **physics**, it says that the photon either passes or is absorbed: the probabilities add up to 1.

This is why every quantum state is an arrow of **length 1**. For $|\psi\rangle = a|H\rangle + b|V\rangle$ the rule is $a^2 + b^2 = 1$.

Experiments agree with the square. For bright light the same rule was known long before quantum mechanics, as **Malus's law**: $I = I_0\cos^2\theta$.

---

## **Step 5: filters at any angle – the inner product**

Until now the filter was horizontal. If the photon is at angle $\theta$ and the filter at angle $\varphi$, only the angle **between** them matters, so the shadow is $\cos(\theta-\varphi)$.

From trigonometry:

```math
\cos(\theta-\varphi) = \cos\theta\cos\varphi + \sin\theta\sin\varphi
```

Look at the right side. It is "first component times first component, plus second times second":

```math
\begin{bmatrix} \cos\varphi \\ 
\sin\varphi \end{bmatrix} \cdot \begin{bmatrix} \cos\theta \\ 
\sin\theta \end{bmatrix} = \cos\varphi\cos\theta + \sin\varphi\sin\theta
```

This is the **inner product** (dot product). We do not need the angles any more, only the components.

---

## **The inner product in quantum notation**

Let $|\phi\rangle$ have the components $c, d$ and $|\psi\rangle$ the components $a, b$, all real numbers. Then

```math
\langle\phi|\psi\rangle = c\,a + d\,b
```

| Inner product | Meaning |
| --- | --- |
| $\langle\phi\vert\psi\rangle = 1$ | same direction |
| $\langle\phi\vert\psi\rangle = 0$ | perpendicular, also called **orthogonal** |
| in between | partly similar |

It measures the **overlap** of two states: how much of one lies along the other.

---

## **Our model in three rules**

> 1. **State:** a photon's polarization is an arrow $|\psi\rangle$ of length 1.
> 2. **Probability:** it passes a filter with direction $|\phi\rangle$ with probability $\langle\phi|\psi\rangle^2$. This is the **Born rule**.
> 3. **After the filter:** if it passes, its state **is now** $|\phi\rangle$.

Rule 3 is the part that the sieve model missed. Physicists call it the **collapse** of the state.

These rules are not proved from something simpler. We accept them because they agree with every experiment.

---

## **Example: solving the puzzle**

Filters at 0°, 45° and 90°. First the middle direction:

```math
|D\rangle = \begin{bmatrix} \cos 45^\circ \\ 
\sin 45^\circ \end{bmatrix} = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 
1 \end{bmatrix} = \frac{1}{\sqrt2}|H\rangle + \frac{1}{\sqrt2}|V\rangle
```

| Filter | State before | Inner product | Probability | State after |
| --- | --- | --- | --- | --- |
| 0° | unpolarized | – | 1/2 | $\vert H\rangle$ |
| 45° | $\vert H\rangle$ | $\langle D\vert H\rangle = 1/\sqrt2$ | 1/2 | $\vert D\rangle$ |
| 90° | $\vert D\rangle$ | $\langle V\vert D\rangle = 1/\sqrt2$ | 1/2 | $\vert V\rangle$ |

Together: $\frac12\cdot\frac12\cdot\frac12 = \frac18 = 12.5\%$. This is what we measure.

Without the middle filter: $\langle V|H\rangle = 0$, so nothing passes.

---

## **Why does the first filter pass exactly half?**

Unpolarized light is a mix of all angles, so we need the **average** of $\cos^2\theta$.

- $\cos^2\theta + \sin^2\theta = 1$ for every angle, so the two averages add up to 1.
- Sine is only a shifted cosine, so over all angles the two averages are **equal**.

Two equal numbers that add up to 1: each is $\frac12$.

---

## **Is 45° light "both horizontal and vertical"?**

People often say that $|D\rangle$ is "horizontal and vertical at the same time". Let's be careful.

- At an H filter, a $|D\rangle$ photon passes with probability 1/2. It **looks** random.
- At a 45° filter, **every** $|D\rangle$ photon passes. Nothing is random.

Compare this with a **mix**: half the photons are $|H\rangle$ and the other half $|V\rangle$.

| Light | at an H filter | at a 45° filter |
| --- | --- | --- |
| all photons $\vert D\rangle$ | 50% | **100%** |
| half $\vert H\rangle$, half $\vert V\rangle$ | 50% | **50%** |

$|D\rangle$ is one definite state. It is a **superposition** of $|H\rangle$ and $|V\rangle$, which is different from "we don't know which one".

---

## **Exercise in class**

A photon leaves a filter at 0° and meets a filter at 60°, then a filter at 90°.

1. Write the three directions as columns.
2. Find the probability of passing each filter.
3. What fraction of the photons that left the first filter reaches the end?

**Check yourself:** would changing the order of the last two filters change the answer?

---

# Part 3 – Test and generalize

---

## **A photon simulator**

Our three rules fit in a few lines of Python. You can run this code in the notebook [lecture1-polarizers.ipynb](lecture1-polarizers.ipynb).

```python
import numpy as np
rng = np.random.default_rng(0)

def arrow(angle):
    """Rule 1: a direction is an arrow of length 1."""
    a = np.radians(angle)
    return np.array([np.cos(a), np.sin(a)])

def send_photons(filters, n=100_000):
    """Send n unpolarized photons. Return the fraction that passes all filters."""
    angles = np.radians(rng.uniform(0, 180, n))                # every direction
    states = np.column_stack([np.cos(angles), np.sin(angles)]) # one arrow per row
    for f in filters:
        amplitude = states @ arrow(f)                          # inner product
        passes = rng.random(len(states)) < amplitude**2        # Rule 2
        states = np.tile(arrow(f), (passes.sum(), 1))          # Rule 3
    return len(states) / n
```

---

## **Does it agree with the experiments?**

```python
print(send_photons([0]))          # one filter
print(send_photons([0, 90]))      # two crossed filters
print(send_photons([0, 45, 90]))  # one more in between
```

```text
0.49863
0.0
0.12388
```

We did not write "12.5%" anywhere in the code. It came out of the three rules.

**Try it:** replace the line marked `Rule 3` with `states = states[passes]`. Now a filter removes photons but does not change the ones that pass. What do you get for the three experiments? The [live simulation](sims/polarizers.html) has the same switch: "It keeps its old direction".

---

## **Simulation against the model**

![Simulated fraction of photons that pass, against cos squared](images/lec1/malus.png)

*Photons with a known polarization meet one filter. Each point is one simulated experiment.*

---

## **How much light can we turn by 90°?**

With one step (0° to 90°) nothing passes. With two steps (through 45°), 1/4 of the light that left the first filter passes. What about more steps?

With $N$ equal steps, each step turns the light by $90^\circ/N$:

```math
P = \left(\cos^2\frac{90^\circ}{N}\right)^N
```

---

## **More steps, more light**

![More filters let more light through](images/lec1/many-filters.png)

With many small steps almost **all** the light turns from horizontal to vertical, although each filter can only absorb. Measurement is not passive: it can **steer** a state.

**Try it:** choose "Ten small steps" in the [live simulation](sims/polarizers.html).

---

## **The same rules for a different object: electron spin**

In 1922, Stern and Gerlach sent silver atoms through an uneven magnetic field.

- **Expected:** the tiny magnets in the atoms point in all directions, so the atoms should make a continuous smear on the screen.
- **Seen:** only **two** spots, up and down.

The property behind this is called **spin**. In a silver atom it comes from a single electron. As with the filter, there are exactly **two** results.

---

## **Magnets in a row**

![Stern-Gerlach experiments in a row](images/lec1/stern-gerlach.png)

*Z is a magnet along the vertical axis, X along the horizontal axis. The dashed beams are blocked. Percentages are for the atoms that reach the last magnet.*

---

## **What the magnets tell us**

- **Z then Z:** the same question twice gives the same answer.
- **Z then X:** the answer is random, 50/50.
- **Z, X, then Z:** the X measurement made us **lose** the first answer.

Where have we seen this? X plays the role of the 45° filter.

---

## **Same model, one small difference**

```math
|\uparrow_x\rangle = \frac{1}{\sqrt2}|\uparrow_z\rangle + \frac{1}{\sqrt2}|\downarrow_z\rangle
```

| | Photon polarization | Electron spin |
| --- | --- | --- |
| Two results | pass / absorbed | up / down |
| Basis | $\vert H\rangle, \vert V\rangle$ | $\vert\uparrow_z\rangle, \vert\downarrow_z\rangle$ |
| Opposite answers are | 90° apart in space | 180° apart in space |
| Probability when the device is turned by $\theta$ | $\cos^2\theta$ | $\cos^2(\theta/2)$ |

"Up" and "down" point in opposite directions in space, but they are **perpendicular** arrows in our model. So the arrow lives in a space of **states**, not in the room around us. This is why the angle is halved, and we will meet $\theta/2$ again on the Bloch sphere next week.

---

## **The qubit**

Photons and electrons are very different, but the mathematics is the same. So we give it one name and forget the details:

> A **qubit** is any system whose states are arrows built from two basis states that we can always tell apart. We call them $|0\rangle$ and $|1\rangle$.

```math
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{bmatrix} \alpha \\ 
\beta \end{bmatrix}, \qquad |\alpha|^2 + |\beta|^2 = 1
```

Measuring it gives **0** with probability $|\alpha|^2$ and **1** with probability $|\beta|^2$. After the measurement the state is $|0\rangle$ or $|1\rangle$.

Today $\alpha$ and $\beta$ are real numbers. Next week we will see why that is not enough, and why we write $|\alpha|^2$ and not only $\alpha^2$.

---

## **Bit and qubit**

| | Bit | Qubit |
| --- | --- | --- |
| State | 0 or 1 | an arrow $\alpha\vert 0\rangle + \beta\vert 1\rangle$ |
| Reading it | gives the value, changes nothing | gives 0 or 1, and **changes** the state |
| Reading it gives | 1 bit | 1 bit |
| Questions we can ask | one: "0 or 1?" | many: one for each direction |

A qubit has infinitely many possible states, but one measurement gives only **one bit**. Good quantum algorithms arrange the arrows so that this one bit is the one we want.

---

## **Link to AI**

You may have seen these ideas already:

- In machine learning, the **cosine similarity** of two vectors is their inner product divided by their lengths. Quantum states have length 1, so $\langle\phi|\psi\rangle$ **is** the cosine similarity.
- A classifier that gives "class 1 with probability 0.8" behaves like a qubit that is measured.

In week 3 we use this: we put a number $x$ into the angle of a qubit, turn the qubit by angles that we **train**, and read the prediction from the measurement.

---

## **A question for next week**

There is light, called **circularly polarized**, that passes a filter with probability 1/2 at **every** angle. Yet it is not a random mix: with the right device, its result can be predicted with certainty. Some 3D cinema glasses use it.

Can an arrow on paper describe it?

- Every arrow at angle $\theta$ passes a filter at the **same** angle $\theta$ with probability 1.
- Circular light never does, at any angle.

So **no** real arrow works. Our model needs more room, and this is where **complex numbers** come in.

---

## **Summary**

| What we saw | What we needed | Name |
| --- | --- | --- |
| Light has a direction | arrow of length 1 | state $\vert\psi\rangle$ |
| Every direction is part H, part V | two perpendicular arrows | basis |
| Probability depends on the angle | square of the shadow | projection, Born rule |
| The filter can be at any angle | multiply and add components | inner product $\langle\phi\vert\psi\rangle$ |
| Passing changes the photon | replace the arrow | collapse |
| Spin behaves the same way | forget the physical details | qubit |

---

## **Exercises: by hand**

1. Light passes through filters at 0°, 30° and 90°. What fraction of the original unpolarized light gets through?
2. A qubit is in the state $|\psi\rangle = \frac35|0\rangle + \frac45|1\rangle$. Check that it is a valid state. Find the probabilities of 0 and 1.
3. The components of three vectors are (1/2, 1/2), (0.6, -0.8) and (1, 1). Which ones are valid states? Divide the others by their length to make them valid.
4. Let $|A\rangle = \frac{1}{\sqrt2}(|H\rangle - |V\rangle)$. Show that $|A\rangle$ and $|D\rangle$ are orthogonal. Then write $|H\rangle$ using only $|D\rangle$ and $|A\rangle$.
5. An atom leaves a Z magnet as $|\uparrow_z\rangle$ and enters a magnet turned by 60°. What is the probability of "up"?

---

## **Exercises: with code, and to think about**

**With code**

6. Use `send_photons([0, t, 90])` for $t$ from 0 to 90 and plot the result. Which angle lets the most light through? Can you show it with the formula?
7. Replace Rule 3 with `states = states[passes]`, so that filters no longer change the photons. Run the three experiments and also `send_photons([0, 0])`. Which observations from the table in Part 1 are now wrong?
8. Simulate the table "all $|D\rangle$" against "half $|H\rangle$, half $|V\rangle$" at a 45° filter.

**Think about it**

9. Alice sends you one photon, either $|H\rangle$ or $|D\rangle$. You may use one filter at any angle. Can you always tell which one she sent? (We will need this in week 5.)
10. Exercise from last year: SG-z → SG-x → SG-y → SG-z. What can you say with today's model, and what is missing?

---

## **AI Tool Demo**

Ask an AI tool: *"Explain the three polarizer experiment to a friend who does not know physics."* Then check the answer with what you learned today:

- Does it say that the middle filter **changes** the photons, or only that it "lets some light through"?
- Does it give 1/8 or 1/4? Of **which** light?
- Does it say that a photon is "both horizontal and vertical"? How would you correct it?

---

## **Reading**

- [Thirty years of quantum computing](https://doi.org/10.1088/2058-9565/ade0e4), David P DiVincenzo, Quantum Sci. Technol. 10 (2025) 030501
- Rieffel and Polak, *Quantum Computing: A Gentle Introduction*, the chapter on single-qubit systems, which also starts from photon polarization

**Next lecture:** complex numbers, Hilbert space and the Bloch sphere.
