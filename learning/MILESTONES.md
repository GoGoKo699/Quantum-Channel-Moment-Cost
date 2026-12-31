# Thirty milestones for channel moments

[Bridge to Watrous](WATROUS_BRIDGE.md) · [Science guide](../science/README.md)

The first eleven milestones bring the statistical and measurement tools together. The next nineteen build two independent arguments and ask where their costs meet. Each entry names the earlier ideas it uses and points to a section of Watrous for background alongside the project argument. The rate estimates and the spin calculation are developed in the project files.

## Background and preliminaries

### M01 · What does a calibration example encode?

Trace one half of a Bell pair to see why a normalized Choi state retains the action on off-diagonal inputs.

Start here · Watrous §2.2.2 · [Experiment](../science/model.md)

### M02 · Which half has seen the device?

Follow the untouched half through the measurement. Keeping it separate from the output explains why the channel can be moved past that measurement.

Uses M01 · Watrous §2.2.2 · [Port measurement](../science/teleportation.md)

### M03 · Why keep a reference system?

Use a Bell input to distinguish a correct reduced output from a correct joint state. This fixes the strength of the success guarantee.

Uses M01 · Watrous §2.1 · [Experiment](../science/model.md)

### M04 · What makes a list of effects measurable?

Check positivity and total weight at most the identity. The complement supplies a genuine failure outcome even when success effects overlap.

Uses M02 · Watrous §2.3 · [Port measurement](../science/teleportation.md)

### M05 · What is the cost of a rare success?

Compute the second moment of a zero-on-failure score. Conditioning changes the size of successful scores and how often they occur.

Uses M04 · Watrous §2.3 · [Port measurement](../science/teleportation.md)

### M06 · How does a hidden setting enter a density matrix?

Average the whole conditional batch before taking independent tensor powers. Reversing these operations removes information about the common setting.

Uses M01, M03 · Watrous §2.1 · [Experiment](../science/model.md)

### M07 · How can a mean estimate decide between laws?

Put the hypotheses on opposite sides of zero. A successful sign decision forces a lower bound on trace distance by binary discrimination.

Uses M06 · Watrous §3.1.1 · [Phase test](../science/converse.md)

### M08 · Why use root fidelity?

Relate discrimination to a quantity that multiplies across independent batches and adds across common orthogonal blocks.

Uses M07 · Watrous §3.2 · [Phase test](../science/converse.md)

### M09 · What records a collective phase?

Group strings by excitation count. A phase on a ket becomes a difference of two counts in a matrix element.

Uses M01, M06 · Watrous §2.1 · [Phase test](../science/converse.md)

### M10 · What does permutation symmetry remove?

Count magnetic weights and subtract adjacent counts to find the number of copies of each spin. Permuting ports preserves the spin labels.

Uses M02, M04 · Watrous §7.1.2 · [Port measurement](../science/teleportation.md)

### M11 · How do the two cost arguments fit together?

Distinguish reproducing a conditional quantum output from estimating one average. The first gives a strategy, while the sign test constrains every estimator.

Uses M05, M07, M08, M09, M10 · Watrous §2.3 and 3.1 · [Experiment](../science/model.md)

## Narrative and innovation

### M12 · What goes wrong when batches are pooled?

Compare common and independent phase flips on one Bell pair. A one-copy description can miss a perfectly preserved two-body signal.

Uses M11 · Watrous §2.2 · [Experiment](../science/model.md)

### M13 · How can a small phase encode a high frequency?

Compute the phase difference between the two GHZ branches. The requested number of uses selects the harmonic the archive must resolve.

Uses M09, M12 · Watrous §2.1 · [Phase test](../science/converse.md)

### M14 · Why interlace two phase grids?

Place alternating probability biases at the extrema of the harmonic. This fixes a target difference while cancelling lower frequencies.

Uses M07, M13 · Watrous §3.1.1 · [Phase test](../science/converse.md)

### M15 · When is prediction impossible?

Bound all charge differences by the batch size. Compare the two averages before considering any particular measurement.

Uses M14 · Watrous §2.1 and 3.1 · [Phase test](../science/converse.md)

