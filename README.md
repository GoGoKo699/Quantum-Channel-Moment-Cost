# Quantum channel moment cost

**How many stored examples let us predict what a fluctuating device does to an entangled input?**

A laboratory stores $`N`$ normalized Choi states each time it calibrates a qubit device. Within a batch they all describe the same channel. The goal is to predict one bounded observable after $`m`$ parallel uses of that setting, averaged over settings. The laboratory knows the batch boundaries and receives one copy of the input per batch. It may measure the entire archive jointly.

At $`m=N`$, changing the channel between batches can turn a linear cost into an exponential one.

| Channel behavior | Batches needed at fixed accuracy |
|---|---|
| One unknown channel throughout | Order $`N`$ |
| Fresh, unlabelled draw each batch | Between constant multiples of $`2^N`$ and $`(N+1)2^N`$ |

The bounds are worst case. Two uses illustrate the issue. A random choice between identity and a phase flip destroys coherence in the average one-qubit channel. Applying the same choice to both halves of a Bell pair preserves their coherence. Pooling across different settings can therefore predict the wrong experiment.

## Where the transition occurs

For fresh independent draws, let $`B_*`$ count batches for additive error $`0\lt\varepsilon\le1/4`$ and success probability at least two thirds. For $`1\le m\le N`$ the minimax law is

```math
\begin{aligned}
\ln(\varepsilon^2 B_*)&=N I(m/N)+O(\ln(2+m^2/N)),\\
I(a)&=\tfrac12[(1+a)\ln(1+a)+(1-a)\ln(1-a)] .
\end{aligned}
```

Use $`0\ln 0=0`$. At fixed accuracy, a bounded number of batches works up to order $`\sqrt N`$ uses. Above that scale the rate gives the leading logarithm. For $`m>N`$, even unlimited batches cannot determine the answer in general. A fixed device instead needs $`\Theta(\varepsilon^{-2}\max\{1,m^2/N\})`$ batches for all positive $`m,N`$.

## How the bounds meet

- **Lower bound.** [Two distributions of phase gates](science/converse.md) give different GHZ signals. The archive distinguishes them only through coherence between rare excitation counts. This limits even collective measurements across batches.
- **Upper bound.** [Simultaneous teleportation](science/teleportation.md) selects ordered output ports on success. Score failures as zero and rescale successes. Their probability is independent of the setting, so the estimate is unbiased for every qubit channel law.
- **Comparison.** [A binomial estimate](science/cost.md) puts the two costs on the same exponential scale. The best polynomial factor remains open. The result counts copies and includes failed trials. Implementing large collective measurements efficiently is a separate problem.

Start with the [experiment and theorem](science/model.md) or the [proof guide](science/README.md). See [related work](references/RELATED_WORK.md) and the [bibliography](references/references.bib) for the earlier teleportation and channel programming results.

## Learn and reproduce

The [bridge to John Watrous's *The Theory of Quantum Information*](learning/WATROUS_BRIDGE.md) translates the Choi and fidelity conventions. The [30 milestones](learning/MILESTONES.md) connect those tools to the two proofs. The [reading guide](llms.txt) maps questions to files.

Run the [finite checks](verification/README.md) with Python 3.10 or later and NumPy.

```bash
python3 verification/check.py
```

## A device with finitely many hidden settings

For a law on at most r qubit channels, 2r−1 Choi examples per draw suffice for all prediction lengths at polynomial batch cost with no separation promise, while 2r−2 can leave even a fixed-length prediction unidentified.

[Proof and scope](science/finite-mixtures.md) · [Reproduce the calculation](verification/README.md#finite-mixtures)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
