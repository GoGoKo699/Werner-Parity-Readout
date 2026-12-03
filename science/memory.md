# Coherent memory between arrivals

The [model](model.md) charges the dimension $`m`$ of the quantum register that persists between arrival batches. Classical records may persist without restriction. A single carried qubit suffices to exceed the unassisted separable-measurement benchmark for fair parity in every dimension $`d\ge 3`$. Perfect readout has a different memory requirement.

## One Werner pair with finite memory

For equal priors on the normalized extreme Werner states in local dimension $`D`$, the optimal bias with memory dimension $`1\le m\le D`$ is

```math
\beta_{\mathrm{pair}}(D,m)=\frac{m+1}{D+1}.
```

The receiver refines the early instrument to individual Kraus operators $`K`$, stores the refined classical outcome, and uses the conditional Helstrom measurement at the late arrival. Refinement is allowed because classical information is free, and coarse outcomes can be recovered by forgetting the refinement. The Werner states are invariant under the same unitary on both slots, so the singular values of each $`K`$ determine its contribution. Let $`t_i`$ be its positive squared singular values and $`k\le m`$ their number.

The signal on the memory and late slot is the compression of $`DF-I`$ multiplied by $`2/[D(D^2-1)]`$. For each supported $`i`$, the diagonal vector $`|ii\rangle`$ has eigenvalue $`(D-1)t_i`$ before this normalization. For each supported $`i\lt j`$, the subspace spanned by $`|ij\rangle`$ and $`|ji\rangle`$ contributes the positive eigenvalue

```math
\frac{-(t_i+t_j)+\sqrt{(t_i-t_j)^2+4D^2t_it_j}}{2}
\le \frac{D-1}{2}(t_i+t_j).
```

The inequality follows from $`4t_it_j\le(t_i+t_j)^2`$. A late index outside the support gives a nonpositive eigenvalue. The trace of the positive part before normalization is at most $`(D-1)(k+1)\mathrm{Tr}(K^\dagger K)/2`$. The normalization and $`\sum_K\mathrm{Tr}(K^\dagger K)=D`$ give the upper bound.

For equality, use every size-$`m`$ coordinate subset $`S`$. Let $`P_S`$ project onto its span and let $`V_S`$ identify that span with the same $`m`$-dimensional register. Take $`K_S=V_SP_S/\sqrt{\binom{D-1}{m-1}}`$. Each coordinate occurs in $`\binom{D-1}{m-1}`$ subsets, so these Kraus operators form a trace-preserving instrument. Their nonzero singular values are equal within each outcome, so every branch saturates the bound. The terminal receiver uses the stored subset label and guesses the symmetric sector on the symmetric subspace of the stored register and the corresponding late subspace. It guesses the antisymmetric sector on the complement.

## One carried qubit for fair parity

For fair parity, the two labels are independently fair before conditioning on their parity. Use the subset receiver on the first pair with memory dimension $`m`$. On the second pair, use its $`m=1`$ version, which stores a coordinate label and compares it with the late coordinate. Make a decision on each pair and return their parity. The two correctness signs are independent and their product is the parity correctness sign, so the resulting bias is

```math
\beta_{\mathrm{ind}}(d,m)=\frac{2(m+1)}{(d+1)^2}.
```

At $`m=2`$, this is $`6/(d+1)^2`$, which exceeds the [unassisted separable and PPT bias](separable-bound.md) $`4/[d(d+1)]`$ for $`d\ge 3`$. The [zero-memory frontier](one-way-frontier.md) is strictly below that benchmark. Thus the smallest persistent memory dimension that reaches or exceeds the benchmark is two. Both early labels are kept and every trial yields a parity decision. The formula above is the optimum for independent processing with this allocation of coherent memory.

With qutrit specimens, a joint early instrument improves on independent allocation. The [qutrit two-level receiver](qutrit-two-level.md) reaches bias $`27/64`$ and gives an unrestricted upper bound of $`355/816`$.

## The combined Werner prior and perfect readout

Write $`w`$ for the fraction of the all-symmetric term within the even hypothesis. The odd hypothesis is the equal mixture of the two orders. With $`s_d=d(d+1)/2`$ and $`a_d=d(d-1)/2`$, the choice

```math
w_*(d)=\frac{s_d^2}{s_d^2+a_d^2}=\frac{(d+1)^2}{2(d^2+1)}
```

makes each parity hypothesis uniform on its support. These are the two extreme Werner states in dimension $`D=d^2`$ because the product of the two pair swaps is the swap of the entire early and late batches. The exact memory curve at this prior is therefore $`(m+1)/(d^2+1)`$ in bias for $`1\le m\le d^2`$. For qubits this is the historical uniform-Bell-string prior $`w_*=9/10`$.

For every $`0\lt w\lt 1`$, the even and odd supports are the same as at $`w_*`$. A binary effect that succeeds perfectly must act as identity on the even support and as zero on the odd support, so the existence of a perfect receiver depends only on those supports. The exact curve at $`w_*`$ rules out perfect readout with $`m\lt d^2`$ throughout the interior of the prior interval. Carrying both early slots, with $`m=d^2`$, attains perfect readout by measuring combined swap parity at the late arrival.
