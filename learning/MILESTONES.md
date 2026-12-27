# Werner parity readout in 30 milestones

The first thirteen milestones build the objects, resources, and comparison classes needed to state the problem. The last seventeen connect the readout circuits to the prior transition, the higher-dimensional converse, and the effect of carrying one noisy qubit. The two phases end by reconciling definitions and results across the same arrival cut.

## Background and preliminaries

| ID | Central question | Understanding target | Dependencies and story role | Source pointers |
| --- | --- | --- | --- | --- |
| M01 | Which registers arrive together? | Label the early batch $`A_1A_2`$ and the late batch $`B_1B_2`$, then match each specimen pair $`A_iB_i`$. Each pairing identifies a different physical relationship. | Start with the four-register experiment and its time order. | [Model][model], [Watrous §2.1.1][watrous2] |
| M02 | What does the swap measure? | Explain how the swap of two equally sized registers acts on symmetric and antisymmetric vectors. Recover the two sector projectors from that operator. | M01. Identify the observable whose eigenvalue supplies each hidden label. | [Model][model], [Watrous Example 6.10][watrous6] |
| M03 | How is a sector prepared? | Normalize each sector projector by its dimension. Explain why the resulting state has the same maximally mixed one-slot marginal in either sector. | M02. Move from sector subspaces to the mixed states supplied each trial. | [Model][model], [Watrous §§2.1.2–2.1.3][watrous2] |
| M04 | How does a hidden parity become a state discrimination problem? | Form the conditional even and odd mixtures from the four two-label strings. Distinguish the even-class mixture weight from the prior probability of even parity. | M03. Move from the one-pair state to the two hypotheses of the task. | [Model][model], [Watrous §3.1.1][watrous3] |
| M05 | How do decision effects determine success? | Express two decisions as complementary effects. Convert their probabilities into average success and the bias $`2P-1`$ with equal parity priors. | M04. Set up an objective shared by every readout class. | [Model][model], [Watrous §§2.3.1–2.3.2][watrous2] |
| M06 | What is the best decision when all relevant registers are available? | Explain how the positive eigenspace of the weighted state difference gives the optimal binary test. Connect its trace norm with average success. | M05. Introduce the measurement that will serve both as a global benchmark and as a conditional late readout. | [Model][model], [Watrous Theorem 3.4][watrous3] |
| M07 | How do measured outcomes cross the time gap? | Describe a complete early POVM and a late binary effect chosen from its outcome. Convert such a protocol into a sum of product effects across the batches. | M03, M05. Account for all early outcomes and establish the one-way measurement class. | [One-way frontier][frontier], [Watrous §6.1.3][watrous6] |
| M08 | Which register split defines separable effects? | Recognize a sum of positive early–late product effects. Track how a factor can act jointly on the two registers in its own batch. | M01, M07. Place causal protocols inside a larger measurement class. | [Separable bound][sep], [Watrous §§6.1.1–6.1.3][watrous6] |
| M09 | What does transposition on the late batch do? | Apply partial transpose to a product operator. Explain why separability implies positivity after the transpose for both outcomes of a binary measurement. | M08. Introduce the linear matrix inequalities used to constrain the decision. | [Separable bound][sep], [Watrous §6.2.3][watrous6] |
| M10 | Which observables label the four Bell states? | Identify the two commuting observables that generate the Bell label, and relate their eigenvalue patterns to singlet and triplet states. | M02, M03, M05. Translate the qubit Werner states into classical distributions over Bell labels. | [Worked Bell receiver][worked], [Qubit readout][qubit] |
| M11 | What changes when the same basis rotation is applied to both halves of one pair? | Explain the invariance of the swap and its sector projectors. Use unitary averaging to replace a general effect with one built from the swaps while preserving all relevant objective values. | M02, M05, M09. Use the source symmetry on a measurement optimization. | [Separable bound][sep], [Watrous Theorem 7.15 and Example 7.25][watrous7] |
| M12 | What features of a pure early POVM seed survive local basis changes? | Read off its Schmidt weights across the two early slots. Connect them to the reduced operators and to the rank of the seed across those slots. | M01, M03, M07. Make an invariant parametrization available for the one-way proof. | [One-way frontier][frontier], [Watrous §6.1.1][watrous6] |
| M13 | Which resources can each readout comparison use? | Relate global, one-way, separable, and PPT testing to the same hypotheses and success measure. Identify the operations permitted before and after each arrival. | M04–M12. Assemble the setup needed for the new protocols and converses. | [Model][model], [Science reading map][science] |

## Narrative and innovation

