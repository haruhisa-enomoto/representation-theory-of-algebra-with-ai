# Ray-contour scalar holonomy vanishes

Date: 2026-08-25T22:55:50+09:00
Agent: codex
Status: proved/agent (Lean checked)

## Result

Let `A` be a finite-dimensional basic representation-finite algebra over an
algebraically closed field `k`, and let `P=ray(A)`. Every `k×`-valued contour
function on `P` is exact. Explicitly, if `c(p,q)` is multiplicative under
concatenating contour comparisons and invariant under common nonidentity
whiskers, then there are arrow weights `a(α)∈k×` such that

```text
c(p,q) = a(p) a(q)⁻¹,

a(α₁⋯αₙ)=a(α₁)⋯ a(αₙ).                      (136.1)
```

Consequently, whenever a semi-normed presentation of `A` has base category
`P`, rescaling each arrow by `a(α)⁻¹` makes all nonzero path products
literally equal. The resulting presentation is normed and `A≅kP`.

The last conclusion is conditional only on having already constructed the
semi-normed presentation with base `P`. It does not prove that additive
nondeep contour corrections exist, and in characteristic two the relevant
base after such corrections can instead be a marked deformation `P_Y`.

## Short proof architecture

The proof is an induction on the number of nonzero morphisms of the finite
ray category.

1. Choose a maximal ray through the last arrow of an efficient hook or
   cohook tackle and kill its principal zero ideal. The quotient has fewer
   nonzero morphisms, so the restricted contour function is exact by
   induction.
2. Lift the quotient arrow weights. The corrected function is now trivial on
   every contour which survives the quotient. Only paths representing the
   killed maximal ray remain.
3. Absence of an infinite alternating ray chain makes the hook and cohook
   factorization posets crown-free. The efficient-tackle replacement lemma
   then bounds the interlacement classes of representatives of the killed ray
   by the endpoint arrow bound.
4. Representation-finiteness forces at most three incoming and outgoing ray
   arrows. There are therefore only the cases `N=1,2,3`:
   - for `N=1`, the contour function already clings to the ray;
   - for `N=2`, one equal-weight pair of terminal or initial arrow selectors
     corrects the unique discrepancy while remaining invisible on surviving
     contours;
   - for `N=3`, the three endpoint arrows are exhaustive, and two selector
     weights correct the three pairwise discrepancies. Pair-supremum or
     pair-infimum leastness proves that these selectors do not occur in any
     surviving essential contour.
5. The lifted quotient correction and this one local correction make the
   function trivial on every ray, completing the induction.

This is a compact conceptual proof once the efficient-tackle replacement and
the three finite local corrections are isolated. The lengthy occurrence and
orientation bookkeeping has been checked exactly in Lean rather than left as
an informal contour case analysis.

## Concrete representation-finite specialization

The abstract terminal theorem is

```text
CartanDeterminant.
  contourFunctionCohomologyVanishes_of_noInfiniteRayChain.
```

Its hypotheses are finiteness, ray cancellation, absence of infinite ray
chains, and at most three ray arrows at the endpoints of a nonzero path of
length at least two. For `P=ray(A)`:

- finiteness and cancellation are part of the concrete ray-category package;
- the exact closed-chain construction gives absence of infinite ray chains;
- the four-arrow radical-square-zero quotient obstruction gives global
  incoming and outgoing valency at most three.

The session scratch specialization

```text
.research-scratch/normalization-form-theory/contour-cohomology/
  RepresentationFiniteContourCohomology.lean
```

assembled those instances and proved the result directly from
representation-finiteness. At commit
`66e28416dea2155fb1c9feda932471cb2b2f252c`, it compiled with warnings treated
as errors; its axiom report is exactly

```text
[propext, Classical.choice, Quot.sound].
```

The load-bearing residue-induction modules also passed the 3,567-job build
recorded with claim 36. No BGRS vanishing theorem is invoked as an axiom or
literature fact; its mechanism is reconstructed in the formal proof.

## Canonical implications

- Close the scalar-normalization stage for every semi-normed form whose base
  category is the actual ray category `P`.
- In particular, after nondeep additive correction is proved in
  characteristic different from two, standardness follows without another
  contour argument.
- Keep the corresponding exactness theorem for marked characteristic-two
  base categories `P_Y` open.
