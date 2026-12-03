# Qutrit Werner parity with a two-level carry

Two independent qutrit Werner pairs have independently fair symmetric and antisymmetric sector labels. One register from each pair arrives early. The other two arrive after the memory boundary. The receiver keeps one two-level quantum memory and any classical record, and returns a parity decision on every trial. In the bias convention $`\beta=2P_{\rm succ}-1`$, the unrestricted optimum obeys

```math
\frac{27}{64}\le \beta_{\mathrm{opt}}\le \frac{355}{816}.
```

The lower bound improves on the independent-allocation bias $`3/8`$. The corresponding Haar-training experiment uses different source states and a different covariance action. [Quantum Label Parity Memory](https://github.com/GoGoKo699/Quantum-Label-Parity-Memory)

## Branch formulation

Write $`F_1,F_2`$ for the swaps within the supplied pairs and $`F=F_1F_2`$ for the swap of the entire early and late batches. For one qutrit pair, the difference of the two normalized Werner states is $`(3F_i-I)/12`$. Fair independent labels give the even-minus-odd difference $`\Delta=H/288`$, where

```math
H=(3F_1-I)(3F_2-I).
```

Refine the early instrument to single Kraus operators $`K`$ with at most two output levels and retain their classical indices. The late Helstrom decision gives total bias $`\sum_K\|(K\otimes I)H(K^\dagger\otimes I)\|_1/576`$. The squared Hilbert–Schmidt norms of the Kraus operators sum to nine. Thus the overall bias is an average of branch biases with weights $`\operatorname{Tr}(K^\dagger K)/9`$. These weights are the actual probabilities of the early records, since both hypotheses have maximally mixed early marginals.

## A product-Weyl receiver

Take the early plane $`P`$ spanned by $`(|01\rangle-|10\rangle)/\sqrt2`$ and $`(|02\rangle-|20\rangle)/\sqrt2`$, and let $`V`$ identify it with the memory. Let $`g`$ run over all 81 products of the single-qutrit Weyl operators $`X^aZ^b`$, with $`X|j\rangle=|j+1\pmod3\rangle`$ and $`Z|j\rangle=e^{2\pi i j/3}|j\rangle`$. Use the Kraus operators

```math
K_g=VPg^\dagger/\sqrt{18}.
```

The product-Weyl average of $`P`$ is $`2I/9`$, so these effects sum to identity. Store $`g`$ and apply the late Helstrom decision for that branch. The simultaneous action of $`g`$ on the early and late batches leaves $`H`$ invariant, so the same terminal decision can be used after undoing $`g`$ on the late registers.

More generally, the same average sends every trace-one early effect to $`I/9`$. For any normalized seed $`K`$ with $`\mathrm{Tr}(K^\dagger K)=1`$, the maps $`Kg^\dagger/3`$ therefore form a complete instrument with the seed's bias in every branch. Together with the branch average bound, this reduces the unrestricted optimum exactly to maximizing the conditional trace norm over one normalized two-row Kraus operator.

Let $`T=(VP/\sqrt2)\otimes I`$ be the normalized seed compression. The characteristic polynomial of $`4THT^\dagger`$ is

```math
(t+16)(t+4)^9(t+1)^2(t-2)(t-5)^2(t-14)^3.
```

Indeed, the rows of $`VP/\sqrt2`$ are $`(\langle01|-\langle10|)/2`$ and $`(\langle02|-\langle20|)/2`$, so the polynomial is obtained by compressing the integer swap matrices with these row differences. The eigenvalues have absolute sum $`27`$ after division by four, and each branch attains bias $`27/64`$. The all-trial success probability is $`91/128`$.

This branch value is optimal among rank-two Kraus maps supported in the antisymmetric early space $`\wedge^2\mathbb C^3`$, and in its product-unitary images. To see this, let $`\rho=K^\dagger K/\operatorname{Tr}(K^\dagger K)`$. The branch trace norm is the maximum of $`\operatorname{Tr}(HY)`$ subject to $`-\rho\otimes I\le Y\le\rho\otimes I`$. Mixing feasible witnesses proves concavity in $`\rho`$. The common local action $`U\otimes U`$ on the early registers acts on $`\wedge^2\mathbb C^3`$ as $`\det(U)\bar U`$ under the standard three-dimensional identification. It takes any antisymmetric two-plane to the displayed plane. The subgroup preserving the plane induces the full unitary action within it, so averaging $`\rho`$ over that subgroup gives the normalized plane projector without lowering the branch value.

## Upper bound for unrestricted compression

Fix a nonzero Kraus operator and normalize $`\rho=K^\dagger K/\operatorname{Tr}(K^\dagger K)`$. Choose a rank-two plane projector $`P`$ containing its support, padding the plane for a rank-one branch. Work on $`\mathcal W=\operatorname{ran}(P)\otimes\mathbb C^9`$, and put $`R=\rho\otimes I`$. Pulling the terminal even effect back through the polar isometry of $`K`$ and sandwiching by $`\sqrt R`$ gives an operator $`E`$ with $`0\le E\le R`$. The branch bias is $`\operatorname{Tr}(EH)/32`$, with operators on the early space compressed to $`P`$ when paired with $`E`$.

Let $`D`$ be the compression to $`\mathcal W`$ of $`P_{--}=(I-F_1)(I-F_2)/4`$, let $`A`$ be the compression of $`F`$, and define $`S=(I_{\mathcal W}-A)/2`$ and $`C=D-S/4`$. The mixed-sector projector compresses to $`S`$. The signal compresses to

```math
H|_{\mathcal W}=12C+\frac92 A-\frac12 I_{\mathcal W},
```

where $`H|_{\mathcal W}`$ denotes compression. On early and late plane vectors, $`A`$ is the swap between the two copies of the plane. It vanishes when the late vector lies outside the plane. Write $`\Pi_+`$ and $`\Pi_-`$ for its symmetric and antisymmetric plane blocks. Their $`R`$-weighted traces are $`3/2`$ and $`1/2`$, respectively. In particular, $`\operatorname{Tr}(EA)\le3/2`$. The one-dimensional antisymmetric block lies in the kernel of $`D`$, since $`P_{--}`$ is supported on the $`+1`$ eigenspace of the full batch swap. Thus $`C`$ acts on $`\Pi_-`$ by $`-1/4`$.

To compute the moments of $`C`$, write $`\ell=\operatorname{Tr}(\rho_1 P_1)+\operatorname{Tr}(\rho_2 P_2)`$, where subscripts denote the respective single-qutrit marginals. Then

```math
\begin{aligned}
\operatorname{Tr}(RD)&=1, &\operatorname{Tr}(RS)&=4,\\
\operatorname{Tr}(RD^2)&=(3+\ell)/16,
&\operatorname{Tr}(RS^2)&=9/4,\\
\operatorname{Tr}\bigl[R(DS+SD)\bigr]&=(1+\ell)/4.
\end{aligned}
```

For the $`D^2`$ identity, the single-pair partial trace map is $`\operatorname{Tr}_{\mathrm{late}}[P_-(X\otimes I)P_-]=(X+\operatorname{Tr}(X)I)/4`$, with $`P_-=(I-F_i)/2`$ for one pair. Apply it to both pairs and trace against $`\rho`$. The swap identities $`\operatorname{Tr}(RA)=1`$ and $`\operatorname{Tr}(RA^2)=2`$ give the moments of $`S`$. For the cross term, only the symmetric plane block contributes to $`\operatorname{Tr}(RDA)`$ and $`\operatorname{Tr}(RAD)`$. Expanding $`P_{--}`$ gives $`\operatorname{Tr}(RD\Pi_+)=(3-\ell)/4`$, yielding the stated cross term. It follows that $`\operatorname{Tr}(RC)=0`$ and $`\operatorname{Tr}(RC^2)=17/64`$ for every branch.

On the complementary block $`J=I_{\mathcal W}-\Pi_-`$, define $`B=JCJ+J/8`$. This operator is positive semidefinite since $`S`$ on $`J`$ has eigenvalues zero and $`1/2`$ and $`D\succeq0`$. Removing the weighted $`-1/4`$ eigenvalue gives

```math
\operatorname{Tr}(RJ)=17/2,\qquad
\operatorname{Tr}(RB)=19/16,\qquad
\operatorname{Tr}(RB^2)=51/128.
```

Set $`q_0=\operatorname{Tr}(E\Pi_-)`$ and $`q=\operatorname{Tr}(EJ)`$. Positivity and $`E\le R`$ give $`\operatorname{Tr}(EB)\le19/16`$. Cauchy–Schwarz on the spectral weights of $`B`$ on $`J`$ gives $`\operatorname{Tr}(EB)\le\sqrt{51q/128}`$. Substitution in the signal expression yields

```math
\frac{\operatorname{Tr}(EH)}{32}
\le \frac{27}{128}
    -\frac{7q_0}{64}-\frac{q}{16}
    +\frac38\min\left\{\frac{19}{16},\sqrt{\frac{51q}{128}}\right\}.
```

Drop the nonpositive $`q_0`$ term. The resulting expression increases up to $`q=(19/16)^2/(51/128)=361/102`$ and decreases thereafter. In the square-root regime, this follows from $`3(51/128)>19/16`$. Its value at the crossover is $`355/816`$. The same bound holds after averaging all branches, including arbitrary classical records. Whether the lower or upper bound can be tightened remains open.
