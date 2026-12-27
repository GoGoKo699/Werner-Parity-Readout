# When does a noisy qubit help?

A depolarizing qubit can preserve some entanglement yet give **no improvement** in this parity test. The interval where this happens depends on the size of each supplied register. At its upper endpoint, the best bias is continuous but its slope jumps. A nearly rank-one compression cannot be the first to win.

## The experiment and the result

Use [independently fair Werner labels](model.md). The receiver has arbitrary operations within each arrival batch, free forward classical records and one use of the channel

```math
\mathcal D_\lambda(Z)=\lambda Z+
  (1-\lambda)\mathrm{Tr}(Z)I_2/2,
  \qquad 0\le\lambda\le1.
```

The receiver knows the retention $`\lambda`$ but receives no flag for replacement. No other quantum system or prior shared entanglement spans the cut. The receiver decides every trial. Denote the best bias by $`b_d(\lambda)`$, and the [classical-record optimum](one-way-frontier.md) by $`b_d^{\rm cl}`$. Define

```math
\lambda_d=\max\{\lambda:b_d(\lambda)=b_d^{\rm cl}\}.
```

**Theorem.** For each fixed $`d\ge3`$ the bias equals the classical value throughout $`[0,\lambda_d]`$ and is strictly larger above it. Its left derivative at $`\lambda_d`$ is zero and its right derivative is positive. The following are bounds on the optimum.

```math
\begin{aligned}
 1/3 &\lt \lambda_3\le (6\sqrt6-5)/23,\\
 1/3 &\lt \lambda_d\le 1/3+2/(3d) &&(d\ge4),\\
 1/3+1/(10000d)&\le\lambda_d &&(d\ge128).
\end{aligned}
```

The [quantitative converse](dimension-cost.md) proves the last line. Consequently, the smallest local dimension $`d\ge3`$ in this family that detects retention $`1/3+\delta`$ by **any strict gain** grows as $`\Theta(1/\delta)`$ as $`\delta\downarrow0`$. The [sharp asymptotic](crossover.md) refines this to $`2/(3\delta)`$ times a factor tending to one. The exact qutrit threshold remains open. A gain in this ideal test need not be large enough to resolve with a given number of trials.

The transition also constrains the early measurement. Normalize any nonzero Kraus map by its Hilbert–Schmidt norm. For fixed $`d`$, there exist $`\eta_d,\tau_d\gt0`$ such that a branch beating the classical optimum for $`\lambda_d\lt\lambda\lt\lambda_d+\eta_d`$ has smaller squared singular value at least $`\tau_d`$. At onset a rank-two seed ties a rank-one seed. This statement concerns the shape of a winning branch. Its probability in an arbitrary mixture of protocols can be arbitrarily small.

## Reduce the experiment to one branch

Refine the early instrument to individual two-row Kraus operators, retaining each label. The equal early marginal $`I/d^2`$ makes the probability of a branch $`K`$ equal to $`\mathrm{Tr}(K^\dagger K)/d^2`$ under either hypothesis. The total bias is an average of conditional biases. Normalize a single seed to $`\mathrm{Tr}(K^\dagger K)=1`$. A change of carry basis commutes with the channel, so take the rows to be

```math
\sqrt{1-t}\langle a|,\quad \sqrt t\langle b|,
\qquad a\perp b,\quad 0\le t\le 1/2,
```

with both vectors unit. The batch difference before compression is $`2H/[d^2(d^2-1)^2]`$, with $`H=(dF_1-I)(dF_2-I)`$. Define

```math
\begin{aligned}
 T(Z)&=dZ-\mathrm{Tr}(Z)I_d,\qquad \Phi=T\otimes T,\\
 A&=\Phi(aa^\dagger),\qquad B=\Phi(bb^\dagger),\\
 C&=\Phi(ba^\dagger).
\end{aligned}
```

The swap identity $`\langle a|F_1F_2|b\rangle=ba^\dagger`$ fixes the order in $`C`$. The compressed $`H`$ and its noisy image are

```math
X=\begin{pmatrix}
(1-t)A&\sqrt{t(1-t)}\,C\\
\sqrt{t(1-t)}\,C^\dagger&tB
\end{pmatrix},
\qquad
X_\lambda=(\mathcal D_\lambda\otimes{\rm id})(X).
```

For a late even-decision effect $`0\le Q\le I`$, call $`\mathrm{Tr}(QX_\lambda)`$ its score. Multiply by $`2/(d^2-1)^2`$ to get the bias. Maximizing the score gives $`f(X_\lambda)`$, where $`f(Y)=\mathrm{Tr}(Y_+)`$ sums positive eigenvalues. The benchmark in score units is

```math
M=\max_{\|a\|=1} f(A)
=\begin{cases}
(10+9\sqrt6)/4 & d=3,\\
2(d-1)^2 & d\ge4.
\end{cases}
```

