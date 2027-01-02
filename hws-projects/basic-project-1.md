# Basic Project 1: Build a Small Quantum Simulator

> **This is an example.** The real assignment, its dates and its points may be different. Use the version that is given in class.

**Given:** week 5. **Due:** week 7. **Group work:** 1 to 3 people.

**Goal:** understand what PennyLane does inside, and run two algorithms on your own simulator.

**Lectures:** [4a](../04a-two-qubits-entanglement.md), [6a](../06a-oracles-phase-kickback.md), [6b](../06b-deutsch-jozsa-bernstein-vazirani.md)

## Part A: the simulator (NumPy only)

1. Write a function that returns the state $|00\ldots0\rangle$ for $n$ qubits.
2. Write a function that applies a one-qubit gate to qubit $q$. Do not build the full $2^n\times2^n$ matrix for every gate if you can avoid it.
3. Write a function for the CNOT gate with any control and any target.
4. Write a function that measures all qubits many times and returns the counts.
5. Test it: make a Bell state and measure it 1000 times.

## Part B: two algorithms

1. Write an oracle for the Deutsch-Jozsa problem with $n=4$. Make one constant and one balanced function.
2. Run Deutsch-Jozsa. What do you measure in the two cases, and why?
3. Write the oracle for Bernstein-Vazirani with a secret string of 6 bits. Let another person choose the string.
4. Find the string with one run.

## Part C: check and measure

1. Build the same circuits in PennyLane and compare the final states with yours.
2. Measure the time of your simulator for 2 to 20 qubits and plot it. What do you see? How many qubits could your computer hold in memory?

## Hand in

- One notebook that runs from top to bottom
- Short answers to the questions (two or three sentences each)
- An AI usage statement

## Example of points

| Part | Points |
| --- | --- |
| A | 40 |
| B | 35 |
| C | 15 |
| Explanations and AI usage statement | 10 |
