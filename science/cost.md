# How many batches are needed?

[Model](model.md) · [Phase test](converse.md) · [Measurement](teleportation.md)

Success has the same probability for every channel draw. This makes the successfully retrieved states representative of the original ensemble.

## From heralding to estimation

Let $`p=p_{N,m}`$ be the [success probability](teleportation.md). In each independent batch score the bounded outcome divided by $`p`$ on success and zero otherwise. Conditional on the draw, this score has the right mean and second moment at most $`1/p`$. These statements survive averaging over the channel law. Chebyshev's inequality for the average of independent scores gives

```math
B_*\le \left\lceil\frac{3}{p\,\varepsilon^2}\right\rceil .
```

Bounding the score only by its largest magnitude would put a second inverse power of the success probability into the sample bound. The rare occurrence of the large scores removes that extra power.

## A uniform estimate for the success probability

Write $`a=m/N`$, $`x=m^2/N`$ and $`u=(N-m)/2`$. We show that for an absolute $`c>0`$,

```math
p\ge c(1+x)^{-3/2}\exp[-N I(a)] .
```

Constants below are independent of both integers. In the exact sum for $`p`$, replace $`\binom{N+1}{k}`$ by its lower bound $`\binom Nk`$. With $`b_k=2^{-N}\binom Nk`$ this gives

```math
p\ge\frac{1}{N+1}
\sum_{k=0}^{\lfloor u\rfloor}(2u-2k+1)^2 b_k .
```

For $`0\le k\le N/2`$ we use the local estimate

```math
 b_k \ge \frac{c_1}{\sqrt{k+1}}
 \exp[-N I(1-2k/N)].
```

Indeed, the two-sided Stirling bounds by constant multiples of $`\sqrt r(r/e)^r`$ for positive integer factorials give the exponential term times a factor bounded below by a constant times $`\sqrt{N/[k(N-k)]}`$. At zero use $`b_0=2^{-N}`$ directly. Equivalently, put $`h(v)=-v\ln v-(1-v)\ln(1-v)`$. The exponent is $`Nh(k/N)-N\ln2`$.

### When at most half the programs are requested

Take $`m\le N/2`$ and put $`w=N/(\sqrt N+m)`$. For all sufficiently large $`N`$ one has $`w\ge1`$ and $`2w\le N/8`$. Keep the integer indices with $`w\le u-k\le 2w`$. There are at least $`w/2`$ of them. Each has $`k\ge N/8`$, and the squared factor is at least $`4w^2`$.

For these indices $`a\le 1-2k/N\le a+4w/N\le3/4`$. Since $`I'(z)=\tfrac12\ln((1+z)/(1-z))`$ is bounded by an absolute multiple of $`z`$ on this interval,

```math
N\big[I(1-2k/N)-I(a)\big]
\le C\left(\frac{mw}{N}+\frac{w^2}{N}\right)\le 2C .
```

Thus the sum is at least a constant times

```math
\frac{w^3}{N^{3/2}} e^{-NI(a)}
=(1+\sqrt x)^{-3}e^{-NI(a)} .
```

Use $`(1+\sqrt x)^2\le2(1+x)`$. The finitely many smaller sizes are covered by decreasing the positive constant, since the term at zero always contributes.

### When more than half are requested

For $`m>N/2`$ take just $`k=\lfloor u\rfloor`$. Rounding by half a lattice step matters near the endpoint. If $`u=k`$, the local estimate immediately gives $`b_k\ge c_2 N^{-1/2}e^{-NI(a)}`$. Otherwise $`u=k+1/2`$ and

```math
\begin{aligned}
N[h(u/N)-h(k/N)]
&=\int_k^u \ln\frac{N-v}{v}\,dv\\
&\le \tfrac12\ln(N/u)+\int_k^u\ln(u/v)\,dv\\
&\le \tfrac12\ln(N/u)+\tfrac12 .
\end{aligned}
```

The last integral equals $`u-k-k\ln(u/k)`$, with its limit at zero. Since $`u/(k+1)\ge1/2`$, the local estimate gives the same bound on $`b_k`$. The squared factor is at least one, so $`p\ge c_3 N^{-3/2}e^{-NI(a)}`$. Here $`x>N/4`$, completing the uniform estimate.

At $`m=N`$, use the exact single term instead. Together with the [lower bound](converse.md) this gives

```math
\frac{2^N}{576\,\varepsilon^2}\le B_*
\le \left\lceil\frac{3(N+1)2^N}{\varepsilon^2}\right\rceil .
```

## One persistent channel

When every draw equals a fixed channel, any group of $`g`$ batches supplies $`gN`$ independent programs for that same map. Keep one input per group. The random-walk identity in the [measurement proof](teleportation.md) and the triangle inequality in mean square imply, for $`L\ge m`$,

```math
\sqrt{p_{L,m}}
=\frac{\|(|W_{L+1}|-m)_+\|_2}{\sqrt{L+1}}
\ge 1-\frac{m}{\sqrt{L+1}} .
```

Indeed, clipping the absolute walk by subtracting $`m`$ and taking the positive part changes it by at most $`m`$. The walk has second moment $`L+1`$. Take $`g=\lceil4m^2/N\rceil`$. Success is at least one quarter, so $`\lceil12/\varepsilon^2\rceil`$ independent groups suffice.

Two tests give the converse. In each case target means $`\pm2\varepsilon`$ force trace distance at least $`1/3`$ between the full data states by the same sign argument as in the [phase test](converse.md).

1. **Input cost.** Fix the identity channel. Let the first input qubit be diagonal with probability $`1/2\pm\varepsilon`$ of zero, with all other registers fixed. Take Pauli Z on that qubit as observable. The single-copy root fidelity between the two inputs is $`\sqrt{1-4\varepsilon^2}`$, so squared trace distance after $`B`$ batches is at most $`4B\varepsilon^2`$.
2. **Program cost.** Use the same GHZ input and coherence observable as in the phase test. Put $`\alpha=\arcsin(2\varepsilon)`$ and take the two fixed phases $`(\pi/2\pm\alpha)/m`$. The program kets have overlap magnitude $`\cos(\alpha/m)`$. The squared trace distance is $`1-\cos^{2NB}(\alpha/m)\le NB\alpha^2/m^2`$. Use $`\alpha\le\pi\varepsilon`$.

Taking the larger lower bound proves the fixed-channel law. The input term uses the promise of one unknown input specimen per batch. The program term holds even for a known input.

## Reading the rate

Combining the two general bounds yields

```math
\ln(\varepsilon^2 B_*)=N I(m/N)+O(\ln(2+x)).
```

For $`m=O(\sqrt N)`$ the cost is of order $`\varepsilon^{-2}`$, with constants depending on the bound on $`m/\sqrt N`$. Above this scale, $`I(a)\ge a^2/2`$ by integration of the derivative, so the logarithmic remainder is negligible relative to the exponent as $`x\to\infty`$. If also $`m/N\to0`$, Taylor expansion gives the leading exponent $`m^2/(2N)`$. At a fixed positive fraction of the batch the full rate function is needed. The case $`m=N`$ sets the leading exponent to $`N\ln2`$.
