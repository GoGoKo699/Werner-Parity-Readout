# Qubit parity readout

Use the [two-batch model](model.md) with $`d=2`$. The singlet spans the antisymmetric sector. The symmetric sector is the uniform mixture of the other three Bell states.

## Bell comparison

On receiving $`A_1A_2`$, measure in the Bell basis and save its two-bit outcome. On receiving $`B_1B_2`$, measure in the same basis. Guess even if the two records agree. Each Bell measurement uses a CNOT, a Hadamard on its control, and two computational-basis measurements.

The two within-batch outcomes agree exactly when the original Bell labels agree. To see this, record the eigenvalue signs of $`X\otimes X`$ and $`Z\otimes Z`$ in each batch. Multiplying the corresponding signs gives the product of the same stabilizer signs for the two original pairs. The two products are both positive precisely when those original labels coincide.

The match probability is one on the two-singlet input, one third on the symmetric–symmetric mixture, and zero on the opposite-sector mixture. The resulting bias is $`1-2w/3`$. At fair labels the success probability is $`5/6`$.

## Pairwise early benchmark

Refine each early effect to rank one. Every resulting product seed is equivalent to a computational-basis seed by independent rotations applied simultaneously on each pair. The early marginal is maximally mixed under both hypotheses. For each pair the conditional late states commute and a common-basis measurement has match probability $`2/3`$ for the symmetric state and zero for the singlet. Thus joint late processing can only use the likelihoods of the two same-or-different outcomes.

The four even-minus-odd probabilities in the order same/same, same/different, different/same, different/different are

```math
\frac{4w}{9},\qquad \frac{2w-3}{9},\qquad \frac{2w-3}{9},\qquad \frac{6-8w}{9}.
```

Adding the positive entries gives $`\max\{(6-4w)/9,4w/9\}`$. At fair labels this is $`4/9`$ in bias, or $`13/18`$ in success. At large $`w`$, guess even only when each same-pair basis comparison matches.

## Exact receiver crossover

The optimum over PPT effects is convex in $`w`$ because it is a supremum of affine functions. At $`w=0`$, Bell comparison attains the universal upper bound of one. At $`w=9/10`$, the two conditional states are the extremal Werner states for the combined early and late dimensions of four. The joint swap's symmetric space splits into two components of dimensions nine and one. Its antisymmetric space splits into two components of dimension three. Uniformity within each combined sector yields precisely the displayed prior. The one-pair PPT bias there is $`2/5`$. Both readouts attain it. [Matthews and Winter](../references/RELATED_WORK.md#matthews-and-winter)

At $`w=1`$, [twirl the binary effect](separable-bound.md) to $`E=aI+b(F_1+F_2)+cF_1F_2`$. Its bias is $`2(b+c)`$. Direct positivity implies $`a\ge c`$ and $`a\ge 2b-c`$. In particular $`a\ge(b+c)/2`$. The PPT complement requires $`a+4(b+c)\le1`$, so the bias is at most $`4/9`$. Pairwise readout attains this value.

The chords between the three verified points upper-bound the optimum. Bell and pairwise readout attain the two chords:

```math
\beta_{\mathrm{causal}}(2,w)=\beta_{\mathrm{PPT}}(2,w)
=\max\left\{1-\frac{2w}{3},\frac{4w}{9}\right\}.
```

Bell readout gives strictly higher bias than the best pairwise early measurement when $`0\le w\lt9/10`$. At or above the transition, the pairwise measurement is optimal. The original uniform Bell-string encoding conditioned on parity has $`w=9/10`$. [Terhal, DiVincenzo and Leung](../references/RELATED_WORK.md#terhal-divincenzo-and-leung)
