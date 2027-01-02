# Basic Project 2: Find a Period, Factor a Number

> **This is an example.** The real assignment, its dates and its points may be different. Use the version that is given in class.

**Given:** week 9. **Due:** week 11. **Group work:** 1 to 3 people.

**Goal:** put the QFT, order finding and Shor's algorithm together, and see what noise does.

**Lectures:** [7b](../07b-quantum-fourier-transform.md), [9a](../09a-phase-estimation.md), [9b](../09b-order-finding.md), [10a](../10a-shor-algorithm.md)

## Part A: the QFT

1. Build the QFT for 3 and 4 qubits from Hadamard gates, controlled phase gates and SWAP gates. Do not use the ready-made one.
2. Compare the matrix of your circuit with the Fourier matrix.
3. Prepare a state with a hidden period (for example $|1\rangle+|5\rangle+|9\rangle+|13\rangle$) and read the period from the peaks.

## Part B: factor 15 and 21

1. Write the gate $U_a$ that multiplies by $a$ modulo $N$. Check that it is unitary.
2. Find the order of 7 modulo 15 with phase estimation. Plot the results of 1000 runs.
3. Use the order to find the factors.
4. Do the same for $N=21$ and $a=2$. The order does not divide a power of two now. What changes in the plot? Use continued fractions.

## Part C: add noise

1. Use the `default.mixed` device and add a small error after every gate (for example `qml.DepolarizingChannel`).
2. Plot the chance of a useful result for error rates from 0 to 5%.
3. How does this fit to the lecture on error correction?

*Hint:* simulations with noise are slow. Use $N=15$ and a small number of control qubits here.

## Hand in

- One notebook that runs from top to bottom
- Short answers to the questions (two or three sentences each)
- An AI usage statement

## Example of points

| Part | Points |
| --- | --- |
| A | 30 |
| B | 40 |
| C | 20 |
| Explanations and AI usage statement | 10 |
