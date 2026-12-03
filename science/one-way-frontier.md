# Exact one-way frontier

Consider two independent fair exchange labels and the task of guessing their parity. Both early registers can be measured together. The late measurement can depend on the entire early record, and only that classical record crosses the gap. The states, timing, and bias convention $`\beta=2P_{\mathrm{succ}}-1`$ are defined in [the model](model.md).

The optimal one-way bias is

```math
\beta_{\rightarrow}(d)=
\begin{cases}
\frac{2}{3}, & d=2,\\[4pt]
\frac{10+9\sqrt{6}}{128}, & d=3,\\[4pt]
\frac{4}{(d+1)^2}, & d\ge4.
\end{cases}
```

The qubit optimum uses a Bell measurement on each batch. In dimension three an early rank-two measurement gains over independent measurements by $`(9\sqrt{6}-22)/128`$ in bias. In dimensions four and higher, independent matched-basis projective measurements attain the full one-way optimum.

## Reduction to Schmidt probabilities

An early POVM can be refined to rank-one effects and all refined outcomes can be retained. Both hypotheses have the maximally mixed early marginal, so a rank-one outcome proportional to $`|\psi\rangle\langle\psi|`$ leaves the hypothesis prior unchanged. Its conditional late difference is

```math
\Delta_\psi=\frac{2}{(d^2-1)^2}(L\otimes L)(|\bar\psi\rangle\langle\bar\psi|),
\qquad L(X)=dX^{\mathsf T}-(\mathrm{Tr}X)I.
```

Indeed, the two normalized Werner projectors are the normalized Choi states of $`\Phi_\pm(X)=((\mathrm{Tr}X)I\pm X^{\mathsf T})/(d\pm1)`$. The fair parity difference is the tensor square of their difference divided by two. Conditional measurement of the early Choi registers applies that map to the conjugate of the early vector.

Local changes of basis on the two early slots give unitarily equivalent late differences. In Schmidt form write $`p_i`$ for the probabilities, in decreasing order with $`p_1=\max_i p_i`$, and put $`v_i=\sqrt{p_i}`$. The unscaled late difference $`H=(d^2-1)^2\Delta_\psi/2`$ is block diagonal. On the vectors $`|ij\rangle`$ with $`i\ne j`$ its eigenvalues are $`1-d(p_i+p_j)`$. On the span of $`|ii\rangle`$ its matrix is

```math
A=\mathrm{diag}(1-2dp_i)+d^2vv^{\mathsf T}.
```

Let $`X_+`$ and $`X_-`$ denote the positive and negative parts of a Hermitian matrix, with both parts positive semidefinite. The conditional optimum is $`\mathrm{Tr}(\Delta_\psi)_+`$. An average over early branches cannot exceed the best such value. Conversely, for any $`\psi`$, the projectors onto its orbit under the local discrete Weyl operators form a resolution of the identity after multiplying each by $`1/d^2`$, counting all $`d^4`$ group elements. Their average is $`I/d^2`$ because the Weyl average independently depolarizes both slots. Every orbit vector gives the same conditional bias, and the decoder applies its corresponding Helstrom measurement. Therefore

```math
\beta_{\rightarrow}(d)=\frac{2}{(d^2-1)^2}\max_{p}\mathrm{Tr}H_+.
```

For product $`p`$, direct substitution gives $`\mathrm{Tr}H_+=2(d-1)^2`$. For qubits, the exact value and attaining Bell protocol are given in [the qubit readout](qubit-readout.md).

## Two bounds on the diagonal block

Write $`h=\lambda_{\max}(A)`$. For $`d\ge3`$, the expectation in $`v`$ gives $`h\ge(d-1)^2>1`$. The rank-one secular equation and concavity in each Schmidt probability give

```math
1=d^2\sum_i\frac{p_i}{h-1+2dp_i}
  \le \frac{d^2}{h+1},
\qquad h\le d^2-1.
```

Also, positive rank-one interlacing bounds all the positive eigenvalues of $`A`$ below the largest by the positive diagonal entries of $`\mathrm{diag}(1-2dp_i)`$. Including the off-diagonal basis vectors, this yields

```math
\mathrm{Tr}H_+\le h+S(p),\qquad S(p)=\sum_{i,j}[1-d(p_i+p_j)]_+,
```

where $`[x]_+=\max(x,0)`$.

A separate bound applies when $`r=1-p_1\le 1/d`$. The principal block on indices $`2,\dots,d`$ is positive semidefinite. If all the corresponding entries of $`\mathrm{diag}(1-2dp_i)`$ are nonnegative, this follows directly. Otherwise $`p_2>1/(2d)`$ is the only negative diagonal index there. Set $`z=r-p_2`$. The remaining diagonal block has positive diagonal, and a Schur complement reduces the correction at index two to

```math
\frac{d^2p_2}{1+d^2\sum_{j>2}p_j/(1-2dp_j)}
\;\ge\;\frac{d^2p_2}{1+d^2z/(1-2dz)}
\;\ge\;2dp_2-1.
```

The last inequality follows from $`z\le 1/d-p_2`$. Thus $`A`$ has at most one negative eigenvalue. Its magnitude is maximized at fixed $`r`$ by the rank-two spectrum $`(1-r,r,0,\dots,0)`$. To see this, let $`u`$ be that spectrum's negative eigenvalue magnitude, set to zero if it has none. The denominators $`1+u-2dp_j`$ for $`j>1`$ are positive. This follows directly if $`r\lt1/(2d)`$ and by strict interlacing in the active two-dimensional block when $`r\ge1/(2d)`$. In the Schur complement for $`A+uI`$ at index one, the correction is at least the rank-two correction because

