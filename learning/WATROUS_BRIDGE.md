# From Watrous to Werner parity readout

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, April 2018, is the educational anchor. The author's University of Waterloo page provides the manuscript chapter PDFs and errata. [Book, manuscript, and errata](https://cs.uwaterloo.ca/~watrous/TQI/)

## Read the relevant sections

| Textbook section | Use in this project |
| --- | --- |
| §§1.1.3, 2.1.2–2.1.3, 2.3.1–2.3.3 | Read trace norms, marginals, POVM effects, and refinement of measurements. An early effect produces a conditional operator on the late batch. |
| §3.1.1, Theorem 3.4 | Apply the Holevo–Helstrom theorem to each conditional parity test. The positive eigenspace gives the late even decision. |
| §6.1.1, Example 6.10 | Identify the two normalized swap eigenspace projectors as the extremal Werner states. |
| §§6.1.2–6.1.3 and 6.2.3 | Translate local protocols to separable effects and use partial transpose to derive necessary positivity conditions. |
| §§7.1.2 and 7.2.1, Theorem 7.15 and Example 7.25 | Average over identical unitary changes of basis on the halves of each specimen pair. The invariant operators reduce to the pairwise swaps and their products. |

Read the author-hosted chapters for the actual definitions and arguments. [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) · [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) · [Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf)

## Translate the textbook setup

| Textbook object | Here |
| --- | --- |
| Two registers $`\mathcal X,\mathcal Y`$ | The arrival batches $`A=A_1A_2`$ and $`B=B_1B_2`$ define the early–late cut. The two specimen pairs are $`A_1B_1`$ and $`A_2B_2`$. |
| Swap $`W`$ | $`F_i`$ swaps $`A_i`$ with $`B_i`$, and $`F_1F_2`$ swaps the full batches. |
| Binary states $`\rho_0,\rho_1`$ | The two mixtures $`\sigma_E,\sigma_O`$ describe even and odd parity. Their individual factors are the normalized symmetric and antisymmetric states of dimension $`d`$. |
| POVM $`\{\mu(a)\}`$ | Early effects $`M_x`$ form a POVM. Their classical output $`x`$ selects the late binary effects $`Q_x,I-Q_x`$. |
| Separable and PPT measurement effects | These conditions apply across the batch cut. A separable decomposition can include vectors entangled across the two registers inside one batch. |

With equal parity priors, the causal effects give the success probability

```math
P=\frac12+\frac12\sum_x
\mathrm{Tr}\big[(M_x\otimes Q_x)(\sigma_E-\sigma_O)\big].
```

Refine the early effect and optimize $`Q_x`$ conditionally by the textbook binary test. The project uses the input symmetry to reduce this conditional norm to a maximization over one early pure vector, and then to the vector's Schmidt weights across the two **early** slots. A uniformly weighted orbit of local Weyl rotations realizes the corresponding early POVM. The [one-way frontier](../science/one-way-frontier.md) gives the derivation and solves the qutrit optimization. Its optimal seed has Schmidt rank two and unequal nonzero weights.

## Carry one qubit across the gap

Use [Watrous §§2.2.1–2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=15) to refine the instrument into Kraus maps to a two-level space. Compare the product-Weyl average of a rank-two projector with the zero-carry average of a rank-one effect. Apply the conditional Helstrom rule, then derive the first and second moments of the compressed swap expression used in the converse. [Qutrit two-level carry](../science/qutrit-two-level.md)

## Work through the Bell receiver

A qubit Werner pair is either the antisymmetric singlet or a uniform mixture of the three triplets. Each of these four Bell states carries two eigenvalues, one for $`X\otimes X`$ and one for $`Z\otimes Z`$. Measure these two commuting observables on each arrival batch. Their products across batches give the products of the corresponding eigenvalues of the two specimen pairs. Both products are positive precisely when the two specimen pairs have the same Bell label.

Guess even if the early and late Bell outcomes agree. The match probabilities on two singlets, on a singlet and a triplet, and on two independent uniform triplets are $`1`$, $`0`$, and $`1/3`$, respectively. With equal even subcase weights, the conditional success probability is $`2/3`$ in the even class and $`1`$ in the odd class. Their mean is $`5/6`$. A Bell measurement in each batch uses one CNOT, one Hadamard, and two computational measurements. The first Bell label occupies two classical bits across the gap.

## Continue into the project proofs

The textbook's one-pair twirl supplies the symmetry tool. The [project's qubit proof](../science/qubit-readout.md) combines it with prior interpolation to explain the change of optimal protocol. The [separable bound](../science/separable-bound.md) uses the two-pair twirl and exhibits effects attaining the PPT bound for fair labels. The [causal proof](../science/one-way-frontier.md) asks whether those effects can be realized with an early measurement followed by a late decision. Its exact causal spectrum shows why the separable benchmark is unreachable across the time cut for qutrits and in higher dimensions. [Related work](../references/RELATED_WORK.md)

The [one-qubit receiver](../science/memory.md) uses a rank-two compression on the first specimen pair and a projective measurement on the other. It shows how a receiver crosses the separable benchmark by changing what it retains across the cut.
