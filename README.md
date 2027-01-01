# Introduction to quantum information and computing with an emphasis on AI  
*Prepared/written with the help of DeepSeek AI and Claude*


### **Course Description**
This course introduces quantum computing and quantum information from a computer science perspective. We start from things we can observe in the physical world, such as light passing through polarizers, and build the mathematics that describes them. Linear algebra, complex numbers and number theory are introduced when a problem needs them, and the harder ideas are repeated each time they come back. From there we cover entanglement, teleportation and quantum key distribution, the basic quantum algorithms, Shor's algorithm and post-quantum security, and Grover's search. The course ends with optimization and quantum computing for AI. Every teaching week includes a simulation.

The same lectures are given to undergraduate computer engineering students and to AI engineering master's students. Master's students choose an AI topic for their big project.

### **Prerequisites**
- Data Structures & Algorithms (basics)
- Linear Algebra (basics; the parts we need are reviewed in class)
- Discrete Mathematics or equivalent
- Python programming (projects include implementation components)

### **Student Outcomes**
Each outcome is classified by its level in Bloom's (revised) taxonomy. Upon completion, students will be able to:

1. **Remember:** State the postulates of quantum mechanics and recognize the common gates, the Bell states and Dirac notation.
2. **Understand:** Explain superposition, phase, measurement and entanglement using physical examples such as polarizers and electron spin.
3. **Understand:** Explain why an unknown quantum state cannot be copied, and how this makes eavesdropping detectable in quantum key distribution.
4. **Apply:** Use complex vectors, inner products, tensor products and eigenvalues to calculate the states and measurement probabilities of small quantum systems.
5. **Apply:** Implement and simulate quantum circuits and protocols in Python with NumPy and PennyLane.
6. **Apply:** Train a parameterized quantum circuit as a regression or classification model.
7. **Analyze:** Break down how quantum algorithms (Deutsch-Jozsa, phase estimation, Shor, Grover) use phase kickback and interference, and compare their cost with classical algorithms.
8. **Analyze:** Distinguish the cryptographic systems that quantum computers break from those they only weaken, and relate post-quantum schemes to the hard problems behind them.
9. **Evaluate:** Judge whether a quantum approach to an optimization or machine learning problem is worthwhile, considering noise, data loading and classical alternatives.
10. **Evaluate:** Critique research papers and public claims about what quantum computers can do.
11. **Create:** Design a quantum circuit for a given task and verify it by simulation.
12. **Create:** Develop and present an original project on a quantum computing topic of their choice.

Additional outcome for master's students:

13. **Create:** Design a quantum AI experiment and test it against a classical baseline.

### **Textbooks & Resources**
No required textbook. But, lecture notes are mostly based on
- "Quantum Computation and Quantum Information" by Nielsen & Chuang (primary theoretical reference)
- "An Introduction to Quantum Computing" by Kaye, Laflamme, Mosca (CS-focused theory)
- "Quantum Computing for Computer Scientists" by Yanofsky & Mannucci (CS-focused and more basics)  
- "Quantum Computing: A Gentle Introduction" by Eleanor G. Rieffel and Wolfgang H. Polak. 