```math
\sum_{j>1}\frac{p_j}{1+u-2dp_j}\le\frac{r}{1+u-2dr}.
```

The rank-two block is positive semidefinite after this shift by the definition of $`u`$. Hence the same is true for every split of $`r`$. In this regime the positive off-diagonal eigenvalues sum to $`(d-1)(d-2)-2d(d-2)r`$. Since $`\mathrm{Tr} A=d^2-d`$, the fixed-$`r`$ maximum of $`\mathrm{Tr}H_+`$ is

```math
2(d-1)^2+u-2d(d-2)r.
```

## Qutrits

The off-diagonal eigenvalues for $`d=3`$ are $`3p_k-2`$, where $`k`$ is the remaining index. They have no positive contribution when $`p_1\le 2/3`$. In this regime, if $`A`$ has two negative eigenvalues, their total magnitude is $`h-6\le2`$. If it has one negative eigenvalue, it has magnitude at most two because $`A+2I\succeq0`$. For this last claim use $`(A+2I)/3=I-2\mathrm{diag}(p)+3vv^{\mathsf T}`$. The case $`p_1\le1/2`$ follows from the nonnegative diagonal. For $`p_1>1/2`$ a Schur complement at index one gives a correction of at least

```math
\frac{3p_1}{1+3(1-p_1)/(2p_1-1)}\ge 2p_1-1.
```

Consequently $`\mathrm{Tr}H_+\le8`$ when $`p_1\le2/3`$.

For $`r\le1/3`$, the rank-two reduction gives $`\mathrm{Tr}H_+=8+u-6r`$ at its fixed-$`r`$ maximum, with

```math
u=\left[\frac{3\sqrt{1+32r(1-r)}-5}{2}\right]_+.
```

On the positive branch of $`u`$ the function $`u-6r`$ is concave. Its stationary point is $`r_*=1/2-\sqrt{6}/8`$, with value $`(9\sqrt{6}-22)/4>0`$. The branch with $`u=0`$ gives only nonpositive values of $`u-6r`$. This proves the maximum and gives the Schmidt probabilities of the attaining Weyl-orbit measurement.

## Dimensions four and higher

First take $`r\le 1/d`$ and put $`k=d(d-2)`$. Shifting the active rank-two block by $`2kr I`$ gives positive diagonal entries and determinant

```math
1+k+[k(4+3k)-d^4]r+(3k^2+d^4)r^2.
```

For $`d\ge5`$ every coefficient is nonnegative because $`3(d-2)^2\ge d^2`$. For $`d=4`$ the polynomial is $`9-32r+448r^2>0`$. Thus $`u\le2kr`$, which gives $`\mathrm{Tr}H_+\le2(d-1)^2`$ in this regime.

Now take $`p_1\le1-1/d`$. The symmetric convex function $`S`$ is Schur-convex. The spectrum $`(1-1/d,1/d,0,\dots,0)`$ majorizes all spectra in this regime, so $`S\le(d-2)^2`$. If $`S\le(d-2)^2-1`$, the bound $`h\le d^2-1`$ gives $`h+S\le2(d-1)^2`$. It remains to prove $`h\le d^2-2`$ when $`S>(d-2)^2-1`$.

A coordinate at least $`1/d`$ contributes no row or column to $`S`$. On $`m`$ coordinates each at most $`1/d`$ and of total mass $`s`$, the inequality $`[1-x]_+\le 1-x/2`$ for $`0\le x\le2`$ bounds their total contribution by $`m^2-dms`$. Three or more coordinates at least $`1/d`$ give $`S\le(d-3)^2`$. With exactly two such coordinates the remaining mass must be less than $`1/[d(d-2)]\le1/8`$. In this case $`p`$ majorizes

```math
q^{(2)}=\left(\frac{7}{16},\frac{7}{16},\frac{1}{8(d-2)},\dots,\frac{1}{8(d-2)}\right).
```

With just one coordinate at least $`1/d`$, the remaining mass $`r\ge1/d`$ can be concentrated into entries up to the cap $`1/d`$ to upper bound $`S`$ by Schur-convexity. If $`r\ge2/d`$, two more coordinates reach the cap and give $`S\le(d-3)^2`$. Otherwise one more reaches the cap and the remaining $`d-2`$ entries carry $`r-1/d`$. The bound on their contribution forces $`r-1/d\lt1/[d(d-2)]`$. Hence $`p_1\ge5/8`$ and $`p`$ majorizes

```math
q^{(1)}=\left(\frac{5}{8},\frac{3}{8(d-1)},\dots,\frac{3}{8(d-1)}\right).
```

To bound $`h`$ it suffices, by its secular equation, that $`d^2\sum_i p_i/(d^2-3+2dp_i)\le1`$. The sum is Schur-concave, so either majorizing relation bounds it above by substituting the corresponding $`q`$. For either reference spectrum let $`w`$ be the mass of its larger coordinates and set $`a=2d q_1-3`$, $`b=2d q_d-3`$. The inequality at $`q`$ is equivalent to

```math
(wa+(1-w)b)d^2+ab\ge0.
```

For $`q^{(2)}`$ we have $`w=7/8`$, $`a\ge1/2`$, and $`b\ge-3`$. Eight times the left side is at least $`d^2/2-12\ge0`$ for $`d\ge5`$, and at $`d=4`$ its value is six. For $`q^{(1)}`$ we have $`w=5/8`$, $`a\ge2`$, and $`b\ge-9/4`$. Eight times the left side is at least $`13d^2/4-36>0`$. This completes the bound $`h\le d^2-2`$ in the remaining regime. The product measurement reaches the resulting bound on $`\mathrm{Tr}H_+`$.