| ID | Central question | Understanding target | Dependencies and story role | Source pointers |
| --- | --- | --- | --- | --- |
| M14 | How does a pairwise early readout work? | Compute the late diagonal states after a matched-basis early outcome. Use their classical likelihoods to justify the fair-label bias $`4/(d+1)^2`$. | M03–M07. Establish the benchmark under pairwise early measurements, with arbitrary late readout. | [Model][model], [One-way frontier][frontier] |
| M15 | How can two Bell measurements compare specimen labels? | Multiply the eigenvalues of the matching Bell stabilizers across the two batches. Explain how batch outcome equality detects equality of the two specimen labels. | M07, M10. Build the constructive qubit receiver from within-batch operations. | [Worked Bell receiver][worked], [Qubit readout][qubit] |
| M16 | Why does the fair-label protocol succeed with probability $`5/6`$? | Count the equality outcomes separately on two singlets, two triplets, and an unequal-sector pair. Compute the average over the two parity classes. | M04, M15. Quantify the protocol with all outcomes included. | [Worked Bell receiver][worked], [Qubit readout][qubit] |
| M17 | What do the two candidate qubit strategies do as the source weights vary? | Express the Bell score and the pairwise likelihood score as functions of the even-class weight. Identify their crossing and what it means for receiver choice. | M04, M14, M16. Compare achievable scores for the same binary test. | [Qubit readout][qubit] |
| M18 | Why does the original Bell-string prior lie at the crossing? | Count the nine even strings containing two triplets and the one containing two singlets. Connect the resulting conditional mixture to a single four-dimensional Werner pair across the batch split. | M02, M04, M17. Attribute the parity encoding and identify the prior that produces the tie. | [Qubit readout][qubit], [Related work][related] |
| M19 | How can a few optimal priors determine an entire curve? | Show that the optimum is convex in the even weight because each fixed effect has affine score. Use optimal bounds at the endpoints and crossing to prove sharpness between them. | M05, M09, M17–M18. Turn matched affine strategies into the exact qubit PPT and causal frontier. | [Qubit readout][qubit], [Watrous §1.2.1][watrous1] |
| M20 | Why do three coefficients suffice for the fair-label PPT problem? | Derive the effect form $`aI+b(F_1+F_2)+cF_1F_2`$ from independent pair rotations and pair interchange. Identify the term that survives the parity objective. | M04, M09, M11. Reduce a matrix optimization to inequalities in three real variables. | [Separable bound][sep] |
| M21 | How does a combination of inequalities certify optimality? | Use the swap and partial-transpose spectra to select the three constraints whose positive combination bounds the parity coefficient. Check that the stated effect reaches the bound. | M09, M20. Establish the fair-label PPT optimum in every dimension. | [Separable bound][sep], [Watrous §1.2.3][watrous1] |
| M22 | How do twirled product operators prove separable attainability? | Reconstruct each effect from the trace and three swap moments. Verify that the proposed twirled products have the needed moments and enter with nonnegative weights. | M08, M11, M20–M21. Tighten the interpretation of the PPT optimum to separable effects. | [Separable bound][sep] |
| M23 | How can early instruments be reduced to pure measurement seeds? | Refine all early effects to rank one and optimize their conditional late tests. Explain why the equal early marginals preserve the parity prior. | M03, M06–M07. Reduce the causal optimum to a bound for one branch. | [One-way frontier][frontier] |
| M24 | How can one optimizing vector produce a complete measurement? | Average its local Weyl orbit, recover the identity from the scaled projectors, and use the corresponding conditional Helstrom effect on each late branch. | M11–M12, M23. Turn the single-branch result into an attainable protocol. | [One-way frontier][frontier] |
| M25 | Which spectra control the classical score? | Derive the diagonal-plus-rank-one block, then concentrate the Schmidt tail when its weight is small enough. | M12, M23–M24. Compare all pure early seeds. | [One-way frontier][frontier] |
| M26 | Which classical maximizers survive in each dimension? | Recover the unequal qutrit weights and the product optimum for $`d\ge4`$. Show that each maximizing late projector fixes one early ray. | M14, M25. Identify the equality cases needed for noisy readout. | [Frontier][frontier], [Sharp tests][sharp] |
| M27 | What does one reliable qubit buy? | Compare the coordinate-plane protocol with the separable bias. Build the qutrit joint plane orbit and place its bias between the independent construction and the unrestricted upper bound. | M21–M22, M24, M26. Compare protocols with equal memory. | [Memory][memory], [Qutrit plane][plane] |
| M28 | Which noisy receivers beat the classical comparison? | Reconstruct the qutrit plane spectrum and the four-level product crossing. Use the Pauli simulation and the second-row perturbation to explain the jump in the optimal slope. | M06, M19, M26–M27. Separate a receiver crossing from the unrestricted threshold. | [Noisy plane][noisyplane], [Worked example][four], [Noisy memory][noise] |
| M29 | How large a source detects a barely useful memory? | Extract the weak row with four phases. Show why the two marginal slopes cannot each claim the whole kernel direction. Match the coefficient $`2/3`$ and the bias gain near onset. | M12, M25–M28. Separate source dimension from the size of the observable gain. | [Dimension cost][cost], [Crossover][cross], [Allocation example][allocation] |
| M30 | When does sharing the qubit beat assigning it to one pair? | Decompose the fixed-retention score into three negative masses. Compare the coordinate and joint encoders at $`19/20`$ and explain how that result coexists with the sharp onset law. | M06, M09, M13, M24, M27–M29. Relate the optimal allocation to the noise regime and the common resource count. | [Joint encoding][joint], [Allocation example][allocation], [Related work][related] |

[cross]: ../science/crossover.md
[joint]: ../science/joint-encoding.md
[allocation]: WATROUS_BRIDGE.md#where-to-spend-one-qubit
[sharp]: ../science/noisy-memory.md#a-sharp-classical-test-fixes-its-early-ray
[plane]: ../science/qutrit-two-level.md
[noisyplane]: ../science/qutrit-two-level.md#depolarization-of-the-carried-qubit
[four]: WATROUS_BRIDGE.md#work-through-a-noisy-four-level-source
[noise]: ../science/noisy-memory.md
[cost]: ../science/dimension-cost.md
[science]: ../science/README.md
[model]: ../science/model.md
[qubit]: ../science/qubit-readout.md
[sep]: ../science/separable-bound.md
[frontier]: ../science/one-way-frontier.md
[memory]: ../science/memory.md
[related]: ../references/RELATED_WORK.md
[worked]: WATROUS_BRIDGE.md#work-through-the-bell-receiver
[watrous1]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf
[watrous2]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf
[watrous3]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf
[watrous6]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf
[watrous7]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf
