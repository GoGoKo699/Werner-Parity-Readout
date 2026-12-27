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

## Work through a noisy four-level source

Let every register have dimension four. The two independent labels are fair. A qubit crosses the gap through depolarization with retention $`\lambda`$. Compare the following three numbers.

1. With a classical record alone, the exact bias is $`4/25`$. The corresponding success probability is $`29/50`$.
2. At retention $`1/3`$, choose a Pauli axis at random, measure the stored qubit immediately and prepare the measured eigenstate later. Each Bloch coordinate survives with probability one third, so this simulation works on a qubit correlated with the late registers too. Apply the channel and measurement rules of [Watrous Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).
3. Use the coordinate two-plane compression on the first pair and the matched-basis readout on the second. At $`\lambda=1/2`$ the first pair's positive symmetric eigenvalue is one, with multiplicity three. The [conditional Helstrom rule](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) gives bias $`2\cdot3/15=2/5`$. The second bias is $`2/5`$, giving the product $`4/25`$. At retention $`2/3`$ the product bias rises to $`14/75`$.

The tie at one half concerns this receiver. An unrestricted receiver can cross earlier. To see why the shape of the early map matters, vary the weights in its first plane from $`1,0`$ to $`1-t,t`$, keeping retention at one half. Take $`a=|00\rangle`$, $`b=|10\rangle`$. With $`J=\mathrm{diag}(3,-1,-1,-1)`$, the cross block before noise is proportional to $`4|1\rangle\langle0|\otimes J`$. In the [small-row calculation](../science/noisy-memory.md#why-a-small-second-row-cannot-win-near-onset), the diagonal loss in score units is 24. The four nonzero transitions recover

```math
\frac14\left(\frac{144}{9/4+9/4}
 +\frac{3\cdot16}{3/4+3/4}\right)=16.
```

The derivative of bias at $`t=0`$ is therefore $`2(16-24)/225=-16/225`$. Giving a weak second row to the classical seed initially hurts, even though equal row weights tie at the same retention. Randomly mixing the two tied protocols would keep the bias constant. These are different physical changes to the receiver.

## Continue into the project proofs

The textbook's one-pair twirl supplies the symmetry tool. The [project's qubit proof](../science/qubit-readout.md) combines it with prior interpolation to explain the change of optimal protocol. The [separable bound](../science/separable-bound.md) uses the two-pair twirl and exhibits effects attaining the PPT bound for fair labels. The [causal proof](../science/one-way-frontier.md) asks whether those effects can be realized with an early measurement followed by a late decision. Its exact causal spectrum shows why the separable benchmark is unreachable across the time cut for qutrits and in higher dimensions. [Related work](../references/RELATED_WORK.md)

The [one-qubit receiver](../science/memory.md) uses a rank-two compression on the first specimen pair and a projective measurement on the other. It shows how a receiver crosses the separable benchmark by changing what it retains across the cut.

## Where to spend one qubit

Suppose the retention is only $`1/d`$ above one third. The [classical bias](../science/one-way-frontier.md) is $`4/(d+1)^2`$. The coordinate method gives one pair the whole qubit. With $`c=1`$ its excess **score** is $`(d-1)/2`$. Apply the conversion from the [conditional test](../science/noisy-memory.md#reduce-the-experiment-to-one-branch) to get

```math
\begin{aligned}
\text{extra bias}&=\frac{d-1}{(d^2-1)^2},\\
\text{extra success probability}&=\frac{d-1}{2(d^2-1)^2}.
\end{aligned}
```

This receiver gains at every $`d\ge4`$, yet its extra success probability is only of order $`1/d^3`$. The [sharp converse](../science/crossover.md) proves that sharing the qubit cannot improve the leading coefficient here.

Now fix retention at $`19/20`$ while increasing dimension. A useful way to compare encoders comes from three textbook operations.

1. Apply [partial transpose](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf#page=43) on the qubit of the pure seed. Conjugate by $`iY`$ and mix in replacement noise. This gives the matrix $`M_\lambda`$ in the [carry-basis formula](../science/crossover.md#the-signal-in-the-carry-basis). A partial transpose can give negative eigenvalues. It is a calculation on a matrix, with no physical transpose required.
2. Take [partial traces](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=11) over each slot separately. For a seed that uses only the first pair, one marginal retains the whole negative mass and the other has none. A joint seed can put negative mass in both.
3. Use the [binary decision theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=6). The odd effect selects the negative space of the **full** traceless signal. Decomposing that signal according to the two local supports explains why three different negative masses add in the leading score.

At this retention a one-pair allocation gives a sum at most $`0.925`$. The [joint seed](../science/joint-encoding.md#a-joint-encoder-with-fixed-noise) gives about $`0.45291+2(0.23718)=0.92727`$. The difference survives the finite-dimensional corrections for $`d\ge5000`$. This comparison holds the noise fixed. In the first calculation the noise approaches the entanglement-breaking boundary with dimension.
