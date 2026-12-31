# What the archive contains

[Science guide](README.md) · [Lower bound](converse.md) · [Measurement](teleportation.md) · [Cost](cost.md)

A device stays in one setting long enough to prepare a batch of test states. The laboratory knows which states belong together. No record names the setting. Can it predict how the device would have acted on an entangled input during one such interval?

## Two uses already distinguish the questions

Suppose the device either does nothing or applies the Pauli Z gate, each with probability one half. Averaging one use completely removes computational-basis coherence. Yet two uses in the **same** setting preserve the Bell state $`(|00\rangle+|11\rangle)/\sqrt2`$ exactly. The expectation of $`X\otimes X`$ is one. Two independent settings give expectation zero.

This example distinguishes the mean of a tensor power from a tensor power of the mean. Replacing every batch by its one-copy marginal erases the distinction.

## Statistical experiment

Let $`N,m`$ be positive integers. An unknown probability law $`\mu`$ on completely positive trace-preserving qubit maps supplies one independent draw $`\mathcal E`$ per batch. Each batch contains

- $`N`$ copies of the normalized Choi state $`J_{\mathcal E}=(\mathrm{id}\otimes\mathcal E)(\Phi)`$, where $`\Phi`$ is the projector onto the normalized two-qubit Bell vector. Both qubits of each copy are accessible.
- One copy of an unknown, fixed state $`\rho_{RC}`$, independent of all channel draws. The register $`C`$ has $`m`$ qubits. The reference $`R`$ is arbitrary and finite, possibly trivial.

Conditional on a draw the programs are independent. After averaging, the state for $`B`$ batches, up to register order, is

```math
\left(\rho_{RC}\otimes
\int J_{\mathcal E}^{\otimes N}\,d\mu(\mathcal E)\right)^{\otimes B}.
```

The reader knows a Hermitian observable $`O`$ of operator norm at most one on the reference and the ordered output qubits. The target is the real number

```math
T=\int \mathrm{Tr}\left[
O\,(\mathrm{id}_R\otimes\mathcal E^{\otimes m})(\rho_{RC})
\right]\,d\mu(\mathcal E).
```

The estimator may make any joint measurement on all supplied systems and use arbitrary classical processing. It receives no live calls, inverses, state preparation circuits or setting labels. It need only estimate this one scalar. The measurement may depend on the known observable and dimensions. A free choice of training inputs would change the question because one could directly send the test state through the device when enough calls are available.

## Minimax theorem

Let $`B_*`$ be the smallest deterministic batch budget for which the estimate differs from $`T`$ by at most $`\varepsilon`$ with probability at least $`2/3`$, uniformly in the channel law, input, reference and observable. Set $`0\lt\varepsilon\le1/4`$. Write $`B_{\mathrm{fix}}`$ for the corresponding budget when the law is promised to be a point mass at an unknown channel. Use natural logarithms and $`0\ln 0=0`$. Define

```math
x=m^2/N,\qquad I(a)=
\tfrac12\big[(1+a)\ln(1+a)+(1-a)\ln(1-a)\big],
\qquad 0\le a\le1.
```

For $`1\le m\le N`$ there is an absolute constant $`C_0`$ such that

```math
\frac{e^{N I(m/N)}}{576\,\varepsilon^2}
\le B_*
\le \frac{C_0}{\varepsilon^2}(1+x)^{3/2} e^{N I(m/N)} .
```

For $`m>N`$, estimation under arbitrary laws is impossible at the stated accuracy. For all positive $`m,N`$ the fixed-channel budget satisfies

```math
B_{\mathrm{fix}}=\Theta\!\left(\varepsilon^{-2}\max\{1,x\}\right).
```

The [converse](converse.md) exhibits two phase laws. The [construction](teleportation.md) handles every qubit channel, including nonunital noise. The [cost analysis](cost.md) compares the two bounds uniformly, proves the stationary statement and gives a sharper finite upper bound at equality.

## Accounting

Every failed batch counts. A budget $`B`$ buys $`NB`$ Choi states and $`B`$ input copies. Unused systems may be discarded. Joint measurements, memory between batches, ancillas and known operations are unrestricted. The bounds count samples. They imply no gate complexity guarantee. In particular, the constructive measurement has many ordered outcomes.

The independence assumption is across setting draws. Smooth time drift, labels identifying previous settings and correlations between successive draws would give different statistical experiments. The result leaves open the optimal polynomial factor when $`m/\sqrt N`$ diverges.

## A device with finitely many hidden settings

For a law on at most r qubit channels, 2r−1 Choi examples per draw suffice for all prediction lengths at polynomial batch cost with no separation promise, while 2r−2 can leave even a fixed-length prediction unidentified. See the [derivation and assumptions](finite-mixtures.md).
