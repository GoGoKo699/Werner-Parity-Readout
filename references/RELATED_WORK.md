# Related work

## Terhal, DiVincenzo and Leung

The original Bell-state hiding scheme conditions a uniform Bell string on the parity of the number of singlets. With two pairs, the even conditional mixture contains nine triplet–triplet strings and one singlet–singlet string. This yields $`w=9/10`$, the precise crossover point in the qubit theorem here. The parity encoding is inherited. The additional conclusion is how changing that prior alters the optimal timing-constrained decoder. [Hiding Bits in Bell States, model on pp. 1–2](https://arxiv.org/abs/quant-ph/0011042)

DiVincenzo, Leung and Terhal also study independent hidden bits at multiple tensor slots and use a product Werner twirl to control joint measurements. Their state family and twirling reduction supply a starting point for the finite parity test. [Quantum Data Hiding, Sec. V](https://arxiv.org/abs/quant-ph/0103098)

## Matthews and Winter

Matthews and Winter discriminate repeated copies with the same unknown sector label. They show that measuring each specimen separately is optimal in that model, even under the PPT relaxation. Their single-pair result supplies the bias at the uniform combined-sector prior, where the two slots reduce to a single larger Werner pair. The fair parity test here mixes both same-label inputs in one hypothesis and both opposite-label inputs in the other. That mixture permits a collective-within-batch gain in dimensions two and three. [On the Chernoff Distance for Asymptotic LOCC Discrimination of Bipartite Quantum States](https://arxiv.org/abs/0710.4113)

## Multifolding and entanglement swapping

Ha and Kim study multifold parity ensembles for bipartite data hiding, using PPT bounds for sources with orthogonal separable hypotheses. The present calculation determines a finite two-pair benchmark for Werner inputs and separates the PPT and separable optimum from causal achievability. [Quantum Data-Hiding Scheme Using Orthogonal Separable States, Secs. III–IV](https://arxiv.org/abs/2502.18656)

Bell-state entanglement swapping gives the equality rule for the two Bell records. Here it is applied to a sector-discrimination problem and compared with sharp measurement benchmarks at matched resources. [Żukowski et al., Event-Ready-Detectors Bell Experiment via Entanglement Swapping](https://doi.org/10.1103/PhysRevLett.71.4287)

## Dimension-limited discrimination

Puzzuoli and Watrous analyze how the dimension of an auxiliary system limits Werner–Holevo channel discrimination. The analogous single-pair calculation here begins with a supplied bipartite Werner state and restricts the output dimension of the causal receiver's early instrument. [Ancilla Dimension in Quantum Channel Discrimination](https://arxiv.org/abs/1604.08197)

[Entanglement-Assisted-Swap-Test](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test) uses rank-restricted compression and teleportation with pre-shared entanglement to simulate outcomes of a single distributed SWAP measurement. The two-specimen parity receiver here has no pre-shared entangled auxiliary and its primary zero-carry comparison acts on two independent sector labels.

## Testing a noisy quantum memory

Horodecki, Shor and Ruskai characterize [entanglement-breaking channels](https://arxiv.org/abs/quant-ph/0302031) by measure-and-prepare forms. For the qubit depolarizer the three Pauli bases give the explicit simulation at retention one third. Rosset, Buscemi and Liang supply a [complete family of games for testing quantum memories](https://doi.org/10.1103/PhysRevX.8.021033). In particular, every channel outside the entanglement-breaking set can be certified by some suitable game.

Here the game is prescribed. Two independently fair Werner sectors are encoded with the same local dimension $`d`$. There is a single noisy qubit transmission, free forward classical records, and a binary output on every trial. The [fixed-source result](../science/noisy-memory.md) finds a strict interval above the channel boundary with no gain in this game. The [dimension result](../science/dimension-cost.md) asks how large the supplied registers must be to see any gain as the channel approaches the boundary.

Philip and Streltsov study [entangled catalysts and memory in data hiding](https://arxiv.org/abs/2511.04408), including robustness for separable hiding hypotheses. A transmitted noisy qubit changes the permitted operations here. Cho et al. study [Werner-state verification with noisy Bell-diagonal resources](https://arxiv.org/abs/2612.22277), including a fixed-error copy cost for local Bell readout. A noisy entangled resource can implement a quantum channel by teleportation. The distinctions relevant here are the independently labeled two-pair parity source, optimization over all operations inside each batch, and the single-trial criterion.

[Quantum Label Parity Memory](https://github.com/GoGoKo699/Quantum-Label-Parity-Memory/blob/ca490394d8680dd7ad8438d48970cabb5536a06d/science/qutrit-two-level.md) compares two late labels drawn from unknown Haar prototypes. Its conditional hypotheses and symmetry group differ from those of Werner sector parity. The noisy threshold proved here applies only to the Werner experiment.

## Sharing the quantum memory

The three-qubit vector used in the [joint encoder](../science/joint-encoding.md) belongs to the family in Allen and Meyer, [Polynomial Monogamy Relations for Entanglement Negativity, Eq. (3)](https://arxiv.org/pdf/1502.04807#page=2), with their $`\omega=c=0`$. They investigate the possible joint and marginal entanglement negativities. Here the relevant sum comes from the parity score after the qubit passes through a depolarizing channel. We use the sum of negative eigenvalue magnitudes, half the trace norm excess for trace-one matrices. Our comparison uses that family as a receiver and allows arbitrary finite slot supports in the fixed-retention variational formula.

For [retention approaching one third](../science/crossover.md), the first nonzero score difference lies one order below the leading fixed-retention score. It depends both on the loss at the entanglement-breaking boundary and on how fast each test gains with retention. The two partial traces constrain that slope because their accessible kernel components use orthogonal parts of the same vector. This accounts for the optimality of one-pair allocation to leading order in that regime.
