# How much does the first useful qubit buy?

Give a receiver [two independent fair Werner labels](model.md), unrestricted processing at each arrival, unlimited forward classical records and one unflagged depolarizing qubit between arrivals. There is no shared entanglement or other quantum storage across the cut. Every trial counts. Let $`b_d(\lambda)`$ be the best bias, twice the success probability minus one, and $`\lambda_d`$ the last retention that ties the classical optimum.

**Theorem.** For each fixed $`c\ge0`$, take $`\lambda=1/3+c/d`$ as the local dimension $`d`$ grows. Then

```math
\begin{aligned}
d(\lambda_d-1/3)&\longrightarrow 2/3,\\
d^3\left[b_d(\lambda)-\frac{4}{(d+1)^2}\right]
 &\longrightarrow (3c-2)_+ .
\end{aligned}
```

For $`c\lt2/3`$ the gain is **exactly zero** for all sufficiently large dimensions. For $`c\gt2/3`$, compressing one pair to a qubit and measuring the other separately gives the optimal leading gain against arbitrary joint encoders. That gain is one power of dimension smaller than the classical bias. With [fixed retention farther above one third](joint-encoding.md), a joint encoder can beat every such allocation.

The result does not decide the sign of smaller corrections at $`c=2/3`$ or the exact [qutrit threshold](qutrit-two-level.md#depolarization-of-the-carried-qubit). In particular the qutrit question at $`\lambda=2/5`$ stays open.

## A score and two costs

Use the [single-branch reduction](noisy-memory.md#reduce-the-experiment-to-one-branch). A normalized early map has rows $`\sqrt p\langle a|,\sqrt t\langle b|`$ with orthonormal vectors $`a,b`$, $`p=1-t`$ and $`0\le t\le1/2`$. The even decision effect $`Q`$ scores $`s_\lambda=\mathrm{Tr}(QX_\lambda)`$. Multiply the score by $`2/(d^2-1)^2`$ for the bias. For $`d\ge4`$ the classical score is $`L=2(d-1)^2`$. Every branch can be realized on all trials by a product-Weyl orbit.

For $`\lambda\ge1/3`$ the [coordinate-plane method](noisy-memory.md#two-receivers-that-bound-the-threshold-from-above) scores

```math
2(d-1)\frac{3[d(1+\lambda)-2]}4
=L+(3c/2-1)(d-1).
```

We can also keep the classical score. To prove the matching bound, consider any sequence of strict winners with $`d\to\infty`$ and fixed $`c\gt0`$. Each has $`t\gt0`$. Use the **same** map and test at every retention when computing its loss $`e=L-s_{1/3}`$ and its slope $`s'`$. Its excess is exactly $`cs'/d-e`$. We will show that the second row cannot disappear, then bound the cost $`e`$ from below and the slope from above.

Write $`\Delta_0=L-s_0`$. The [equatorial-ray estimate](dimension-cost.md#bound-the-gain-above-one-third) gives $`\Delta_0\le3e+6Lt`$. Affinity and the strict win imply

```math
(1+3c/d)e\lt (3c/d)\Delta_0,
\qquad e=O_c(dt).
```

## A weak second row cannot win

Suppose along a subsequence that $`t\to0`$. Simulate retention one third by [measuring and preparing in a random Pauli basis](noisy-memory.md#why-equality-at-one-third-forces-rank-one). For $`z=1,i,-1,-i`$ the four equatorial outcomes have weight $`1/6`$ each. The prepared carry and corresponding normalized early vector are

```math
u_z=(|0\rangle+z|1\rangle)/\sqrt2,
\qquad v_z=\sqrt p\,a+z\sqrt t\,b .
```

The computational outcome with vector $`a`$ has weight $`p/3`$. Every conditional classical loss is nonnegative. Each of these five is therefore $`O(dt)=o(d)`$.

For a vector $`w`$ among these five let $`w_0`$ be its leading product Schmidt vector. The [classical stability bound](dimension-cost.md#a-nearly-optimal-classical-vector-is-nearly-a-product) gives Schmidt tail $`O(t/d)`$. The top eigenvector of $`\Phi(ww^\dagger)`$ is within $`O(\sqrt{t/d})`$ of $`w`$ after aligning phase, by the [projected eigenvalue equation](dimension-cost.md#one-late-test-must-handle-incompatible-decisions). Its eigenvalue is at least $`(d-1)^2`$. On the space $`W(w_0)`$ differing from the product in exactly one factor, every eigenvalue is at most $`-d/2`$.

Put $`D=(I-Q)^{1/2}`$. Charge the missed top eigenvector and the wrongly accepted negative subspace to the conditional loss. Writing $`v_{z,0}`$ for the leading product of $`v_z`$, we obtain

```math
\begin{aligned}
\|D(u_z\otimes v_z)\| &= O(\sqrt{t/d}),\\
\|Q^{1/2}(u_z\otimes \xi)\| &= O(\sqrt t)
\end{aligned}
```

uniformly for unit $`\xi\in W(v_{z,0})`$. Indeed the squared errors cost at least $`(d-1)^2`$ and $`d/2`$ respectively before replacing the top eigenvector by $`v_z`$.

The first bound still identifies the weak row. Average the four vectors with weights $`\bar z^2/4`$. Only the term quadratic in $`z`$ survives, giving

```math
\left\|D\left(|1\rangle\otimes b\right)\right\|
=O(1/\sqrt d).
```

The second bound forces the opposite decision. To see this, $`b`$ approaches $`W(a_0)`$. Its component along $`a_0`$ is $`O(\sqrt{t/d})`$ by orthogonality to $`a`$. For its component orthogonal in **both** factors, project the identity $`\sqrt t\,b=v_1-\sqrt p\,a`$ onto that space. The leading products of $`v_1`$ and $`a`$ are within $`O(\sqrt t)`$ up to phase. Each local orthogonal projection of the first product thus has norm $`O(\sqrt t)`$, so the double projection has norm $`O(t)`$. Replacing the two products by the original vectors costs $`O(\sqrt{t/d})`$. Dividing by $`\sqrt t`$ proves the assertion.

The same distance estimate for each $`v_z`$ makes the projectors onto $`W(a_0)`$ and $`W(v_{z,0})`$ differ by $`O(\sqrt t)`$ in operator norm. Apply the second bound to the projected $`b`$ at $`z=\pm1`$ and subtract. It gives $`\|Q^{1/2}(|1\rangle\otimes b)\|=o(1)`$, impossible since the two squared norms sum to one. Thus $`t`$ stays bounded away from zero along winning sequences.

## Pass to a finite limiting space

Pass to a subsequence on which $`p,t`$ converge to positive limits. Both computational outcomes have conditional loss $`O(d)`$. For either $`a`$ or $`b`$, with Schmidt weights $`s_i`$, the [classical spectral bound](one-way-frontier.md#two-bounds-on-the-diagonal-block) gives

```math
\begin{aligned}
L-O(d)&\le h+S,\qquad h\le d^2-1,\\
S&=\sum_{ij}[1-d(s_i+s_j)]_+ .
\end{aligned}
```

Since $`d^2-S\ge d\sum_i\min(1,ds_i)`$, the sum is bounded. Only boundedly many weights exceed $`1/d`$, and the others have total mass $`O(1/d)`$. On each slot apply a common change of basis putting the retained Schmidt vectors for **both** rows inside a fixed finite coordinate space. Rotate the test accordingly. These are symmetries of the problem. After a further subsequence, $`a,b`$ converge in norm to orthonormal finite-support vectors. We use zero extensions when comparing spaces and write the same letters for limits when the context is clear.

## The signal in the carry basis

Use $`C`$ for the qubit and $`U,V`$ for the two slots of a row, identified with their late copies. Define

```math
\begin{aligned}
x&=\sqrt p\,|0a\rangle+\sqrt t\,|1b\rangle,\\
\rho&=\mathrm{Tr}_C(|x\rangle\langle x|),\\
M_\lambda&=\frac{1+\lambda}{2}I_C\otimes\rho
 -\lambda|x\rangle\langle x|.
\end{aligned}
```

The [swap compression](noisy-memory.md#reduce-the-experiment-to-one-branch) is represented by first transposing the carry of $`|x\rangle\langle x|`$. Conjugating the transposed carry by $`iY`$, with $`Y`$ the Pauli matrix, sends each transposed block $`Z^{\mathsf T}`$ to $`\mathrm{Tr}(Z)I-Z`$. The depolarizing channel then yields $`M_\lambda`$. This is a matrix identity. The receiver need only change the basis of its test.

Write $`M_{\lambda,U}=\mathrm{Tr}_V M_\lambda`$, likewise for $`V`$, and $`R_\lambda=\mathrm{Tr}_{UV}M_\lambda`$. Insert identities on missing slots in sums on the full space. Applying $`\Phi=T\otimes T`$ on the slots gives the transformed traceless signal

```math
\widetilde X_\lambda
=d^2 M_\lambda-d(M_{\lambda,U}+M_{\lambda,V})+R_\lambda.
```

Let $`P`$ be the transformed **odd** effect, so $`s_\lambda=-\mathrm{Tr}(P\widetilde X_\lambda)`$. Drop the retention subscript at one third. Each marginal has trace one before extension. Therefore

```math
\begin{aligned}
e={}&-4d+2+d^2\mathrm{Tr}(PM)\\
 &+d\,\mathrm{Tr}[(I-P)(M_U+M_V)]\\
 &+\mathrm{Tr}(PR).
\end{aligned}
```

Here $`M\ge0`$ by the Pauli simulation and $`R\ge I/3`$. As $`e=O(d)`$, each of the three nonnegative terms is $`O(d)`$. In particular $`\mathrm{Tr}(PM)=O(1/d)`$ and $`\mathrm{Tr}P=O(d)`$.

## The two marginal gains share one bound

A dot denotes the derivative in retention. For the limiting vector, the support $`\mathcal S`$ of $`M`$ has orthonormal basis

```math
|1a\rangle,\quad |0b\rangle,\quad
\sqrt p\,|0a\rangle-\sqrt t\,|1b\rangle .
```

In the carry tensored with the row plane the missing ray is $`y=\sqrt t\,|0a\rangle+\sqrt p\,|1b\rangle`$. The derivative vanishes outside this four-dimensional space. Substitution gives

```math
\Pi_{\ker M}\dot M\Pi_{\ker M}
=-3pt\,|y\rangle\langle y|.
```

Before lifting by identities, all the matrices and derivatives converge in trace norm, including their partial traces. Take a further subsequence on which the compressions of $`P`$ and the following two positive contractions to the fixed limiting coordinate spaces converge.

```math
G_U=\frac{\mathrm{Tr}_V(I-P)}d,\qquad
G_V=\frac{\mathrm{Tr}_U(I-P)}d .
```

The trace bounds above put the limits in the respective kernels of $`M,M_U,M_V`$. For example, $`\mathrm{Tr}(G_U M_U)=O(1/d)`$ before identity extension. Bounded operator norms and trace-norm convergence let us evaluate these pairings, and the derivative pairings, on the limiting compressions.

Thus $`\lim\mathrm{Tr}(P\dot M)\ge-3pt`$. The limiting $`G_U`$ lifted by the identity on the limiting $`V`$ space is supported in $`\ker M`$, since its pairing with the positive $`M`$ vanishes. The lifted effect is bounded above by $`\Pi_{\ker M_U}\otimes I_V`$. Evaluating the derivative on that kernel gives

```math
\begin{aligned}
\lim\mathrm{Tr}(G_U\dot M_U)&\ge-3pt\,q_U,\\
q_U&=\|(\Pi_{\ker M_U}\otimes I_V)y\|^2 .
\end{aligned}
```

The analogous bound holds for $`V`$. Crucially, $`q_U+q_V\le1`$. To prove this let $`a_U,b_U,a_V,b_V`$ be the local Schmidt supports of the limiting rows. If $`|0u\rangle+|1v\rangle`$ lies in $`\ker M_U`$, adjoining any vector on $`V`$ gives a vector orthogonal to $`\mathcal S`$. Hence $`v\perp a_U`$, $`u\perp b_U`$ and

```math
\sqrt p(\langle u|\otimes I)a
=\sqrt t(\langle v|\otimes I)b.
```

The common vector lies in $`a_V\cap b_V`$. In pairing $`y`$ with the lifted kernel, we may therefore first project its carry-zero part to $`b_U^\perp\otimes b_V`$ and its carry-one part to $`a_U^\perp\otimes a_V`$. The projection preserves every inner product with the lifted kernel, so its squared norm bounds $`q_U`$. For $`q_V`$ the roles of the two slots exchange, giving orthogonal subspaces in each carry block. The summed squared projections are therefore at most one.

Differentiate the score, using the trace-one marginals and $`\mathrm{Tr}(P\dot R)=O(d)`$. We obtain

```math
\begin{aligned}
\frac{s'}{d^2}
&=-\mathrm{Tr}(P\dot M)-\sum_{i=U,V}\mathrm{Tr}(G_i\dot M_i)
 +O(1/d),\\
\limsup\frac{s'}{d^2}&\le3pt(1+q_U+q_V)\le6pt .
\end{aligned}
```

## What is lost at one third?

We prove $`\liminf e/d\ge4pt`$. The limiting row plane determines which argument applies.

**The plane contains an entangled vector.** A nonzero two-by-two minor of the coefficient matrix is a homogeneous quadratic in the row coefficients. Only finitely many rays can be products. Rotate the six Pauli rays together to avoid these exceptional conditional vectors. The channel simulation is unchanged by covariance and the positive limiting row weights make the map of rays invertible.

For each such conditional vector let $`r\ge2`$ be its limiting Schmidt rank. Eventually $`S\le(d-r)^2`$, since the $`r`$ weights with positive limits each exceed $`1/d`$. Also

```math
h\le d^2-2d\sum_i s_i^2+o(d).
```

Indeed with $`z_i=\sqrt{s_i}`$ the top unit vector of $`I-2d\,\mathrm{diag}(s)+d^2zz^\dagger`$ approaches $`z`$ up to phase by the Rayleigh bound $`h\ge(d-1)^2`$. Substituting $`z`$ in the diagonal penalty costs $`o(d)`$. The limiting purity is at least $`1/r`$. Thus the conditional loss divided by $`d`$ has lower limit at least $`2r+2/r-4\ge1`$. Averaging suffices since $`4pt\le1`$.

**Every vector in the plane is a product.** Two products independent in both factors would sum to a rank-two vector. Up to exchanging slots, the limits therefore satisfy $`a=a'\otimes f,\ b=b'\otimes f`$ for one unit $`f`$. We have $`M=M_U\otimes|f\rangle\langle f|`$ and $`M_V=R\otimes|f\rangle\langle f|`$. For $`\mathcal S_U=\mathrm{supp}(M_U)`$, the only missing ray on the carry and two-dimensional local plane is $`y`$ with the common factor removed. Since $`R=\mathrm{diag}(1+t,1+p)/3`$,

```math
\begin{aligned}
k&=\mathrm{Tr}[\Pi_{\mathcal S_U}(R\otimes I_U)]\\
 &=2-\langle y|R|y\rangle=4/3+2pt/3 .
\end{aligned}
```

Two contributions to the loss remain even if we discard the joint term.

* The lower limit of $`\mathrm{Tr}[(I-P)(M_U+M_V)]`$ is at least $`1+k`$. Compress $`D_P(M_U+M_V)D_P`$, with $`D_P=\sqrt{I-P}`$, to the fixed subspace $`\mathcal S=\mathcal S_U\otimes f`$. On that subspace $`D_P`$ approaches the identity since $`\mathrm{Tr}(PM)\to0`$ and the limiting $`M`$ is strictly positive there. The lifted marginals converge in operator norm to the corresponding lifted limits. The two compressed traces tend to one and $`k`$.
* The lower limit of $`\mathrm{Tr}(PR)/d`$ is at least $`k+1`$. The trace of $`I-P`$ on each of $`\mathcal S_U\otimes V`$ and $`C\otimes U\otimes f`$ is $`o(d)`$. Indeed, replacing the two marginals in their bounded deficits by the limiting marginals costs $`o(d)`$ in trace norm after extension. Their limiting positive eigenvalues on the supports are fixed. Now take the disjoint subspaces $`\mathcal S_U\otimes f^\perp`$ and $`C\otimes U\otimes f`$, and let $`E`$ project onto their sum. In the compressed trace of $`\sqrt P R\sqrt P`$ we may replace the square roots by identity at cost $`o(d)`$. This follows from Hilbert–Schmidt Cauchy–Schwarz since $`\|E\|_2=O(\sqrt d)`$ and $`\|(I-\sqrt P)E\|_2^2\le\mathrm{Tr}[E(I-P)]=o(d)`$. The compressed limiting $`R`$ has trace $`(d-1)k+d`$.

Consequently $`\liminf e/d\ge 2(1+k)-4=2/3+4pt/3\ge4pt`$.

## Combine the bounds

Apply the preceding argument to a strictly winning sequence. On the extracted subsequence,

```math
\limsup\frac{s_{1/3+c/d}-L}{d}\le (6c-4)pt .
```

For $`c\lt2/3`$ the right side is strictly negative because the smaller row cannot disappear. This rules out infinitely many wins, including wins too small to survive the rescaling. At $`c=0`$ the Pauli simulation suffices. For $`c\ge2/3`$ the bound is at most $`3c/2-1`$. Applying it to a subsequence approaching any larger upper limit gives a contradiction. The coordinate method and the classical fallback match this bound. Converting scores to biases proves the theorem, and bracketing by fixed $`c`$ on either side gives the onset.

For $`\lambda=1/3+\delta`$, the smallest local dimension $`d\ge3`$ revealing any gain is asymptotic to $`2/(3\delta)`$. The [fixed-dimension strict gap](noisy-memory.md#the-change-in-slope) excludes every fixed finite set of dimensions as $`\delta\downarrow0`$. For the rest use the two-sided bounds on $`d(\lambda_d-1/3)`$ and round the sufficient dimension upward. No monotonicity in dimension is needed.

The [fixed-retention comparison](joint-encoding.md) explains why the allocation that suffices here can lose when the retention stays far above onset.
