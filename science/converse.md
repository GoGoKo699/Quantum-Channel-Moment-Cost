# Converse for independent channel draws

[Model](model.md) · [Batch cost](cost.md)

For $`0\lt\varepsilon\le 1/4`$, any estimator that succeeds with probability at least $`2/3`$ on every instance needs at least

```math
\begin{aligned}
 B&\ge\frac{\exp(N I(m/N))}{576\,\varepsilon^2}
 \qquad (1\le m\le N),\\
 I(a)&=\tfrac12[(1+a)\ln(1+a)+(1-a)\ln(1-a)] .
\end{aligned}
```

Use $`0\ln 0=0`$. For $`m>N`$, no finite batch count suffices. Both claims hold even with a known pure input, unitary qubit channels, and an arbitrary joint measurement on all batches.

## A target that separates two laws

Let $`U_\theta=\mathrm{diag}(1,e^{i\theta})`$ and $`\mathcal E_\theta(X)=U_\theta XU_\theta^\dagger`$. Use a trivial reference, or append a fixed pure reference and act on it by the identity. Choose

```math
|\mathrm{GHZ}_m\rangle=\frac{|0^m\rangle+|1^m\rangle}{\sqrt 2},
\qquad
O=|0^m\rangle\langle 1^m|+|1^m\rangle\langle 0^m|.
```

The observable has norm one and expectation $`\cos(m\theta)`$ after the parallel channel uses. Put $`\delta=2\varepsilon`$. On two interlaced grids of even and odd indices, define the laws

```math
\theta_\ell=\frac{\pi\ell}{m},
\qquad
\mu_\pm(\theta_\ell)=\frac{1\pm\delta(-1)^\ell}{2m},
\qquad 0\le \ell\lt 2m.
```

Each law is normalized and nonnegative. Since $`\cos(m\theta_\ell)=(-1)^\ell`$, their target means are $`+\delta`$ and $`-\delta`$. An estimate within $`\varepsilon`$ has the correct sign. Thus a successful estimator distinguishes the laws with probability at least $`2/3`$ under equal priors.

The input copy in every batch is identical under the two hypotheses and independent of the draw. Tensoring with this common state leaves both trace distance and root fidelity unchanged. It therefore suffices to compare the averaged Choi data.

## Which phase information survives a batch?

A normalized Choi ket is $`|\psi_\theta\rangle=(|00\rangle+e^{i\theta}|11\rangle)/\sqrt 2`$. In its tensor power, let $`|k\rangle`$ denote the normalized uniform superposition of strings of pairs with exactly $`k`$ pairs equal to $`|11\rangle`$ and the rest equal to $`|00\rangle`$. Then

```math
|\psi_\theta\rangle^{\otimes N}
=\sum_{k=0}^N \sqrt{p_k}\,e^{ik\theta}|k\rangle,
\qquad
p_k=2^{-N}\binom Nk.
```

