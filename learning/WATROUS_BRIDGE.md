# From a Choi operator to a prediction about a device

[Thirty milestones](MILESTONES.md) · [Scientific account](../science/README.md)

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). Section and theorem numbers follow the [author's manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The book supplies the quantum information tools. The archive model and the rate calculation are developed here.

## A channel on the shelf

Read Sections 2.1 and 2.2.2, especially Eq. (2.64). There the Choi operator for a qubit channel has trace two and places the output first. To get our stored state, swap the registers and divide by two. The resulting expression is

```math
J_{\mathcal E}=\frac12\sum_{a,b=0}^1
|a\rangle\langle b|\otimes\mathcal E(|a\rangle\langle b|).
```

Take the partial trace over the output. The trace of each image is one for equal indices and zero for unequal indices, giving the maximally mixed state. This simple calculation explains why the untouched halves alone cannot reveal the channel. They can still guide which other halves to retain.

Now compare an archive built from a single unknown setting with one built from many settings. Averaging a conditional product preserves correlations. Multiplying its individual averages generally erases them. Work through the [two-use experiment](../science/model.md) before considering large batches.

## A measurement with a failure outcome

Section 2.3 describes measurements by their positive effects. For one selected port, contraction against a normalized Bell vector contributes amplitude one half. Squaring gives probability one quarter. At two ports, using both assignments would appear to double the probability of a specified pairing from one in 16 to one in eight.

To check that reasoning, write the two normalized pairing vectors in the same qubit order. Each has four nonzero amplitudes of one half. Only the all-zero and all-one strings occur in both, so their inner product is one half. The sum of their projectors has nonzero eigenvalues three halves and one half, as follows from their two-by-two Gram matrix. Scaling the effects by two thirds leaves a positive failure effect. Total success is now one in twelve.

The [general proof](../science/teleportation.md) uses the same principle. Section 7.1.2 introduces the algebra of permutation-invariant operators. For the extra angular momentum step, view the spin labels as block addresses. A singlet contributes zero spin, so only the unused qubits contribute to the total. The proof couples two spin spaces, evaluates the trace in each block and finds which block sets the scale. It states the needed spin rules explicitly.

## A bound for every receiver

For a lower bound, first forget the proposed measurement. In Section 3.1.1, Theorem 3.4 gives the optimal binary decision probability. Using the half trace distance $`D`$, equal priors give $`(1+D)/2`$. Estimating means of opposite signs with success at least two thirds therefore requires $`D\ge1/3`$ when the allowed error is smaller than each mean's magnitude.

Section 3.2 uses the unsquared fidelity $`F`$. Theorem 3.33 bounds $`D`$ by $`\sqrt{1-F^2}`$. The exponent in a repeated test is easy to miscount. With three independent batches the fidelity is $`F^3`$ and the upper bound on **squared** distance is $`1-F^6`$. The power of three applies after averaging one whole batch over its hidden setting.

In the [phase test](../science/converse.md), a block carries only two coherent directions. At two programs and two requested uses, the weights are one quarter, one half and one quarter. The middle count stands alone. The extremes form one pair. With alternating bias $`\delta`$, the root fidelity is

```math
F=\tfrac12+\tfrac12\sqrt{1-\delta^2}.
```

The quadratic dependence of the deficit on small bias explains the accuracy cost. For larger sizes the small mass of one direction also matters.

## Bringing the two arguments together

The two uses of binomial probabilities have different origins. In the phase test they count excitation strings. In the port measurement they appear in spin multiplicities. Follow the [uniform estimate](../science/cost.md) to see how each selects the same exponential rate. The remaining polynomial gap is exactly where the two arguments stop agreeing.