Every normalized seed is achievable. Use $`Kg^\dagger/d`$ over all $`d^4`$ products of two single-register Weyl operators. Averaging the trace-one early effect gives $`I/d^2`$, so the instrument is complete. Undo the recorded rotation on the late registers before applying the optimal binary test. Pair symmetry gives the same bias on every branch. This costs one noisy qubit and a classical label with $`d^4`$ possibilities, with ideal joint operations inside each batch.

The maximum over seeds and final effects exists by compactness. It is continuous and convex because each fixed score is affine in retention with uniformly bounded slope. A more reliable qubit can simulate a less reliable one by extra depolarization, so the optimum is nondecreasing. The classical benchmark is always available.

## Two receivers that bound the threshold from above

For qutrits the [joint two-plane instrument](qutrit-two-level.md#depolarization-of-the-carried-qubit) has bias $`(35+69\lambda)/256`$ on the segment containing its crossing with the benchmark. This gives the first upper bound.

For $`d\ge4`$ use the [coordinate two-plane receiver](memory.md#one-carried-qubit-for-fair-parity) on the first pair and measure the second in a matched basis. The normalized first-pair seed has equal weights in the plane. Compress $`dF-I`$ and apply the noise to the carry. When the late slot lies in the same plane the result is

```math
\lambda d F_{\rm plane}/2+
  \bigl[d(1-\lambda)/4-1/2\bigr]I .
```

The symmetric eigenvalue is $`[d(1+\lambda)-2]/4`$ with multiplicity three. The antisymmetric eigenvalue is $`[d(1-3\lambda)-2]/4`$, and outside the plane the eigenvalue is $`-1/2`$. For $`\lambda\ge1/3`$ the positive trace therefore beats the single-pair rank-one value $`d-1`$ exactly when $`\lambda\gt(d+2)/(3d)`$. The independent biases multiply. The classical pairwise receiver attains the full classical optimum in these dimensions, proving the upper bound. In particular $`\lambda_d\le1/2`$ in all dimensions under consideration.

## A sharp classical test fixes its early ray

We need two equality facts. At a maximizing $`a`$, the matrix $`A`$ has no zero eigenvalue. Also, if $`P`$ is its positive spectral projector, the top eigenvalue $`M`$ of $`\Phi(P)`$ is simple with eigenvector $`a`$. Indeed, self-adjointness of $`\Phi`$ gives $`\langle x|\Phi(P)|x\rangle\le M`$ for every unit $`x`$, with equality at $`a`$. To check simplicity, first identify all maximizers in the [classical proof](one-way-frontier.md).

* For $`d=3`$ the regime with largest Schmidt weight at most $`2/3`$ scores at most eight. In the remaining regime the unique optimal tail is $`r=1/2-\sqrt6/8`$. Splitting this tail strictly decreases the negative eigenvalue magnitude at the optimum. In the Schur complement there, $`x/(1+u-6x)`$ is strictly superadditive on positive pieces of the tail since its ratio to $`x`$ strictly increases. Thus the only maximizing probabilities are $`(1-r,r,0)`$ up to order.
* For $`d\ge4`$ the maximizers are products. For a nonzero tail at most $`1/d`$ the shifted determinant in the classical proof is strictly positive. In the other regime, equality in $`h\le d^2-1`$ requires a uniform spectrum, whose $`S`$ vanishes. That score is too small. When $`S\gt(d-2)^2-1`$ both reference-spectrum estimates for $`h\le d^2-2`$ are strict.

At the product $`a=|00\rangle`$ one has $`A=J\otimes J`$, $`J=d|0\rangle\langle0|-I`$, and $`\Phi(P)=2J\otimes J`$. This proves both facts. For the qutrit maximizer in Schmidt form, the off-diagonal basis eigenvalues $`3p_i-2`$ are nonzero. In the diagonal block the occupied two-by-two part has negative determinant, and the remaining eigenvalue is one. The positive space is spanned by

```math
c|00\rangle+s|11\rangle,\quad |12\rangle,\quad
 |21\rangle,\quad |22\rangle,
\qquad c^2+s^2=1
```

with real coefficients. The marginal of $`P`$ on either slot is $`\mathrm{diag}(c^2,1+s^2,2)`$. The block of $`\Phi(P)`$ on $`|00\rangle,|11\rangle`$ has trace five and contains $`a`$, so its eigenvalues are $`M,5-M`$. The remaining diagonal entries are among $`1,4-3s^2,-2,-2-3c^2`$. This gives simplicity in both cases.

## Why equality at one third forces rank one

At retention $`1/3`$ choose one of the three Pauli axes uniformly, measure the qubit and prepare its eigenstate at the late site. This preserves one third of every Bloch vector, implementing the channel even on correlated inputs. Lower retentions follow by extra replacement. For comparison, above one third the partial transpose of the normalized Choi state has antisymmetric eigenvalue $`(1-3\lambda)/4\lt0`$, so the channel can preserve entanglement.

For a Pauli ray $`u=(u_0,u_1)`$ the simulated branch has weight $`\|x_u\|^2/3`$ and late effect $`Q_u`$ with

```math
x_u=\sqrt{1-t}\,u_0 a+\sqrt t\,u_1 b,\qquad
Q_u=\langle u|Q|u\rangle.
```

It is a classical branch with unit early vector $`x_u/\|x_u\|`$ whenever its weight is nonzero. Thus the score is at most $`M`$. If $`t\gt0`$ and equality holds, all six rays maximize the classical score and every $`Q_u`$ is the unique positive spectral projector for its signal. Uniqueness uses invertibility.

A projection obtained by compressing an effect forces $`Q(|u\rangle\otimes y)=|u\rangle\otimes Q_u y`$ for every $`y`$. Apply positivity of $`Q`$ to the projected kernel and positivity of $`I-Q`$ to the projected range. Taking matrix elements between two nonorthogonal rays now gives $`Q_u=Q_v`$ by Hermiticity. The Pauli rays are connected by such overlaps, so they share one projector. By simplicity of the maximizing eigenvalue, this projector fixes a unique early ray. The two computational outcomes would then require $`a`$ and $`b`$ to be parallel, a contradiction.

## Why a small second row cannot win near onset

The equality argument alone still allows a sequence of rank-two winners converging to rank one. To exclude it, fix a classical maximizing $`a`$ and a unit $`b\perp a`$. Write $`\alpha_i`$ and $`-\gamma_j`$ for the positive and negative eigenvalues of $`A`$, with both magnitudes positive. By the simplicity proved above, $`L=M-\mathrm{Tr}(PB)\gt0`$.

For an invertible Hermitian $`Y`$ with positive projector $`P_Y`$, the coefficient of $`s^2`$ in $`f(Y+sU+s^2V)`$ is

```math
\mathrm{Tr}(P_Y V)+
 \sum_{i+,j-}\frac{|U_{ij}|^2}{y_i-y_j}.
```

To see this, differentiate $`P_Y^2=P_Y`$ and $`[Y,P_Y]=0`$ along the perturbation. The derivative of the projector has only opposite-sign blocks, with entries $`U_{ij}/(y_i-y_j)`$ for $`i+,j-`$. Differentiate the first variation $`\mathrm{Tr}(P_Y U)`$ once more, including the quadratic drift. This calculation permits degeneracies inside either sign. The positive projector varies analytically while the gap at zero persists, as seen by integrating the resolvent around the positive cluster.

Now average the classical tests of $`\sqrt{1-t}\,a+e^{i\theta}\sqrt t\, b`$ over uniform phase, optimizing each late effect. With $`s=\sqrt t`$ the drift is $`B-A`$ and the linear perturbation is $`e^{i\theta}C+e^{-i\theta}C^\dagger`$. No classical test scores above $`M`$. The averaged coefficient of $`t`$ must therefore be nonpositive, giving

```math
R=\sum_{i+,j-}
\frac{|C_{ij}|^2+|C_{ji}|^2}{\alpha_i+\gamma_j}
\le L.
```

For the noisy seed the unperturbed blocks are $`r_+A,r_-A`$, where $`r_\pm=(1\pm\lambda)/2`$. The trace of the drift against the positive projector is still $`-L`$. The coefficient of $`t`$ in the optimal score is

```math
\begin{aligned}
 -L+\lambda^2\sum_{i+,j-}
 \bigg(&\frac{|C_{ij}|^2}{r_+\alpha_i+r_-\gamma_j}\\
 &+\frac{|C_{ji}|^2}{r_-\alpha_i+r_+\gamma_j}\bigg).
\end{aligned}
```

For $`0\le\lambda\le1/2`$ we have $`\lambda^2\le r_-`$. Each fraction including its prefactor has strictly smaller weight than the corresponding one in $`R`$. At $`1/2`$ this uses the strictly positive magnitude multiplied by $`r_+`$ in each denominator. Hence the coefficient is strictly negative, including when $`R=0`$.

Suppose a sequence with $`t\downarrow0`$, positive $`t`$, and limiting retention at most $`1/2`$ scores at least $`M`$. Pass to a convergent subsequence of frames. The limiting $`a`$ must maximize the classical score. Near this limit the gap at zero is uniform, and the optimized score is even in $`s`$ because changing its sign conjugates the carry by a Pauli $`Z`$. The expansion is therefore uniform with continuous quadratic coefficient. Its strict negativity at the limit puts every sufficiently late score below its own value at $`t=0`$, which is at most $`M`$. This contradiction proves the stated bound away from rank one.

## The change in slope

Approach $`\lambda_d`$ from above by winning seeds. Compactness and the preceding bound give a rank-two seed tying $`M`$ at onset. Such a tie is impossible at $`1/3`$, proving the strict lower bound. Freeze this seed and an optimal final effect at the tie. Their affine score is strictly below $`M`$ at $`1/3`$ and equals $`M`$ at onset. Its slope is positive. The optimized score dominates this line on the right and is constant on the left.

For the size of the interval as the source dimension grows, continue to the [dimension bound](dimension-cost.md). The [worked example](../learning/WATROUS_BRIDGE.md#work-through-a-noisy-four-level-source) illustrates the local loss at a crossing. [Related work](../references/RELATED_WORK.md#testing-a-noisy-quantum-memory) places the test among memory certification games.
