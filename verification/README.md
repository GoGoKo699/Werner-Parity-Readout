# Verification

Run from the repository root with Python 3.

```bash
python3 verification/verify.py
```

The script uses exact rational arithmetic and the Python standard library. It reconstructs the joint Bell outcomes from their amplitudes, checks the pairwise likelihood rule and the qubit crossover on 101 values of the prior, and reproduces the fair-label successes $`5/6`$ and $`13/18`$.

The qutrit checks reproduce the rank-two optimum $`(10+9\sqrt{6})/128`$ in bias, the squared optimizer identities, and the interval where the rank-two family beats the product readout. For dimensions 2 through 100 the script checks the dual combination and spectral inequalities for the fair-label positive-partial-transpose bound. It compares the separable effects to their targets using trace moments computed from swap permutations. For dimensions 4 through 100 it tests the determinant formula and the two reference spectra in the one-way converse. It also checks the rank-two carry protocol and the sector weights and comparator for the historical prior.

The two-level qutrit check recomputes the 18-dimensional compressed spectrum from the pair swaps, verifies the product-Weyl resolution by its phase and shift actions, and checks the moment coefficients and bound arithmetic.

The finite checks cover those formulas and instances. The [scientific account](../science/README.md) gives the global proofs and their hypotheses.

## Noisy qubit checks

The same command checks the [depolarized plane](../science/qutrit-two-level.md#depolarization-of-the-carried-qubit) without numerical diagonalization. Starting with the two physical swaps, it builds the integer compression and its repeated partial trace, checks commutation and computes power traces through degree 18. Newton's identities then fix each spectrum and that of the combined matrix, whose eigenvalues distinguish all joint pairs. The script checks each knot of the resulting bias curve and brackets its crossing with the classical qutrit value between 0.421606 and 0.421607.

The script checks the Pauli simulation on all four qubit matrix units. Gaussian integers in this check have small, exactly representable components. The [four-level example](../learning/WATROUS_BRIDGE.md#work-through-a-noisy-four-level-source) gives product biases $`2/15,4/25,14/75`$ at retentions $`1/3,1/2,2/3`$. At the middle retention the derivative with respect to the smaller row weight at zero is $`-16/225`$. The script sums the allowed transitions, keeping the two orders of the spectral denominators distinct.

The remaining checks exercise the [dimension proof](../science/dimension-cost.md) at integer dimensions from 128 through 299, 1,000 and 1,000,000. They check the inequalities between constants. The uniform bound over encoders and the existence of a rank-two tie follow from the proofs. These finite calculations do not determine the optimal qutrit threshold.

## Sharp onset and fixed noise

Look for the output line `Carry signal, crossover identities and joint win at retention 19/20 passed.` The tests use the same command and standard library as above.

* At dimensions 2, 3 and 4 the script expands both physical swaps on complex input rows. It applies the depolarizer and changes the carry basis, then compares every matrix entry with the independent [marginal formula](../science/crossover.md#the-signal-in-the-carry-basis) at retentions $`1/3,2/5,19/20,1`$. Clearing the common normalization and the channel denominator leaves small Gaussian integers. Omitting the carry rotation changes at least one entry in every case.
* A four-phase sum isolates the second row. Rational cases check the null vector, its derivative, the common-factor support cost and the conversion from excess score to bias. The limiting converse depends on [excluding collapsing rows](../science/crossover.md#a-weak-second-row-cannot-win) and bounding the two marginal slopes jointly. The finite tests alone do not prove uniformity over early maps.
* For the [joint encoder](../science/joint-encoding.md), the script recomputes the discriminants of both two-dimensional blocks and checks rational lower bounds on their square roots. The resulting excess coefficient is strictly above $`9/4000`$. Multiplying that bound by 5,000 already exceeds the linear cost coefficient $`19/2`$, proving the stated arithmetic for every larger dimension without building a large matrix.
