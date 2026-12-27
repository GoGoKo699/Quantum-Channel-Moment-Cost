# Exact simultaneous teleportation from Choi copies

[Model](model.md) · [Batch cost](cost.md)

**Claim.** Fix $`1\le m\le N`$ and put $`n=N-m`$. Condition on a single draw of a qubit channel $`\mathcal E`$. Given $`N`$ copies of its normalized Choi state, one joint measurement can herald the exact output of $`m`$ parallel uses on an arbitrary input, including its correlations with a reference. The success probability is independent of both channel and input. It is

```math
p_{N,m} =
\frac{1}{2^N(N+1)}
\sum_{\ell=0}^{\lfloor n/2\rfloor}
(n-2\ell+1)^2\binom{N+1}{\ell}.
```

This is the qubit probability in [Kopszak et al., Eq. (14)](https://arxiv.org/pdf/2008.00856v3#page=6), with $`k=m`$ and spin $`s=n/2-\ell`$. The companion analysis in [Studziński et al., Section III](https://arxiv.org/pdf/2008.00984v4#page=5) sets up the problem for $`k\le\lfloor N/2\rfloor`$. We verify the measurement directly over the entire range, including $`m=N`$. The application requires only achievability.

## Registers and measurement

Write $`C=C_1\cdots C_m`$ for the input and $`R`$ for an arbitrary reference. The input state $`\rho_{RC}`$ is independent of the supplied copies. Our convention for each copy is

```math
\begin{aligned}
|\Phi\rangle_{AE}&=\frac{|00\rangle+|11\rangle}{\sqrt{2}},
\qquad \Phi=|\Phi\rangle\langle\Phi|,\\
J_{\mathcal E}^{AD}&=(\mathrm{id}_A\otimes\mathcal E_{E\to D})(\Phi_{AE}).
\end{aligned}
```

Thus $`\mathrm{Tr}\,J_{\mathcal E}=1`$ and $`J_{\mathcal E}^A=I_A/2`$. The measurement acts on $`C`$ and the $`N`$ untouched halves $`A=A_1\cdots A_N`$. A success outcome is an ordered tuple $`i=(i_1,\ldots,i_m)`$ of distinct port labels. There are $`L=N!/n!`$ such tuples. Write $`A_i`$ for the selected registers in tuple order and $`A_{\bar i}`$ for the rest. Use the same convention for $`D`$.

For a set $`U`$ of $`r`$ qubits, let $`P_j^U`$ project onto the full spin-$`j`$ subspace, including every copy of that representation. The allowed spins are $`j=r/2-\ell`$ for integers $`0\le\ell\le\lfloor r/2\rfloor`$. For the empty set take $`P_0^\varnothing=1`$. Define

```math
\begin{aligned}
t_{n/2-\ell} &= 2^m\frac{(n-\ell+1)!}{(N-\ell+1)!},\\
\Theta_{\bar i} &= \sum_j t_j P_j^{A_{\bar i}},\\
M_i &= \left(\bigotimes_{a=1}^m\Phi_{C_a A_{i_a}}\right)\otimes\Theta_{\bar i},
\\
M_{\mathrm{fail}}&=I_{CA}-\sum_i M_i .
\end{aligned}
```

Here each Bell factor has trace one. The operators $`M_i`$ are positive by construction. Distinct tuples can use the same ports, so the main issue is to bound their sum.

## Positivity of the failure effect

Conjugate all effects on $`C`$ by $`(\mathrm{i}Y)^{\otimes m}`$, where $`Y`$ is the Pauli matrix. This basis change turns each Bell projector into a singlet projector and preserves the spectrum of the sum. Write $`Q_i`$ for the product of the selected singlet projectors and set

```math
S_j=\sum_i Q_i\otimes P_j^{A_{\bar i}}.
```

Each singlet has spin zero. Consequently $`S_j`$ is supported on total spin $`j`$ of $`AC`$, and the supports for distinct $`j`$ are orthogonal. The conjugated sum of success effects is $`\sum_j t_j S_j`$. It suffices to prove $`t_j\|S_j\|_\infty\le 1`$ for each $`j`$.

**Spin sectors.** The multiplicity $`g_r(u)`$ of spin $`u`$ on $`r`$ qubits is the dimension of the magnetic-weight $`u`$ space minus that of the weight $`u+1`$ space. Indeed, every spin at least $`u`$ contributes one vector of weight $`u`$ per copy. Thus, with out-of-range binomial coefficients set to zero,

```math
g_r(u)=\binom{r}{r/2-u}-\binom{r}{r/2-u-1},
\qquad
\frac{g_r(u)}{2u+1}=\frac{1}{r+1}\binom{r+1}{r/2-u}.
```

The tuple sum makes $`S_j`$ invariant under separate permutations of $`A`$ and $`C`$. It also commutes with common $`\mathrm{SU}(2)`$ rotations. By Schur–Weyl duality the spin-$`J`$ sector on $`A`$ is a spin representation tensored with an irreducible permutation representation of dimension $`g_N(J)`$, with distinct permutation representations for distinct $`J`$. The same holds for spin $`s`$ on $`C`$. Coupling the two spin representations gives one copy of each spin from $`|J-s|`$ to $`J+s`$ in unit steps by the Clebsch–Gordan rule. Hence Schur’s lemma makes $`S_j`$ scalar on each allowed joint sector of spins $`(J,s,j)`$ on $`(A,C,AC)`$. The dimension of this sector is

```math
(2j+1)g_N(J)g_m(s).
```

**Trace in one sector.** Since $`S_j`$ already has total spin $`j`$, it is enough to trace against $`P_J^A\otimes P_s^C`$. The singlets give

```math
\mathrm{Tr}_C[(P_s^C\otimes I_{A_i})Q_i]=2^{-m}P_s^{A_i}.
```

Indeed, contraction with normalized Bell pairs gives the transpose divided by $`2^m`$. The spin projector is real in the computational basis, since it is a spectral projector of total spin squared, a real linear combination of swaps and the identity. It also commutes with the collective rotation taking Bell pairs to singlets. Therefore the trace for a single tuple is

```math
\begin{aligned}
\mathrm{Tr}\big[(P_J^A\otimes P_s^C)(Q_i\otimes P_j^{A_{\bar i}})\big]
&= 2^{-m}\mathrm{Tr}\big[P_J^A(P_s^{A_i}\otimes P_j^{A_{\bar i}})\big]\\
&= 2^{-m}(2J+1)g_m(s)g_n(j).
\end{aligned}
```

The last equality couples the selected spin $`s`$ with the remaining spin $`j`$ to give $`J`$. This coupling is allowed by exactly the same triangle and parity conditions as the original sector. Multiplying by $`L`$ and dividing by the sector dimension gives the eigenvalue

```math
\lambda_{J,s,j}=\frac{L}{2^m}
\frac{g_n(j)}{2j+1}\frac{2J+1}{g_N(J)} .
```

**Largest eigenvalue.** The binomial formula shows that $`g_N(J)/(2J+1)`$ decreases with $`J`$. We have $`J\le j+s\le j+m/2`$. Equality is attainable with $`s=m/2`$ and $`J=j+m/2=N/2-\ell`$. For $`j=n/2-\ell`$ this gives

```math
\|S_j\|_\infty
=\frac{L}{2^m}
\frac{\binom{n+1}{\ell}/(n+1)}{\binom{N+1}{\ell}/(N+1)}
=\frac{(N-\ell+1)!}{2^m(n-\ell+1)!}
=\frac{1}{t_j}.
```

This proves $`M_{\mathrm{fail}}\ge 0`$ and completes the POVM construction.

## Conditional output and success probability

First consider the Bell pairs before the channels act. Contraction on one selected pair obeys

```math
(\langle\Phi|_{CA}\otimes I_{RE})(|\psi\rangle_{RC}\otimes|\Phi\rangle_{AE})
=\tfrac12|\psi\rangle_{RE},
```

where $`C`$ in this identity is a single qubit. Applying the identity to all $`m`$ pairs and extending by linearity gives the subnormalized state $`4^{-m}\rho_{R E_i}`$. The unused halves on $`A_{\bar i}`$ are maximally mixed, so their effect supplies a further factor $`2^{-n}\mathrm{Tr}\,\Theta_{\bar i}`$ after discarding the unused partners.

The separate applications of $`\mathcal E`$ on the $`E`$ halves commute with the measurement on $`CA`$, and trace preservation allows the unused outputs to be discarded. This argument computes the action on the supplied Choi copies without requiring access to the channel. For each successful tuple the subnormalized output in tuple order is exactly

```math
\sigma_{R D_i}^{(i)}
=q\,(\mathrm{id}_R\otimes\mathcal E^{\otimes m})(\rho_{RC}),
\qquad
q=\frac{\mathrm{Tr}\,\Theta_{\bar i}}{2^{N+m}}.
```

Thus the tuple tells us which outputs to retain and in what order. No channel-dependent correction is needed. Every tuple has the same probability $`q`$. Using $`\mathrm{Tr}\,P_j^{A_{\bar i}}=(2j+1)g_n(j)`$ yields

```math
\begin{aligned}
p_{N,m}=Lq
&=\frac{N!}{n!\,2^{N+m}}\sum_j t_j(2j+1)g_n(j)\\
&=\frac{1}{2^N(N+1)}
\sum_{\ell=0}^{\lfloor n/2\rfloor}(n-2\ell+1)^2\binom{N+1}{\ell}.
\end{aligned}
```

In particular $`p_{N,N}=1/[2^N(N+1)]`$. At $`N=m=1`$ the single success effect is the Bell projector and has probability $`1/4`$.

## Scoring every batch

Let $`F`$ be the success flag. On success measure a bounded observable $`O`$ on the reference and ordered outputs, obtaining $`X\in[-1,1]`$. Here bounded means Hermitian with operator norm at most one. The conditional mean is

```math
\mathbb E[X\mid F=1,\mathcal E]
=f(\mathcal E)
=\mathrm{Tr}[O(\mathrm{id}_R\otimes\mathcal E^{\otimes m})(\rho_{RC})].
```

Score every failure as zero. Since $`\Pr(F=1\mid\mathcal E)=p_{N,m}`$, the score and its first two moments satisfy

```math
Z=\begin{cases}
X/p_{N,m} & F=1,\\
0 & F=0,
\end{cases}
```

```math
\begin{aligned}
\mathbb E[Z\mid\mathcal E]&=f(\mathcal E),\\
\mathbb E[Z^2\mid\mathcal E]&=\frac{\mathbb E[X^2\mid F=1,\mathcal E]}{p_{N,m}}\le \frac{1}{p_{N,m}}.
\end{aligned}
```

Averaging over the common channel draw in each batch gives $`\mathbb E[Z]=\mathbb E_{\mathcal E}[f(\mathcal E)]`$ and $`\mathrm{Var}(Z)\le 1/p_{N,m}`$. Each attempt consumes the input and all $`N`$ Choi copies, even when it fails.

## Random-walk form

Let $`W_{N+1}`$ be the sum of $`N+1`$ independent uniform signs and write $`x_+=\max(x,0)`$. Then

```math
p_{N,m}=\frac{\mathbb E[(|W_{N+1}|-m)_+^2]}{N+1}.
```

Indeed, $`\ell`$ negative signs give $`W_{N+1}=N+1-2\ell`$ with probability $`2^{-(N+1)}\binom{N+1}{\ell}`$. The positive tail $`W_{N+1}>m`$ consists precisely of $`0\le\ell\le\lfloor n/2\rfloor`$. Doubling its contribution by reflection gives the displayed sum for $`p_{N,m}`$. See [Batch cost](cost.md) for the resulting resource bounds.
