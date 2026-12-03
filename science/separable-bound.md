# Separable and PPT bounds at fair labels

In the [fair-label model](model.md), let $`F_i`$ swap the two halves of pair $`i`$. Average a binary PPT effect over independent common unitaries on the two pairs and over simultaneous exchange of pair indices. The average is PPT and retains its bias. Two-factor unitary invariance gives the form

```math
E=aI+b(F_1+F_2)+cF_1F_2,\qquad \beta=2c.
```

Under partial transpose on the late batch, each $`F_i`$ becomes $`d\Phi_i`$, where $`\Phi_i`$ is the normalized maximally entangled rank-one projector on that pair. Direct positivity of the complement on the two-antisymmetric sector and PPT positivity on the appropriate maximally entangled sectors give

```math
-a-db\le0,\qquad a+2db+d^2c\le1,\qquad a-2b+c\le1.
```

Take these inequalities with positive coefficients $`2(d+1)/(d+2),1,d/(d+2)`$, respectively. Their sum cancels $`a,b`$ and yields $`c\le 2/[d(d+1)]`$. The effect with

```math
a=\frac{d-1}{d+1},\qquad b=-\frac{a}{d},\qquad c=\frac{2}{d(d+1)}
```

saturates the three inequalities. Its three direct eigenvalues $`a+2b+c,a-c,a-2b+c`$ and its three transposed eigenvalues $`a,a+db,a+2db+d^2c`$ all lie in $`[0,1]`$.

## An exact separable decomposition

Let $`\mathcal T`$ denote the averaging above, and use $`|\Phi\rangle`$ for a maximally entangled vector between the two slots of a single batch. In the next display, $`[u:v]`$ denotes the rank-one product projector on batch vectors $`u,v`$. An averaged trace-one operator is fixed by its moments against $`F_1,F_2,F_1F_2`$.

| Product projectors before averaging | Moments after averaging |
| --- | --- |
| $`[\Phi:\Phi]`$ | $`(1/d,1/d,1)`$ |
| $`[00:11]`$ | $`(0,0,0)`$ |
| $`[00:01]`$ | $`(1/2,1/2,0)`$ |

Write $`t=\mathrm{Tr}E`$. The unnormalized effect moments are $`(d,d,d^2)`$, and $`t\ge d^2`$. The complement has trace $`d^4-t=2(d^3-d)`$ and moments $`(d^3-d,d^3-d,0)`$. Hence

```math
\begin{aligned}
E&=d^2\,\mathcal T([\Phi:\Phi])+(t-d^2)\,\mathcal T([00:11]),\\
I-E&=(d^4-t)\,\mathcal T([00:01]).
\end{aligned}
```

These equalities prove separability of both effects and give the sharp bias $`4/[d(d+1)]`$. The [exact causal bias](one-way-frontier.md) agrees with this value for qubits and is strictly smaller for every $`d\ge3`$. At $`d=3`$, compare $`(10+9\sqrt 6)/128`$ with $`1/3`$. For $`d\ge4`$, compare $`4/(d+1)^2`$ with $`4/[d(d+1)]`$. The separation concerns one-way causal access and permits both batches to be measured coherently within themselves.
