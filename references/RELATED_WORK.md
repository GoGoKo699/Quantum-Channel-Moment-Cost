# What the comparison uses

[Theorem](../science/model.md) · [Proof guide](../science/README.md) · [Bibliography](references.bib)

## Channel programs and channel moments

[Jing, Guo, Yao and Wang](https://arxiv.org/abs/2609.01419) use identical normalized Choi programs to reconstruct output statistics by sampling physical channels with signed weights. Their Table I and Eq. (1) concern a single target channel and a uniform reconstruction criterion. The excess signed weight falls inversely with program count at fixed dimension. Splitting the programs among several uses is a natural benchmark. It does not supply a lower bound on the statistical cost of one observable with joint measurements across independent draws.

[Duschenes et al.](https://arxiv.org/abs/2511.12700) study moment operators of channel ensembles and comparisons between ensembles. The functional here contracts one such moment with an input and observable. We ask for the number of independent groups of program states sufficient to estimate this contraction. The same draw supplies all programs in one group.

The sampling issue resembles [learning a population of coin biases](https://arxiv.org/abs/1902.04553). There, each subject provides repeated classical trials at one latent parameter, and the target is a distribution in Wasserstein distance. Here the records can carry quantum coherence across weights and the receiver can measure different groups jointly.

## Teleportation

The main construction uses multiport teleportation. [Kopszak et al.](https://arxiv.org/abs/2008.00856) give the qubit success probability in Eq. (14) and its square-root transition in Eq. (15). [Studziński et al.](https://arxiv.org/abs/2008.00984) develop the representation-theoretic analysis for maximally entangled ports. Their Section III states a restriction to at most half the ports. We give a [direct verification](../science/teleportation.md) of a measurement with the stated probability for every requested size through all the ports. [Mozrzymas, Studziński and Kopszak](https://arxiv.org/abs/2011.09256) distinguish the fixed resource in Theorem 2 from an optimized entangled resource in Theorem 3. Substituting the latter would change what gets prepared before the channel acts.

The measurement gives an upper bound. Its heralding probability alone cannot limit a statistical estimator, which need never output a quantum state. The [lower bound](../science/converse.md) compares entire averaged states of the archive under two laws. It applies to biased estimators as well. The charge-difference decomposition follows the general perspective of [Marvian and Spekkens](https://arxiv.org/abs/1312.0680). The interlaced priors, fidelity calculation and uniform comparison with the teleportation tail are the steps that identify the sample exponent here.

## Nearby access models

- [Quantum Multicopy Teleportation](https://github.com/GoGoKo699/Quantum-Multicopy-Teleportation/blob/873718a2d4d01aba1af6f952b7d9110b142bd686/science/construction.md) supplies repeated copies of a pure input and retains unused resources. Here the input may be entangled across the requested uses and with a reference.
- [Coherent Block Process Tomography](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/e7a7c2ce6d1ec8e87713b142119cd0acdd578510/science/README.md) learns a persistent channel in diamond norm using chosen parallel inputs with only classical records between blocks. Our receiver has a fixed supply of states and can retain all of them.
- [Collective Quantum Programming](https://github.com/GoGoKo699/Collective-Quantum-Programming/blob/eb4df5561b532bfcfbdb70adc715b0b9130fe393/science/converse.md) uses an entangled input to accumulate a phase in a batch of reflections. Here a single pair of fixed phases explains the stationary cost. The random-setting converse needs two laws whose lower Fourier modes agree.

These comparisons specify inherited results and differences in the interfaces. They do not establish a comprehensive priority claim.
