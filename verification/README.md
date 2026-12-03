# Verification

Run from the repository root with Python 3.

```bash
python3 verification/verify.py
```

The script uses exact rational arithmetic and the Python standard library. It reconstructs the joint Bell outcomes from their amplitudes, checks the pairwise likelihood rule and the qubit crossover on 101 values of the prior, and reproduces the fair-label successes $`5/6`$ and $`13/18`$.

The qutrit checks reproduce the rank-two optimum $`(10+9\sqrt{6})/128`$ in bias, the squared optimizer identities, and the interval where the rank-two family beats the product readout. For dimensions 2 through 100 the script checks the dual combination and spectral inequalities for the fair-label positive-partial-transpose bound. It compares the separable effects to their targets using trace moments computed from swap permutations. For dimensions 4 through 100 it tests the determinant formula and the two reference spectra in the one-way converse. It also checks the rank-two carry protocol and the sector weights and comparator for the historical prior.

The two-level qutrit check recomputes the 18-dimensional compressed spectrum from the pair swaps, verifies the product-Weyl resolution by its phase and shift actions, and checks the moment coefficients and bound arithmetic.

The finite checks cover those formulas and instances. The [scientific account](../science/README.md) gives the global proofs and their hypotheses.
