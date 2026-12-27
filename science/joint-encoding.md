# When should the two pairs share the qubit?

Near the [large-dimension onset](crossover.md), allocating the qubit to one pair attains the best leading gain. A different regime reveals the cost of this allocation. At fixed retention $`\lambda=19/20`$ a joint early encoder strictly beats **every receiver whose refined branches allocate the qubit to one pair** for every $`d\ge5000`$. The comparison allows the chosen pair to depend on the branch and the final test to be arbitrary. The dimension bound is sufficient. Its minimal value is open.

We keep the same fair labels, one unflagged use of the memory, unlimited forward classical records and all-trial bias. We first derive a variational expression for the leading bias at any fixed retention. This makes it possible to certify the separation with matrices of size at most eight.

## Three negative masses

Use the [carry-basis formula](crossover.md#the-signal-in-the-carry-basis). For a pure seed $`x`$ on the carry $`C`$ and slots $`U,V`$, set

```math
\begin{aligned}
N(Z)&=\mathrm{Tr}(-Z)_+,\\
J_\lambda(x)&=N(M_\lambda)+N(M_{\lambda,U})+N(M_{\lambda,V}).
\end{aligned}
```

Compute each negative mass on its own space, before adding any identity factors. At each fixed $`0\le\lambda\le1`$,

```math
\lim_{d\to\infty}d^2 b_d(\lambda)
=2\left(2+\sup_x J_\lambda(x)\right).
```

The supremum ranges over a qubit and two arbitrary finite-dimensional slots. Each negative mass is at most $`\lambda`$ because the subtracted term in $`M_\lambda`$ and its marginals is positive with trace $`\lambda`$. A carry basis change puts any such seed into [two-row form](noisy-memory.md#reduce-the-experiment-to-one-branch).

**Upper bound.** The score optimized over the late test equals $`N(\widetilde X_\lambda)`$ since the signal is traceless. Negative mass is subadditive by its variational formula over effects. The two marginals each have trace one, so their positive masses equal one plus their negative masses. The last term $`R_\lambda`$ is a density matrix. Thus in every dimension the score is at most

```math
d^2\left(2+J_\lambda(x)\right).
```

**Attainment in the limit.** Fix one seed with local supports of dimensions $`m,n`$ and embed it in dimension $`d\ge\max(m,n)`$. The signal splits according to membership in the two supports.

| Late slots inside their supports | Contribution to the score |
| --- | --- |
| Both | $`d^2 N(M_\lambda)+O_x(d)`$ |
| Only $`U`$ | $`d^2[1+N(M_{\lambda,U})]+O_x(d)`$ |
| Only $`V`$ | $`d^2[1+N(M_{\lambda,V})]+O_x(d)`$ |
| Neither | Zero |

Indeed, the double support has fixed dimension. Dropping all but the joint term there changes the negative mass by at most the trace norm of the omitted terms, of order $`d`$. The second row has $`d-n`$ copies of $`-dM_{\lambda,U}+R_\lambda\otimes I_m`$, so dropping the last term costs at most $`m`$ per copy. The third row follows by exchange and the fourth has only the positive carry marginal.

Multiply by the bias conversion $`2/(d^2-1)^2`$, then rescale by $`d^2`$. Taking the lower limit for each fixed seed **before** taking the supremum avoids any uniformity assumption on growing supports. This proves the formula without assuming the supremum occurs at finite dimension.

## Assigning the memory to one pair

A refined branch of this class factors into a qubit map on one early slot and a scalar functional on the other. That is, $`x`$ is a pure state on $`CU`$ times a fixed vector on $`V`$, or the roles reverse. The branch can retain its classical label and optimize the late test jointly. The two nonzero candidate negative masses coincide, so $`J_\lambda(x)=2N(M_\lambda)`$.

Write $`p,t`$ for the carry Schmidt weights, $`p+t=1`$, and $`h=(1-\lambda)/2`$. On $`|0a\rangle,|1b\rangle`$ the joint matrix is

```math
\begin{pmatrix}
 hp&-\lambda\sqrt{pt}\\
 -\lambda\sqrt{pt}&ht
\end{pmatrix}.
```

The complementary block is positive semidefinite. For $`\lambda\ge1/3`$ the trace of this block is fixed and its determinant $`(h^2-\lambda^2)pt`$ is minimized at $`p=t=1/2`$. Thus the maximal negative mass is $`(3\lambda-1)/4`$. The finite score bound above holds after averaging all branches, giving

```math
s_\lambda\le d^2[2+(3\lambda-1)/2].
```

In the limit the best $`d^2`$-scaled bias of this class is $`3(1+\lambda)`$. The [coordinate-plane receiver](noisy-memory.md#two-receivers-that-bound-the-threshold-from-above) attains it.

## A joint encoder with fixed noise

Use the following member of a [three-qubit family studied by Allen and Meyer](../references/RELATED_WORK.md#sharing-the-quantum-memory):

```math
x=\sqrt{3/5}|0,00\rangle+
\sqrt{1/5}(|1,10\rangle+|1,01\rangle).
```

The first index denotes the carry. The two rows compress the early vector $`|00\rangle`$ and the symmetric superposition of $`|10\rangle,|01\rangle`$ with squared weights $`3/5,2/5`$. Complete this map by the [product-Weyl orbit](noisy-memory.md#reduce-the-experiment-to-one-branch), retain one of $`d^4`$ classical labels, and use the noisy qubit once. Undo the recorded rotation on the late slots, rotate the carry by $`iY`$, and report odd on the negative space of the transformed signal. Every branch gives the same score. This construction counts coherent storage and permits ideal joint operations within each batch.

Put $`p=3/5,\ t=2/5,\ q=t/2`$. The joint block is the one just displayed. Tracing out either slot gives a marginal whose only possible negative block, in the basis $`|00\rangle,|11\rangle`$, is

```math
\begin{pmatrix}
 hp+(1-h)q&-\lambda\sqrt{pq}\\
 -\lambda\sqrt{pq}&hq
\end{pmatrix}.
```

At $`\lambda=19/20`$, let $`j`$ be the joint negative mass and $`r`$ the common marginal negative mass. The two quadratic equations give

```math
j=\frac{\sqrt{34657}-5}{400},\qquad
r=\frac{\sqrt{19009}-43}{400}.
```

In particular $`r\lt1/4`$ and $`j+2r\gt37/40+0.00225`$, since the square roots exceed $`186.16`$ and $`137.87`$ respectively. The product-branch ceiling for $`J_\lambda`$ is $`37/40`$. Thus the two positive marginal contributions more than compensate for the loss in the joint term. This establishes a strict asymptotic advantage. The same comparison at perfect retention gives $`J_1=(\sqrt6+\sqrt{13}-1)/5\gt1`$.

## A finite certificate

At retention $`19/20`$ use the joint negative eigenvector of $`M_\lambda`$ as an odd test on the double support. Its score contribution is at least $`d^2j-2dr-1`$. Each lifted marginal is bounded below by $`-rI`$ and the carry state by $`R_\lambda\le I`$. On each of the $`2(d-2)`$ single-support blocks, the positive space of the corresponding marginal gives at least $`d(1+r)-2`$, since the extended carry state there has trace two. Report even on the remaining block. Optimizing the final test can only improve this explicit score, which is at least

```math
d^2(2+j+2r)-(8+6r)d+7 .
```

Subtract the product-branch upper bound. The difference exceeds $`0.00225d^2-9.5d+7`$, positive for $`d\ge5000`$. This comparison prices the same memory, prior and all-trial objective on both sides. The best unrestricted fixed-retention encoder remains unknown.

[Sharp crossover](crossover.md) · [Finite checks](../verification/README.md) · [Scientific account](README.md)
