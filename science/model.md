# Model and results

A source prepares two pairs on $`A_{1}B_{1}`$ and $`A_{2}B_{2}`$. It delivers the early batch $`A_{1}A_{2}`$, then the late batch $`B_{1}B_{2}`$. Each register has dimension $`d`$. The receiver reports the parity of the two symmetry-sector labels in a single trial.

Let $`F`$ swap the two factors of one pair. The symmetric and antisymmetric sector states are

```math
\rho_+=\frac{I+F}{d(d+1)},\qquad
\rho_-=\frac{I-F}{d(d-1)}.
```

The hypotheses have equal priors. Conditional on even parity, the labels are both symmetric with probability $`w`$ and both antisymmetric with probability $`1-w`$. Conditional on odd parity, the two opposite-label possibilities are equiprobable. Independent fair sector labels give $`w=1/2`$. Write $`\sigma_E,\sigma_O`$ for these conditional states.

In the baseline timing model, the receiver may jointly measure the two early registers and store any classical record. No quantum system or shared entangled auxiliary crosses the timing cut. When the late batch arrives, it may be jointly measured using the early record. This is a one-way LOCC measurement across the early–late split. A pairwise early receiver measures the early slots separately and can still make a joint late decision.

| Measurement class | Allowed operations at the timing cut |
| --- | --- |
| Causal, zero coherent memory | Arbitrary measurement within each batch and a classical record from early to late |
| Separable effects | Both binary POVM effects separable across the early–late split |
| Positive partial transpose (PPT) | Both POVM effects remain positive under transpose on the late batch |
| Coherent carry | One persistent quantum register in addition to the classical record |

The first three measurement classes are nested in the order shown. A separable effect decomposition can give an upper bound without supplying a causal implementation. An unrestricted joint measurement of all four registers reads both swap signs and succeeds with certainty.

For a binary effect $`E`$ guessing even, use the bias

```math
\beta=2P_{\mathrm{succ}}-1=\mathrm{Tr}[E(\sigma_E-\sigma_O)].
```

| Configuration | Exact or attained bias |
| --- | --- |
| Qubit, zero carry, all $`w`$ | Exact $`\max\{1-2w/3,4w/9\}`$, also optimal among PPT effects |
| Qubit, fair labels, pairwise early | Exact $`4/9`$ |
| Qutrit, fair labels, zero carry | Exact $`(10+9\sqrt{6})/128`$ |
| $`d\ge4`$, fair labels, zero carry | Exact $`4/(d+1)^2`$, attained by pairwise early readout |
| Fair labels, separable or PPT effects | Exact $`4/[d(d+1)]`$ |
| Qutrit, fair labels, one carried qubit | Attains $`27/64`$, with unrestricted upper bound $`355/816`$ |
| Fair labels, one carried qubit | Achieves $`6/(d+1)^2`$, strictly above the zero-carry PPT benchmark for $`d\ge3`$ |

The [noisy-memory experiment](noisy-memory.md) keeps independent fair sector labels, uses one known unflagged depolarizing qubit channel across the cut, and asks for a strict improvement over the optimal classical record. The bias equals that benchmark through a threshold $`\lambda_d\gt1/3`$ for each $`d\ge3`$. The [finite bounds](dimension-cost.md) and [sharp limit](crossover.md) give $`d(\lambda_d-1/3)\to2/3`$. At the scale $`\lambda=1/3+c/d`$ the gain in bias times $`d^3`$ tends to $`(3c-2)_+`$ for fixed $`c\ge0`$. At [fixed retention](joint-encoding.md) the optimal allocation of the qubit can change.

The [qubit account](qubit-readout.md) proves the prior crossover. The [one-way frontier](one-way-frontier.md) gives the exact causal optimum in every dimension at fair labels. The [separable bound](separable-bound.md) establishes the fair-label upper benchmark and its strict gap to causal readout for $`d\ge3`$. The [memory protocol](memory.md) gives the single-qubit construction.
