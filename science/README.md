# Scientific account

The source encodes two independent symmetry-sector labels in two Werner pairs. The receiver sees two quantum batches and guesses the parity. The timing restriction lets the receiver make collective measurements within an arrival while limiting what it can retain between arrivals.

1. [Model and statements](model.md) specifies the hypotheses, measurement classes and charged resources.
2. [Qubit readout](qubit-readout.md) derives the Bell protocol, exact separate-measurement benchmark and prior crossover.
3. [Exact one-way frontier](one-way-frontier.md) reduces causal readout to a spectral problem, solves it for qutrits and proves product optimality in higher dimensions.
4. [Separable and PPT bounds](separable-bound.md) gives the exact fair-label bound for both relaxations and the strict causal gap.
5. [Coherent memory](memory.md) quantifies the one-qubit threshold, the exact memory curve at the uniformly weighted sector prior and the memory needed for perfect interior-prior readout.
6. [Qutrit two-level carry](qutrit-two-level.md) gives the product-Weyl receiver and the unrestricted upper bound, then evaluates this receiver with depolarization.
7. [Noisy memory](noisy-memory.md) identifies a sharp change in slope when a single noisy qubit first helps. It proves that this onset occurs strictly beyond the entanglement-breaking boundary at each fixed $`d\ge3`$.
8. [Dimension cost](dimension-cost.md) proves how the needed local dimension grows as the retention approaches one third.

The [verification guide](../verification/README.md) explains the finite calculations. The [learning route](../learning/README.md) connects the arguments to Watrous's *The Theory of Quantum Information*.
