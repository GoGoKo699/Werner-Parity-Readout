# Werner Parity Readout

**Can a receiver improve parity readout by measuring two early registers together, even if it carries only classical information to the late arrival?** For two Werner pairs with independently fair sector labels, the answer depends on the local dimension.

| Dimension per register | Optimal success with zero coherent carry | Attaining early readout |
| --- | ---: | --- |
| Qubit | **5/6** | Bell measurement |
| Qutrit | $`1/2+(10+9\sqrt{6})/256`$ | Weyl orbit of a partially entangled rank-two seed |
| $`d\ge4`$ | $`1/2+2/(d+1)^2`$ | Separate matched-basis measurements |

For qubits, separate early measurements give $`13/18`$. The Bell protocol measures each batch using CNOT, Hadamard and two computational-basis readouts, keeps two classical bits, and declares even exactly when the outcomes match. For qutrits the joint gain is smaller and strictly positive. The optimal seed has Schmidt weights $`1/2+\sqrt 6/8,1/2-\sqrt 6/8,0`$.

## Prior and memory

With qubits, let $`w`$ be the probability of two symmetric sectors conditioned on even parity. Keeping equal priors for even and odd, the exact optimal bias is

```math
2P_{\mathrm{succ}}-1=\max\left\{1-\frac{2w}{3},\frac{4w}{9}\right\}.
```

Bell readout is optimal below $`w=9/10`$. Separate early readout is optimal above it. The original Bell-state hiding prior lies at the tie. [Prior-dependent proof](science/qubit-readout.md)

At fair labels, separable and positive-partial-transpose (PPT) measurements have the same optimal bias $`4/[d(d+1)]`$. For every $`d\ge3`$ this exceeds the exact zero-carry causal bias. A single stored qubit, together with classical records, achieves $`6/(d+1)^2`$ and strictly exceeds that separable benchmark. The construction uses an early measurement whose outcome selects a coordinate two-plane for compression, measures the other separately, and combines the two late sector decisions. Every trial gives an output. [Memory protocol](science/memory.md)

For independently fair qutrit sector labels, an early two-plane and its product-Weyl orbit achieve bias $`27/64`$ with one carried qubit. Independent allocation achieves $`3/8`$, and arbitrary two-level instruments have bias at most $`355/816`$. [Qutrit construction and bound](science/qutrit-two-level.md)

The same early-instrument and late-test method also gives a two-level receiver for a distinct experiment with unknown Haar prototypes. [Quantum-Label-Parity-Memory](https://github.com/GoGoKo699/Quantum-Label-Parity-Memory)

## How reliable must the stored qubit be?

A noisy qubit can retain entanglement and still give **no parity advantage**. Give the receiver one use of an unflagged depolarizing memory with known retention $`\lambda`$, unlimited classical records and no other shared quantum resource across the gap. Keep the two sector labels independent and fair.

For each fixed $`d\ge3`$, the best bias stays at its classical value up to a threshold $`\lambda_d\gt1/3`$. Its slope jumps from zero to a positive value there. Just above onset, a winning early compression must have a second squared singular value bounded away from zero after normalization. [Threshold and proof](science/noisy-memory.md)

| Source | What one noisy qubit can achieve |
| --- | --- |
| Qutrit pairs | A [joint early measurement](science/qutrit-two-level.md#depolarization-of-the-carried-qubit) wins above $`(6\sqrt6-5)/23\approx0.421606`$. The exact optimum threshold is open. |
| $`d\ge4`$ | Compress one early register to a coordinate plane, measure the other separately and combine the late decisions. This wins above $`1/3+2/(3d)`$. |
| $`d\ge128`$ | [No receiver wins](science/dimension-cost.md) through $`1/3+1/(10000d)`$, even with arbitrary joint operations inside each batch. |

## Where should the qubit go?

**Near onset, give it to just one pair.** The smallest register dimension $`d\ge3`$ giving any strict gain at retention $`1/3+\delta`$ is asymptotic to $`2/(3\delta)`$ as $`\delta\downarrow0`$. For fixed $`c\ge0`$ and $`\lambda=1/3+c/d`$, the optimal bias $`b_d`$ obeys

```math
d^3\left[b_d(\lambda)-\frac{4}{(d+1)^2}\right]
\longrightarrow \max\{3c-2,0\}.
```

Below $`c=2/3`$ the advantage is exactly zero for all sufficiently large $`d`$. Above it, the coordinate method in the table attains the leading gain against all joint early measurements. The gain is smaller by one power of $`d`$ than the classical bias. [Sharp crossover proof](science/crossover.md)

**At higher retention, sharing can win.** At $`\lambda=19/20`$, jointly compressing two early slots beats every strategy that assigns the qubit to one pair on each refined branch, even with a joint late test, for all $`d\ge5000`$. This is a sufficient dimension. The best unrestricted receiver at fixed retention is open. [Joint encoder and finite certificate](science/joint-encoding.md)

## Read and reproduce

- [Scientific account](science/README.md) for the model, readout protocols and converses.
- [Watrous bridge](learning/WATROUS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) for a route from measurement theory to the exact frontier.
- [Related work](references/RELATED_WORK.md) for the Bell-state hiding construction, inherited ingredients and nearby discrimination models.
- [Verification guide](verification/README.md) for the scope and expected outputs of the dependency-free checks.

```sh
python3 verification/verify.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
