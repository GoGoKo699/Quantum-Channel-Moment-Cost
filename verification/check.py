"""Finite checks for exact programmable retrieval. Run `python3 verification/check.py`.

Requires Python 3.10+ and NumPy. All examples are deterministic and use
normalized Bell vectors. Fidelity here means the unsquared root fidelity.
"""

import os

# Small matrices run faster without a thread pool per eigendecomposition.
for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"

from fractions import Fraction
from itertools import permutations
from math import comb, exp, factorial, log1p, perm, sqrt

import numpy as np


def close(actual, expected, label, atol=2e-12):
    np.testing.assert_allclose(
        actual, expected, atol=atol, rtol=0, equal_nan=False, err_msg=label
    )


def require(test, label):
    if not test:
        raise AssertionError(label)


def success(n, m):
    """Closed form for p_{N,m}, with n denoting N throughout."""
    numerator = sum(
        (n - m + 1 - 2 * k) ** 2 * comb(n + 1, k)
        for k in range((n - m) // 2 + 1)
    )
    return Fraction(numerator, (n + 1) * 2**n)


def tensor(factors):
    out = np.eye(1)
    for factor in factors:
        out = np.kron(out, factor)
    return out


def unused_ports(n, m):
    """Construct the residual operator by diagonalizing total spin squared."""
    r = n - m
    casimir = np.zeros((2**r, 2**r), complex)
    for sigma in (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
                  np.diag([1, -1])):
        spin = np.zeros_like(casimir)
        for site in range(r):
            factors = [np.eye(2)] * r
            factors[site] = sigma / 2
            spin += tensor(factors)
        casimir += spin @ spin
    eigenvalues, vectors = np.linalg.eigh(casimir)
    weights = []
    for eigenvalue in eigenvalues:
        k = round((r + 1 - sqrt(1 + 4 * eigenvalue)) / 2)
        j = r / 2 - k
        close(eigenvalue, j * (j + 1), f"spin eigenvalue for r={r}")
        weights.append(2**m * factorial(r - k + 1) / factorial(n - k + 1))
    return (vectors * weights) @ vectors.conj().T


def effect(n, ports, residual):
    """Matrix elements in the input-register, program-register basis.

    A Bell projector contributes 1/2 when the two bits match on both
    sides of the matrix element, and zero otherwise.
    """
    m = len(ports)
    d = 2 ** (n + m)
    compatible, unused = [], []
    for index in range(d):
        bits = format(index, f"0{n + m}b")
        if all(bits[i] == bits[m + port] for i, port in enumerate(ports)):
            compatible.append(index)
            rest = "".join(bits[m + j] for j in range(n) if j not in ports)
            unused.append(int(rest or "0", 2))
    matrix = np.zeros((d, d), complex)
    matrix[np.ix_(compatible, compatible)] = residual[np.ix_(unused, unused)] / 2**m
    return matrix


def output_choi(matrix, n, ports, rotation):
    """Unnormalized branch on reference R and retained output ports.

    Contracting the measured halves of normalized Bell pairs leaves
    E^T / dim(E) on the other halves. The program rotations commute with
    this contraction. Permute the selected outputs into injection order
    and take the partial trace over all unselected outputs.
    """
    m = len(ports)
    joint = rotation @ matrix.T @ rotation.conj().T / len(matrix)
    order = list(ports) + [j for j in range(n) if j not in ports]
    axes = [0] + [j + 1 for j in order]
    shape = [2**m] + [2] * n
    joint = joint.reshape(shape * 2).transpose(axes + [j + n + 1 for j in axes])
    retained, discarded = 4**m, 2 ** (n - m)
    return joint.reshape(retained, discarded, retained, discarded).trace(axis1=1, axis2=3)


def check_measurements():
    # A complex, nonsymmetric SU(2) matrix exposes conjugation errors.
    u = np.array([[1 + 2j, 3 + 4j], [-3 + 4j, 1 - 2j]]) / sqrt(30)
    close(u.conj().T @ u, np.eye(2), "unitarity")
    close(np.linalg.det(u), 1, "determinant")
    branches = 0
    print("Ordered injections and conditional Choi states")
    print("  N  m   branches   exact p    largest eigenvalue of success effect")
    for n in range(1, 5):
        for m in range(1, n + 1):
            label = f"N={n}, m={m}"
            residual = unused_ports(n, m)
            rotation = np.kron(np.eye(2**m), tensor([u] * n))
            target = tensor([u] * m).T.flatten() / sqrt(2**m)
            p = success(n, m)
            expected = float(p / perm(n, m)) * np.outer(target, target.conj())
            total = np.zeros_like(rotation)
            for ports in permutations(range(n), m):
                case = f"{label}, ports={ports}"
                matrix = effect(n, ports, residual)
                close(matrix, matrix.conj().T, f"Hermiticity, {case}")
                require(np.linalg.eigvalsh(matrix)[0] >= -2e-12, f"positivity, {case}")
                close(output_choi(matrix, n, ports, rotation), expected, f"Choi, {case}")
                total += matrix
                branches += 1
            peak = np.linalg.eigvalsh(total)[-1]
            close(peak, 1, f"positive failure effect and saturation, {label}")
            close(total.trace() / len(total), float(p), f"success probability, {label}")
            print(f"  {n}  {m}   {perm(n, m):8}   {str(p):>7}    {peak:.12f}")
    print(f"PASS  {branches} individual outcomes across all 10 pairs")


def prior_matrices(n, m, t):
    """Average actual phase vectors and independently assemble residue blocks."""
    k = np.arange(n + 1)
    amps = np.sqrt([comb(n, j) / 2**n for j in range(n + 1)])
    grid = np.arange(2 * m)
    vectors = np.exp(1j * np.pi / m * np.outer(k, grid)) * amps[:, None]
    states = []
    for sign in (-1, 1):
        case = f"N={n}, m={m}, signed bias={sign * t}"
        weights = (1 + sign * t * (-1) ** grid) / (2 * m)
        phases = grid * np.pi / m
        close(weights @ np.cos(m * phases), sign * t, f"target GHZ mean, {case}")
        rho = (vectors * weights) @ vectors.conj().T
        blocks = np.zeros_like(rho)
        for r in range(m):
            even = np.where(k % (2 * m) == r, amps, 0)
            odd = np.where(k % (2 * m) == r + m, amps, 0)
            blocks += np.outer(even, even) + np.outer(odd, odd)
            blocks += sign * t * (np.outer(even, odd) + np.outer(odd, even))
        close(rho, blocks, f"phase average, {case}")
        close(rho.trace(), 1, f"trace, {case}")
        close(rho, rho.conj().T, f"Hermiticity, {case}")
        states.append(rho)
    return states


def positive_root(rho):
    values, vectors = np.linalg.eigh(rho)
    require(values[0] >= -2e-12, "phase density matrix is not positive")
    # Exact null spaces occur at t=1 and when N+1 exceeds the grid size.
    # On this finite grid every nonzero eigenvalue is at least 2^-24 / 8.
    values[values < 1e-13] = 0
    return (vectors * np.sqrt(values)) @ vectors.conj().T


def masses(n, m):
    counts = [0] * (2 * m)
    for k in range(n + 1):
        counts[k % (2 * m)] += comb(n, k)
    return [(counts[r] / 2**n, counts[r + m] / 2**n) for r in range(m)]


def check_phase():
    cases = 0
    worst_error = 0
    for n in range(1, 25):
        for m in range(1, n + 3):
            for t in (0, 0.125, 0.5, 0.875, 1):
                case = f"N={n}, m={m}, t={t}"
                left, right = prior_matrices(n, m, t)
                product = positive_root(left) @ positive_root(right)
                observed = np.linalg.svd(product, compute_uv=False).sum()
                # Stable form of sqrt((e+o)^2 - 4 t^2 e o), including t=1.
                predicted = sum(
                    sqrt((e - o)**2 + 4 * (1 - t**2) * e * o)
                    for e, o in masses(n, m)
                )
                close(observed, predicted, f"root fidelity, {case}", atol=5e-9)
                if m > n:
                    close(left, right, f"indistinguishable priors, {case}")
                    close(predicted, 1, f"unit fidelity, {case}")
                worst_error = max(worst_error, abs(predicted - observed))
                cases += 1
    print(f"PASS  {cases} phase-prior pairs, N=1..24, m=1..N+2, five biases")
    print(f"      Maximum absolute root fidelity error {worst_error:.3g}")


def rate(x):
    return ((1 + x) * log1p(x) + ((1 - x) * log1p(-x) if x < 1 else 0)) / 2


def check_walk_and_bounds():
    # Integer path counts, updated by the two possible walk steps.
    walk = {0: 1}
    cases = 0
    for steps in range(1, 130):
        previous = walk
        walk = {x: previous.get(x - 1, 0) + previous.get(x + 1, 0)
                for x in range(-steps, steps + 1, 2)}
        n = steps - 1
        for m in range(1, n + 1):
            case = f"N={n}, m={m}"
            p = success(n, m)
            moment = sum(c * max(0, abs(x) - m)**2 for x, c in walk.items())
            require(p == Fraction(moment, steps * 2**steps), f"walk identity, {case}")
            lower = max(0, 1 - m / sqrt(steps))**2
            require(lower <= float(p) + 1e-14, f"reverse triangle, {case}")

            # At least one parity class of each residue is entirely in
            # the tail. Check its indicator and the two-sided Chernoff bound.
            tail = sum(c for x, c in previous.items() if abs(x) >= m) / 2**n
            pairs = masses(n, m)
            overlap = sum(min(e, o) for e, o in pairs)
            envelope = exp(-n * rate(m / n))
            slack = 1 + 1e-12
            require(overlap <= tail * slack, f"tail indicator, {case}")
            require(tail <= 2 * envelope * slack, f"Chernoff, {case}")
            for t in (0.125, 0.5, 1):
                # Rationalize each difference so tiny deficits remain visible.
                deficit = sum(
                    4 * t**2 * e * o / (e + o + sqrt((e - o)**2 + 4 * (1 - t**2) * e * o))
                    for e, o in pairs if e + o
                )
                require(deficit <= 4 * t**2 * overlap * slack, f"block bound, {case}, t={t}")
                require(deficit <= 8 * t**2 * envelope * slack, f"deficit, {case}, t={t}")
            cases += 1
    print(f"PASS  {cases} exact walk identities and bound checks, 1 <= m <= N <= 128")


if __name__ == "__main__":
    check_measurements()
    check_phase()
    check_walk_and_bounds()
    print("All finite checks passed.")