### M16 · Why is each informative block only two dimensional?

Split counts by residue, then by even and odd quotient. Within one parity all amplitudes add coherently.

Uses M09, M14 · Watrous §3.2 · [Phase test](../science/converse.md)

### M17 · Which part of a block reveals the bias?

Derive root fidelity from the trace and determinant of a two-dimensional product. The smaller parity weight controls the deficit.

Uses M08, M16 · Watrous §3.2 · [Phase test](../science/converse.md)

### M18 · Where does the exponential penalty enter?

Place a central interval of one residue period around the binomial mean. One parity must be outside, so a tail bound controls the deficit.

Uses M17 · Watrous §3.2 · [Phase test](../science/converse.md)

### M19 · Can measuring across all batches bypass that tail?

Apply fidelity multiplicativity before optimizing any receiver. Track the squared bias to recover the inverse-square accuracy cost.

Uses M07, M08, M18 · Watrous §3.1 and 3.2 · [Phase test](../science/converse.md)

### M20 · How does an ordered port choice transmit the input?

Contract the selected normalized Bell factors. Restore tuple order and trace the remaining ports to preserve correlations with the reference.

Uses M02, M03, M04 · Watrous §2.2 and 2.3 · [Port measurement](../science/teleportation.md)

### M21 · Why can trying every assignment overcount?

At two ports compare the two Bell pairings. Their overlap makes the sum too large until both are rescaled.

Uses M04, M20 · Watrous §2.3 · [Two-port example](../science/README.md)

### M22 · Which sectors can compete for probability?

Rotate the Bell factors into singlets. Joint spin equals unused spin, separating the normalization constraints.

Uses M10, M21 · Watrous §7.1.2 · [Port measurement](../science/teleportation.md)

### M23 · How is the largest eigenvalue found?

Average over port and input permutations, take one sector trace and divide by its dimension. The highest allowed port spin sets the weight.

Uses M10, M22 · Watrous §7.1.2 · [Port measurement](../science/teleportation.md)

### M24 · Why are the successful settings representative?

Use trace preservation and maximal mixing of the untouched halves to show the success probability is independent of the channel and input.

Uses M05, M20, M23 · Watrous §2.2 and 2.3 · [Port measurement](../science/teleportation.md)

### M25 · Why does a random walk appear?

Rewrite the spin sum as a squared excess of a symmetric walk. The count of negative steps explains the extra step and the parity rule.

Uses M23, M24 · Watrous §7.1 · [Port measurement](../science/teleportation.md)

### M26 · How much probability lies just past the threshold?

Retain a short interval of walk endpoints. Balance its length, the squared excess and the local binomial probability to recover the exponential rate.

Uses M18, M25 · Watrous §3.2 · [Cost analysis](../science/cost.md)

### M27 · What happens at the last lattice point?

Control the half-step entropy loss separately. At equal sizes only one term remains, giving the explicit finite upper bound.

Uses M26 · Watrous §3.2 · [Cost analysis](../science/cost.md)

### M28 · When can different batches be combined?

Pool a fixed channel until the walk has enough width. Separate uncertainty in the input from uncertainty in the phase to prove the two stationary lower bounds.

Uses M12, M19, M25 · Watrous §3.1 and 3.2 · [Cost analysis](../science/cost.md)

### M29 · How does the leading rate change with the request size?

Distinguish the square-root window, the small-fraction expansion and the extensive regime. Check where polynomial factors can still matter.

Uses M19, M26, M27 · Watrous §3.2 · [Cost analysis](../science/cost.md)

### M30 · What is the operational separation?

Connect the hidden moment, phase test and scored teleportation protocol. Explain why a shared setting permits pooling and why the theorem leaves gate costs and precise prefactors open.

Uses M15, M24, M28, M29 · Watrous §2.2, 2.3 and 3.2 · [Experiment](../science/model.md)

## A device with finitely many hidden settings

How can two devices agree through moment 2r−2 but disagree at the next use? Try splitting a finite difference by sign.

[Starting result](../science/model.md) · [Solution](../science/finite-mixtures.md) · [Finite example](../verification/check_finite_mixtures.py)
