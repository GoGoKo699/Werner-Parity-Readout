# How large must the Werner pairs be?

A noisy qubit can make the [fair parity test](noisy-memory.md) more accurate than any classical record if its retention exceeds one third and the supplied registers are large enough. Here we bound the required dimension from below for arbitrary receivers.

**Claim.** For $`d\ge128`$, no gain is possible at

```math
0\le\lambda\le\frac13+\frac1{10000d}.
```

This finite guarantee applies at every displayed dimension. The [sharp crossover proof](crossover.md) uses the stability estimates below to determine the leading constant in the limit. The [coordinate-plane receiver](noisy-memory.md#two-receivers-that-bound-the-threshold-from-above) wins for $`\lambda\gt1/3+2/(3d)`$. Together the bounds give $`\lambda_d-1/3=\Theta(1/d)`$.

The main obstacle is a branch with a very weak second row. It can lose arbitrarily little at one third. We will show that its possible improvement above one third is small in the same proportion.

## A nearly optimal classical vector is nearly a product

Use the [branch scores](noisy-memory.md#reduce-the-experiment-to-one-branch), with benchmark $`M=2(d-1)^2`$. For a unit vector $`x`$ the best classical score is $`f(\Phi(xx^\dagger))`$. Write $`p_1=1-r`$ for the largest Schmidt weight of $`x`$. We first prove

```math
\begin{aligned}
 M-f(\Phi(xx^\dagger))\lt d/32
 \quad\Longrightarrow\quad
 &r\lt1/d,\\
 &M-f(\Phi(xx^\dagger))\ge d^2r.
\end{aligned}
```

In the [Schmidt calculation](one-way-frontier.md#two-bounds-on-the-diagonal-block), write $`z_i=\sqrt{p_i}`$, and let $`h`$ be the top eigenvalue of

```math
D=I-2d\,\mathrm{diag}(p)+d^2zz^\dagger .
```

The score is at most $`h+S`$, where $`S=\sum_{ij}[1-d(p_i+p_j)]_+`$ is Schur-convex and $`h\le d^2-1`$.

Suppose first that $`r\ge1/d`$. If $`p_1\le1/3`$, majorization by the vector with three equal nonzero weights gives $`S\le(d-3)^2`$. The loss is then at least $`2d-6`$. Otherwise, majorization by $`(1-1/d,1/d,0,\ldots)`$ gives $`S\le(d-2)^2`$. Take a unit top eigenvector $`w`$ of $`D`$, aligning its phase with $`z`$. Since $`h\ge(d-1)^2`$ by testing $`z`$,

```math
|\langle w,z\rangle|^2\ge1-2/d,
\qquad \|w-z\|\le2/\sqrt d.
```

Thus $`|w_1|\ge1/(2\sqrt3)`$ and $`h\le d^2+1-d/18`$ by keeping the first diagonal penalty. The loss is at least $`d/18-3\ge d/32`$.

For $`r\le1/d`$ the [rank-two reduction](one-way-frontier.md#two-bounds-on-the-diagonal-block) bounds the score by $`M+u-2d(d-2)r`$. Here $`u`$ is the negative eigenvalue magnitude of the occupied two-by-two block for weights $`1-r,r`$, or zero if it is positive semidefinite. Its trace and determinant are

```math
2+d(d-2),\qquad (d-1)^2-4d^2(d-1)r(1-r).
```

A negative eigenvalue forces the other eigenvalue to exceed the trace, giving $`u\le4d^2(d-1)r/[2+d(d-2)]\le5dr`$. The loss is therefore at least $`d^2r`$. This proves the implication.

## One late test must handle incompatible decisions

Fix a normalized seed with orthonormal vectors $`a,b`$ and smaller row weight $`t`$. Fix also its final effect $`Q`$. Write

```math
\Delta_\lambda=M-\mathrm{Tr}(QX_\lambda),\qquad
e=\Delta_{1/3}.
```

At one third, the [six Pauli rays](noisy-memory.md#why-equality-at-one-third-forces-rank-one) simulate the channel. Each conditional loss is nonnegative. We claim $`e\ge dt/256`$.

Suppose instead that $`e\lt dt/256`$, so $`t\gt0`$. Focus on the computational ray $`|0\rangle`$ and the equatorial ray $`|+\rangle`$. Their probabilities are $`(1-t)/3`$ and $`1/6`$. The corresponding unit early vectors are

```math
a,\qquad v=\sqrt{1-t}\,a+\sqrt t\,b .
```

Each conditional loss is at most $`6e\lt d/32`$. By the preceding estimate each vector has Schmidt tail at most $`6t/(256d)\le t/64^2`$. Call their leading product Schmidt vectors $`a_0,v_0`$. Use the projective distance

```math
D(x,y)=\|xx^\dagger-yy^\dagger\|_\infty
       =\sqrt{1-|\langle x,y\rangle|^2}.
```

Both $`D(a,a_0)`$ and $`D(v,v_0)`$ are at most $`\sqrt t/64`$. Since $`D(a,v)=\sqrt t`$, the triangle inequality yields

```math
D(a_0,v_0)\ge (31/32)\sqrt t,\qquad
|\langle a_0,v_0\rangle|\gt 0.65 .
```

For the second bound use the upper estimate $`D(a_0,v_0)\le(33/32)\sqrt t`$ and $`t\le1/2`$.

In the Schmidt bases of $`a`$, write $`a_0=|00\rangle`$. Let $`W`$ be the space spanned by $`|0j\rangle,|j0\rangle`$ for $`j\ne0`$. Its vectors differ from the leading product in exactly one register. The eigenvalues of $`A=\Phi(aa^\dagger)`$ on $`W`$ are at most $`-d/2`$, since each is $`1-d(p_1+p_j)`$. On the other hand, $`v_0`$ has significant weight in $`W`$. If $`x,y`$ are its squared overlaps with the two leading factors, then

```math
\|\Pi_W v_0\|^2=x(1-y)+y(1-x)\ge xy(1-xy).
```

Indeed $`x+y\ge2\sqrt{xy}`$ and $`2s-3s^2+s^4=s(1-s)^2(2+s)\ge0`$ for $`s=\sqrt{xy}`$. Therefore $`\|\Pi_W v_0\|\ge0.65(31/32)\sqrt t`$.

Let $`\eta`$ be the unit top eigenvector of $`\Phi(vv^\dagger)`$. Its eigenvalue $`h`$ is at least $`(d-1)^2`$. The following sharper estimate keeps the error proportional to $`\sqrt t`$ even for arbitrarily small $`t`$. Work in the Schmidt bases of $`v`$ and identify its diagonal subspace with the coordinates of $`z`$ above. The top eigenvector lies in this subspace because the other eigenvalues are at most one. Put $`U=I-zz^\dagger`$. Project the eigenvalue equation onto $`z^\perp`$ to obtain

```math
\begin{aligned}
 &(h-1+2d\,U\mathrm{diag}(p)U)U\eta\\
 &\quad=-2d\langle z,\eta\rangle U\mathrm{diag}(p)z .
\end{aligned}
```

Subtracting $`p_1 I`$ from the diagonal on the right shows that the squared norm of $`U\mathrm{diag}(p)z`$ is at most $`\sum_{i\gt1}p_i(p_i-p_1)^2\le r`$, where $`r`$ is now the tail of $`v`$. The operator on the left is bounded below by $`d(d-2)I`$. Hence

```math
D(\eta,v)\le\frac{2\sqrt r}{d-2},\qquad
D(\eta,v_0)\le \left(1+\frac2{d-2}\right)\frac{\sqrt t}{64}.
```

Aligning phases turns the second distance into a Euclidean bound at most $`\sqrt2`$ times as large. Thus $`\|\Pi_W\eta\|\ge\sqrt t/2`$. Take $`\xi`$ to be its normalized projection. The same late effect $`Q`$ should reject $`|0\rangle\xi`$ and accept $`|+\rangle\eta`$. Their squared overlap is at least $`t/8`$.

For unit $`u,w`$ the sum of the probabilities of wrongly accepting $`u`$ and wrongly rejecting $`w`$ is at least $`|\langle u,w\rangle|^2/2`$. Split the inner product using $`Q+(I-Q)`$, apply Cauchy–Schwarz to both terms and square. Here each wrong decision enters its conditional spectral loss with coefficient at least $`d/2`$. For $`\xi`$ this follows from the entire negative subspace $`W`$, even if $`\xi`$ is not an eigenvector. Both ray weights are at least $`1/6`$, so

```math
e\ge\frac16\,\frac d2\,\frac{t}{16}
=\frac{dt}{192}.
```

This contradicts the assumed loss and proves $`e\ge dt/256`$.

## Bound the gain above one third

The four equatorial Pauli rays alone average to $`I_2/2`$. For these rays set $`Q_u=\langle u|Q|u\rangle`$ and

```math
R_u=M I-\Phi(Q_u),\qquad
v_u=\sqrt{1-t}\,a+e^{i\theta_u}\sqrt t\,b.
```

The conditional score of any classical effect lies in $`[-M,M]`$ because its complement reverses the sign. Self-adjointness of $`\Phi`$ therefore gives $`0\le R_u\le2M I`$. Under complete replacement, the loss equals the uniform average over the four rays of

```math
(1-t)\langle a|R_u|a\rangle+
 t\langle b|R_u|b\rangle .
```

Use $`\sqrt{1-t}\,a=v_u-e^{i\theta_u}\sqrt t\,b`$ and the squared triangle bound in the seminorm of $`R_u`$. The expression is at most $`2\langle v_u|R_u|v_u\rangle+6Mt`$. These four conditional losses had total weight $`2/3`$ at retention one third. Consequently

```math
\Delta_0\le3e+6Mt\le(3+3072d)e.
```

The score of this fixed seed and fixed late test is affine. For $`z\ge0`$ with $`1/3+z\le1`$,

```math
\begin{aligned}
\Delta_{1/3+z}
   &=(1+3z)e-3z\Delta_0\\
   &\ge [1-3z(2+3072d)]e .
\end{aligned}
```

This is nonnegative through $`z=1/(10000d)`$. The bound holds for every seed and test, hence for their optimum.

## Invert the bound

The [fixed-dimension strict inequality](noisy-memory.md#the-change-in-slope) excludes all $`3\le d\lt128`$ for sufficiently small positive $`\delta`$. Among the remaining dimensions a gain at $`1/3+\delta`$ requires $`d\gt1/(10000\delta)`$. Every integer $`d\gt2/(3\delta)`$ large enough for the coordinate-plane protocol suffices. This proves the inverse-linear dimension law without assuming that the exact thresholds decrease monotonically.