The phase mode of $`|k\rangle\langle k'|`$ is the charge difference $`k-k'`$, as in [Marvian and Spekkens, *Modes of asymmetry*](https://arxiv.org/abs/1312.0680). Here the finite Fourier sum gives the entire calculation. Write $`\sigma_\pm`$ for the one-batch average of $`(|\psi_\theta\rangle\langle\psi_\theta|)^{\otimes N}`$ under $`\mu_\pm`$. For any integer $`d`$,

```math
\sum_{\ell=0}^{2m-1}\mu_\pm(\theta_\ell)e^{id\theta_\ell}
=\mathbf 1_{\{d\equiv 0\pmod{2m}\}}
\ \pm\ \delta\,\mathbf 1_{\{d\equiv m\pmod{2m}\}}.
```

Indeed, multiplying by $`(-1)^\ell`$ shifts the frequency by $`m`$. Set $`d=k-k'`$ and multiply by $`\sqrt{p_{k} p_{k'}}`$ to obtain the matrix entries of $`\sigma_\pm`$.

**If $`m>N`$**, the second indicator vanishes for all available differences. Hence $`\sigma_+=\sigma_-`$. Independent draws give the same state under both hypotheses for every number of batches, contradicting the required discrimination probability.

## Two parity classes in each residue

Assume $`m\le N`$. For each $`0\le r\lt m`$, write $`k=r+jm`$ and sum over nonnegative $`j`$ with $`k\le N`$. Define

```math
\begin{aligned}
|u_r\rangle&=\sum_{j\ \mathrm{even}}\sqrt{p_{r+jm}}\,|r+jm\rangle,
& e_r&=\|u_r\|^2,\\
|v_r\rangle&=\sum_{j\ \mathrm{odd}}\sqrt{p_{r+jm}}\,|r+jm\rangle,
& o_r&=\|v_r\|^2 .
\end{aligned}
```

Distinct residues are orthogonal. Within a residue, entries with the same parity have Fourier coefficient one, while those of opposite parity have coefficient $`\pm\delta`$. In the normalized directions of $`u_r,v_r`$ the resulting blocks are

```math
\sigma_\pm=\bigoplus_{r=0}^{m-1} A_r^\pm,
\qquad
A_r^\pm=
\begin{pmatrix}
e_r & \pm\delta\sqrt{e_{r} o_{r}}\\
\pm\delta\sqrt{e_{r} o_{r}} & o_r
\end{pmatrix}.
```

Zero directions can be omitted or padded with zeros. The block traces $`s_r=e_r+o_r`$ sum to one.

Use root fidelity $`F(A,C)=\|\sqrt A\sqrt C\|_1`$. It adds over matching direct sums. For positive semidefinite two-by-two matrices, squaring the sum of the two singular values gives $`F(A,C)^2=\mathrm{Tr}(AC)+2\sqrt{\det A\det C}`$. Thus

```math
F_r=F(A_r^+,A_r^-)=\sqrt{s_r^2-4\delta^2e_{r} o_{r}}.
```

For $`s_r>0`$, rationalizing the difference gives

```math
s_r-F_r=\frac{4\delta^2 e_{r} o_{r}}{s_r+F_r}
\le 4\delta^2 \min(e_r,o_r).
```

A zero block contributes nothing. Consequently only the smaller parity mass in each residue can substantially reduce the fidelity.

## A binomial tail bounds the smaller masses

The open interval $`|k-N/2|\lt m/2`$ contains at most one integer per residue modulo $`m`$. In every residue at least one parity class lies entirely outside that interval. The smaller mass is bounded by the mass of that outside class, even if the outside class is the larger one. For $`K\sim\mathrm{Bin}(N,1/2)`$ this gives

```math
\sum_{r=0}^{m-1}\min(e_r,o_r)
\le \Pr\!\left(|2K-N|\ge m\right)
\le 2\exp\!\bigl(-N I(m/N)\bigr).
```

For the last step, $`\mathbb E e^{t(2K-N)}=(\cosh t)^N`$. Apply Markov's inequality to the upper tail and symmetry to the lower tail. With $`a=m/N`$, the supremum of $`at-\ln\cosh t`$ over $`t\ge 0`$ equals $`I(a)`$, attained at $`t=\tfrac12\ln((1+a)/(1-a))`$ for $`a\lt 1`$. At $`a=1`$ take $`t\to\infty`$, giving $`I(1)=\ln 2`$. Summing the block bounds yields

```math
1-F(\sigma_+,\sigma_-)
\le 4\delta^2\sum_r\min(e_r,o_r)
\le 32\varepsilon^2\exp\!\bigl(-N I(m/N)\bigr).
```

## Collective measurements across batches

Independence of the draws gives $`\sigma_\pm^{\otimes B}`$ under each law. Let $`D_B=\tfrac12\|\sigma_+^{\otimes B}-\sigma_-^{\otimes B}\|_1`$. The optimal equal-prior discrimination probability is $`(1+D_B)/2`$ by the Helstrom bound, so the sign test requires $`D_B\ge 1/3`$. By the Fuchs–van de Graaf inequality and multiplicativity of root fidelity, with $`F=F(\sigma_+,\sigma_-)`$,

```math
\frac19\le D_B^2
\le 1-F^{2B}
\le 2B(1-F)
\le 64B\varepsilon^2\exp\!\bigl(-N I(m/N)\bigr).
```

Rearranging proves the stated bound. At $`m=N`$ the cost is at least $`2^N/(576\varepsilon^2)`$. Only the two extreme charges $`0`$ and $`N`$ can then carry the distinguishing coherence.
