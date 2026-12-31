# A device with finitely many hidden settings

[Overview](../README.md) · [Starting result](model.md) · [Finite check](../verification/check_finite_mixtures.py)

## Predicting beyond the archive

Use the [archive experiment](model.md), with one extra promise. The unknown law has at most r atoms, with arbitrary locations and weights. Put h = 2r−1. For fixed r, N ≥ h permits estimation of every m-use target to additive error ε with success at least 2/3 using

```math
O_r\!\left(\frac{(1+m)^{2h}}{\varepsilon^2}\right)
```

batches. There is no separation condition, even for settings that approach each other as m grows. For N < h some two such laws give identical archives of arbitrary size and different expectations at m=h. This is a threshold for predicting **all** lengths, not an optimal polynomial exponent.

The grouped-sampling threshold is classical. See [Vandermeulen and Scott](https://arxiv.org/abs/1502.06644). An informationally complete measurement already transfers identifiability. The issue here is uniform prediction without stable recovery of individual atoms, for an unknown entangled input and a bounded observable.

## An interpolation bound on the channel itself

Use fixed real Hermitian coordinates x on normalized Choi matrices, with basis maps of bounded diamond norm. Let f(x) be the target expectation for the channel with these coordinates and the actual fixed input. Extend it by multilinearity in its m slots to a polynomial on the ambient real space. At a channel, any coordinate derivative of order j is bounded by Cʲ mʲ. Indeed, choose j distinct slots, insert their basis maps and leave channels of diamond norm one elsewhere. This estimate is independent of the reference and of the unknown input.

Take the union of the supports of two proposed laws, listing its distinct points x₀,…,xₗ with l ≤ h. Use the following simplex interpolation polynomial, with unnormalized simplex measure of mass 1/j!:

```math
P(x)=f(x_0)+\sum_{j=1}^{\ell}\int_{[x_0,\ldots,x_j]} D^j f(y)[x-x_0,\ldots,x-x_{j-1}]\,dy.
```

The integral means integration over barycentric parameters, also when points are affinely dependent. For clarity, replacing the last vertex u of any such integral by v changes it by the integral on the enlarged simplex with both u,v of the directional derivative along v−u. Split the weight t of the last vertex between u and v and use the fundamental theorem of calculus, whose factor t is exactly the Jacobian. Start with f(x)−f(x₀) and apply that identity repeatedly, replacing terminal x by xⱼ and retaining the difference as the next integral. At x=xᵢ the residual vanishes after term i. This proves interpolation without division by any distance.

Every evaluation point is a convex combination of channels. Thus the sum of absolute monomial coefficients is bounded by Cᵣ(1+m)^h, uniformly over the support. If all moments through order h differ by at most η, integrating P instead of f bounds the target discrepancy by Cᵣ(1+m)^h η.

## A physical estimator and an indistinguishable pair

Use half the batches to measure the finitely many moments through h, using products of bounded dual coordinate observables on different programs of the same draw. At confidence 5/6 all errors are at most η using Oᵣ(η⁻²) batches by bounded variance and a union bound. Fit any r-atom law minimizing maximum moment discrepancy. The domain including zero weights is compact, and a finite grid to tolerance η works as well. The fitted law differs from the true moments by at most 3η. Choose η proportional to ε/(1+m)^h with sufficiently small constant.

Pull the requested observable back through the fitted average of tensor powers. This observable has norm at most one and is now known. Measure it on the remaining input copies. O(ε⁻²) copies suffice for error ε/2 with confidence 5/6. This charges every input and uses no state description or live channel. Classical optimization and observable synthesis can be expensive.

Take the binary replacement channels preparing diag(1−j/h,j/h) for j=0,…,h with respective weights binom(h,j)/2^(h−1) on the even and odd lists. The hth finite difference annihilates all polynomials of degree below h, including every entry of an N-program archive for N < h. At m=h the all-one probability differs by h!/(h^h 2^(h−1)). Thus even that fixed length cannot be predicted to arbitrary accuracy. At larger m, measuring the output frequency and rounding to the nearest j/h identifies the parity with probability approaching one.
