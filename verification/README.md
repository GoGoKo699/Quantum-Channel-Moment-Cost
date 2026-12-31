# Reproducing the finite checks

Use Python 3.10 or later and NumPy. In an environment without NumPy, run `python3 -m pip install numpy`. From the repository root run

```sh
python3 verification/check.py
```

The script uses deterministic small matrices and integer path counts. It writes no files. A failed comparison raises an exception.

| Check | Expected result |
|---|---|
| [Ordered port measurement](../science/teleportation.md) | 84 success effects across all ten size pairs through four ports. Each sum has largest eigenvalue one. |
| [Interlaced phase laws](../science/converse.md) | 1,740 pairs of states through 24 copies, including impossible requests up to two above each batch size. |
| [Walk identity and bounds](../science/cost.md) | 8,256 integer pairs through 128 copies. The success probabilities agree exactly with the path-count fractions. |

For the port check, Pauli matrices build the unused-port total spin operator. Direct basis indexing then builds the effects. The test compares their sum with the identity bound and every branch with its expected output on a maximally entangled input after a complex unitary. The success probabilities in order for four ports are 9/20, 7/40, 1/20 and 1/80.

For the phase check, the program vectors are summed on the actual phase grids. Singular values of the product of the square roots test the formula from even and odd charge masses. The absolute tolerance is 5 times 10 to the power −9 to allow for roundoff near zero eigenvalues. The path check uses rational arithmetic for the identity and floating point for the inequalities.

The last line should read `All finite checks passed.` These tests probe normalization, ordering, coherence and boundary cases. The all-size spin decomposition, statistical lower bound and uniform asymptotics require the written proofs.

## Finite mixtures

[Proof](../science/finite-mixtures.md) · [Script](check_finite_mixtures.py)

Exact arithmetic checks equality below the threshold and separation at the threshold. This tests the replacement-channel witnesses, without simulating a tomography protocol.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_finite_mixtures.py
```

Expected output follows.

```text
Finite differences for one through five hidden settings passed
```