**Online available** notes-books:
- [A Course on the Theory of Quantum Computing](https://arxiv.org/pdf/2507.11536) by John Watrous, see also his IBM-Qiskit Textbook (free online: [qiskit.org/textbook](https://quantum.cloud.ibm.com/learning/en/courses))
- [Quantum country](https://quantum.country/) by Andy Matuschak and [Michael Nielsen](https://michaelnielsen.org/)  see also his great [introduction to neural networks](http://neuralnetworksanddeeplearning.com/)
- [Pennylane tutorials and documentation](https://pennylane.ai/qml)
- [Quantum Algorithm Zoo](https://quantumalgorithmzoo.org/)
- [From Classical to Quantum Shannon Theory, Mark W. Wilde](https://arxiv.org/pdf/1106.1445)

**Software & Frameworks:**
- Qiskit,PennyLane, PyTorch, NumPy/SciPy 
- You can also use other software packages


### **Grading Policy**
- 10% Basic project 1: build a small quantum simulator and run Deutsch-Jozsa and Bernstein-Vazirani on it (given in week 5, due in week 7)
- 10% Basic project 2: find a period with the QFT and factor a number (given in week 9, due in week 11)
- 20% Big project on a topic you choose (given in week 9, one-page proposal in week 10, progress check in week 12, presentation in week 14)
- 20% Midterm
- 40% Final

You can work on the projects in groups of 1-3 people. All projects include a Python implementation.


### **Course Schedule and Lecture Notes**
Each week has three 45-minute parts.

*The lecture notes are being updated to follow this schedule. Until a week's notes are ready, its link opens last year's version, which may cover the topics in a different order.*

**Week 1: From the physical world to vectors**  
*Why does adding a third polarizer let light through?*  
lecture note: [lecture1](lecture1.md)  
reading: [Thirty years of quantum computing](https://doi.org/10.1088/2058-9565/ade0e4), David P DiVincenzo, Quantum Sci. Technol. 10 (2025) 030501.
- Polarization and Stern-Gerlach experiments, measurement, the qubit
- **Math when needed:** vectors, basis, length, projection, inner product
- **Simulation:** photons passing through rotated polarizers
- **AI Tool Demo:** Using ChatGPT to generate Stern-Gerlach analogies

**Week 2: Hilbert space and the Bloch sphere**  
*What do real arrows fail to describe?*  
lecture note: [lecture2](lecture2.md)  
reading (optional physics for curious): [Geometric Quantum mechanics (physics-geometry)](https://arxiv.org/abs/quant-ph/9906086)
- Circular polarization and interference, qubit state, phase, rotation gates, postulates of quantum mechanics
- **Math when needed:** complex numbers, Hilbert space, change of basis, unitary matrices
- **Simulation:** rotations on the Bloch sphere, double-slit interference

**Week 3: One qubit as an AI model**  
*Can a single qubit learn sin(x)?*  
lecture note: [lecture2](lecture2.md)  
practice for weeks 1-3 (not graded): [homework 1](hws-projects/hw1.md)
- Encoding data, trainable rotations, expectation values, regression with train/test split
- **Math when needed:** Hermitian matrices, eigenvalues and eigenvectors, expectation, gradient
- **Simulation:** fitting sin(x) with PennyLane and PyTorch, and why the same model fails on cos(2x)
- **AI Tool Demo:** Using DeepSeek to suggest PennyLane syntax for parameterized circuits, debug the training loop and generate explanatory comments

**Week 4: Two qubits and entanglement**  
*How do we describe two systems together, and how do we test that they are entangled?*  
lecture note: [lecture3](lecture3.md)
- CNOT, Bell states, superdense coding, CHSH test
- **Math when needed:** tensor product, product states versus entangled states
- **Simulation:** measuring Bell states, CHSH value above the classical limit
- **AI Tool Demo:** Using NumPy and PennyLane demos for creating and measuring Bell states

**Week 5: Teleportation and quantum key distribution (QKD)**  
*How can Alice and Bob share a secret key and know if someone listened?*  
lecture notes: [lecture3](lecture3.md), [lecture4](lecture4.md)
- Teleportation, no-cloning theorem
- QKD with single photons (BB84) and with entangled pairs (E91)
- **Math when needed:** outer product, density matrix, partial trace
- **Simulation:** BB84 from raw bits to the final key, with and without an eavesdropper
- **Basic project 1 given**

**Week 6: First quantum algorithms**  
*How can one query reveal a property of a whole function?*  
lecture note: [lecture5](lecture5.md)
- Reversible circuits, oracles, phase kickback
- Deutsch-Jozsa and Bernstein-Vazirani algorithms
- **Math when needed:** eigenvalues and eigenvectors again, XOR (addition mod 2)
- **Simulation:** amplitudes after every gate
- **AI Tool Demo:** Using AI to generate oracle functions

**Week 7: Quantum Fourier transform**  
*How do we find a hidden repeating pattern?*  
lecture notes: [lecture6a](lecture6-period-finding-factoring/lecture6a-dft.md), [lecture6b](lecture6-period-finding-factoring/lecture6b-qft.md)  
reading (optional): [Quantum models as Fourier series](https://arxiv.org/abs/2008.08605), Schuld, Sweke and Meyer
- From the discrete Fourier transform to the QFT circuit, period of a quantum state
- Simon's problem (exercise, see [lecture5](lecture5.md))
- **Math when needed:** roots of unity, periods and frequencies, orthogonal bases
- **Simulation:** a signal and its spectrum, QFT of a periodic state
- **AI Tool Demo:** Using AI to explain what happens when the QFT is replaced with Hadamard gates (Simon's algorithm), and what kind of period it finds
- **Basic project 1 due**

**Week 8: Midterm** (weeks 1-7)

**Week 9: Phase estimation and order finding**  
*How do we read an eigenvalue from a circuit?*  
lecture note: [lecture7](lecture7-phase-estimation.md)
- Controlled powers of U, phase estimation, order finding
- **Math when needed:** eigenvalues a third time, binary fractions, modular arithmetic
- **Simulation:** the estimate gets sharper as qubits are added
- **Basic project 2 and big project given**

**Week 10: Shor's algorithm and what it breaks**  
*What protects a bank login today, and how does a period break it?*  
lecture notes: [lecture6c](lecture6-period-finding-factoring/lecture6c-factoring.md), [lecture8](lecture8.md)
- Shor's algorithm from start to end
- RSA, Diffie-Hellman and elliptic curves
- **Math when needed:** gcd, continued fractions, modular inverse, discrete logarithm
- **Simulation:** factoring 15, then breaking a toy RSA key
- **AI Tool Demo:** Using AI to explain number theory concepts and discuss the impact on cryptography
- **Big project proposal due**

**Week 11: Post-quantum security**  
*When must we switch, and to what?*  
lecture notes: [lecture8](lecture8.md), [lecture9](lecture9.md) (error correction part)  
reading: [NIST post-quantum cryptography standards](https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization), [How to factor 2048 bit RSA integers with less than a million noisy qubits](https://arxiv.org/abs/2505.15917)
- Why RSA still stands: noise, error correction, number of qubits needed
- Lattices and learning with errors (LWE), ML-KEM, ML-DSA, hash-based signatures
- QKD compared with post-quantum cryptography, migration, "harvest now, decrypt later"
- **Math when needed:** lattice basis, short vectors, linear systems with noise mod q
- **Simulation:** encrypting one bit with toy LWE
- **Basic project 2 due**

**Week 12: Grover's search and amplitude amplification**  
*How do we make the right answer more likely?*  
lecture note: [lecture9](lecture9.md)
- Grover's algorithm and its geometry, why √N, what it means for AES and hash functions
- Amplitude amplification, finding a minimum by search
- **Math when needed:** reflections and rotations in a plane, back to the vectors of week 1
- **Simulation:** rotation toward the marked state, success against number of iterations
- **Big project progress check**

**Week 13: Optimization and quantum AI**  
*Where could quantum computing help AI, and where does it not?*  
lecture note: [lecture9](lecture9.md)
- Variational Quantum Eigensolver (VQE) and Quantum Approximate Optimization Algorithm (QAOA)
- Quantum classifiers, quantum kernels, data encoding
- Limits: barren plateaus, cost of loading data, comparison with classical models
- **Math when needed:** smallest eigenvalue as minimization, kernels as inner products
- **Simulation:** Max-Cut with QAOA, a quantum kernel against a classical SVM
- **AI Tool Demo:** Using AI to suggest optimization strategies and data encodings

**Week 14: Project presentations**

**Week 15: Review**
- The main math ideas with one solved problem each
- Algorithms and security side by side
- Last year's exam questions: [midterm](exams/midterm.pdf), [final](exams/final.pdf)


## Academic Integrity
All work must be your own. Collaboration on assignments is allowed but must be documented. AI tool usage must be disclosed as described below.

### **AI Tools in Quantum Computing Education**
This course encourages the **responsible, transparent use of modern AI tools** such as Deepseek, Claude, ChatGPT, Gemini, Github Copilot as learning aids and productivity enhancers. When used properly, these tools can accelerate understanding, help debug code, and provide alternative explanations of complex concepts.

#### **Approved Uses:**
1. **Concept Clarification:** Asking for alternative explanations of quantum phenomena
   - *Example:* "Explain quantum entanglement using a CS analogy"
   - *Example:* "Compare Grover's algorithm to classical search algorithms"

2. **Code Assistance:**
   - Debugging/designing quantum circuits
   - Optimizing classical optimization loops for VQE/QAOA
   - Converting between different quantum programming frameworks

3. **Mathematical Derivation Help:**
   - Step-by-step explanations of quantum algorithm proofs
   - Linear algebra calculations and validations
   - Probability amplitude computations

4. **Literature Review Support:**
   - Summarizing quantum computing research papers
   - Identifying key contributions in quantum ML papers
   - Finding connections between different research areas

#### **Prohibited Uses:**
- Generating complete solutions to assignment problems without understanding each step
- Writing entire proofs without understanding each step
- Submitting AI-generated work as your own without attribution
- Using AI during exams or quizzes

#### **Required Attribution:**
When using AI tools for assignments, you **must** include an "AI Usage Statement" describing:
1. Which tool(s) you used
2. For what specific purposes
3. What you learned from the interaction

*Example statement: "I used DeepSeek to help design and debug my QFT circuit implementation when the phase estimation was giving incorrect results. The AI suggested checking the qubit ordering in my controlled rotations, which helped me identify the indexing error."*

