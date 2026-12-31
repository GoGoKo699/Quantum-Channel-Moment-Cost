# Predicting a joint experiment from grouped examples

An archive keeps several examples of each setting. A future experiment would apply that same setting to every input qubit. One number matters here, the expected value of a specified measurement. The two proofs approach that number from opposite directions.

| Question | Argument |
|---|---|
| What information survives a change of settings? | [Model and minimax theorem](model.md) |
| Which settings are hardest to tell apart? | [Two grids of phases and a fidelity bound](converse.md) |
| How can the archive reproduce an entangled experiment? | [Ordered ports, spin sectors and the success flag](teleportation.md) |
| How close are the costs, and when does pooling work? | [Uniform estimate and fixed-device comparison](cost.md) |

## A small example

Take two stored examples and two requested uses. The phase test puts total weight one half in charge one. That part is insensitive to the sign of the prior bias. The remaining half sits in charges zero and two. Only the cross term between them changes sign.

On the constructive side there are two possible orders for the two ports. The selected Bell effects overlap. Their sum before rescaling has largest eigenvalue three halves. Multiplying both effects by two thirds makes the remaining failure effect positive. Each successful order then has probability one in 24, for total success one in 12. Score twelve times the measured value on success and zero otherwise. For outcomes of magnitude one the second moment is twelve, even though the largest squared score is 144.

This gap between a peak score and an average cost matters at large sizes. The phase test and the heralded measurement use different mathematical objects, but the binomial tails in both have the same rate. The comparison gives a worst-case statistical law without requiring that teleportation itself be the optimal estimator.

[Reproduce the calculations](../verification/README.md) · [Attribution](../references/RELATED_WORK.md) · [Learning route](../learning/MILESTONES.md)

## A device with finitely many hidden settings

For a law on at most r qubit channels, 2r−1 Choi examples per draw suffice for all prediction lengths at polynomial batch cost with no separation promise, while 2r−2 can leave even a fixed-length prediction unidentified. [Proof](finite-mixtures.md) · [Calculation](../verification/check_finite_mixtures.py)
