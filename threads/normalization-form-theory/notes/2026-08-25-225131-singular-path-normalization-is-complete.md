# Singular-path normalization is complete

Date: 2026-08-25T22:51:31+09:00
Agent: codex
Status: proved/agent (Lean checked)

## Result

Let `A` be a finite-dimensional basic representation-finite algebra over an
algebraically closed field, and let `P=ray(A)`. There is one simultaneous
choice `L` of ordinary representatives of all irreducible ray arrows such
that, for every quiver path `p`,

```text
L(p)=0    if and only if    p=0 in P.                       (135.1)
```

For the same choice, if `p,q` form a deep ray contour, then `L(p)` and
`L(q)` are nonzero scalar multiples of one another. Thus all zero paths and
all deep contours are already semi-normalized simultaneously. The remaining
semi-normalization problem is confined to nondeep essential contours.

The exact compiled endpoints are

```text
CartanDeterminant.CriticalFigure16Quotient.
  exists_zeroDetectingNormalizedLift

CartanDeterminant.CriticalFigure16Quotient.
  exists_zeroDetectingLift_scalar_on_deep_contours
```

in `formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
ScalarPresentation/`.

## Human proof architecture

A path is singular when its ray product is zero although some ordinary
choice of its arrow representatives has nonzero product. Starting with a
support-minimal singular path gives a critical spine.

1. The exact Figure-15 cleaving quotient shows that a critical spine of
   length at least three would carry a representation-infinite affine source.
   Hence every singular path contains a singular length-two pair.
2. For one singular pair, the two arrow representatives can be chosen so
   that their ordinary product is zero.
3. The exact Figure-16 cleaving quotient shows that two distinct singular
   pairs cannot have the same first arrow. Passing to the opposite algebra
   gives the same statement for their second arrows; the transit asymmetry
   excludes sharing in opposite positions. Thus distinct singular pairs are
   arrow-disjoint.
4. The local zero choices therefore form a matching and can be made
   simultaneously. Every zero ray path either is identically zero for all
   representatives or contains one of the killed singular pairs, proving
   `(135.1)`. A nonzero ray path cannot acquire ordinary product zero by the
   ray-product dichotomy.

For a deep path, every radical endomorphism ray at either endpoint kills the
ray composite. Equation `(135.1)` reflects all those ray zeroes to ordinary
zeroes, so `L(p)` lies in the two-sided endpoint socle. Endpoint ideals form
chains and that socle component has dimension at most one. Two nonzero deep
path values in the same ray fibre are consequently scalar multiples. This
proves the deep-contour assertion.

## Independence and verification

This proof follows the natural singular-pair architecture of BGRS but does
not invoke their singular-path structure or disjointness theorems. The
Figure-15 and Figure-16 Hom-bifunctor retractions, the affine-family transfer,
the opposite-algebra transport, the matching construction, and the terminal
specialization are all proved in Lean from the split-basic
representation-finite interface.

At repository commit
`66e28416dea2155fb1c9feda932471cb2b2f252c`, the command

```text
lake build \
  CartanDeterminant.RepresentationTheory.ScalarPresentation.SingularPairDisjointness \
  CartanDeterminant.RepresentationTheory.ScalarPresentation.DeepRayPath \
  CartanDeterminant.AxiomAudit
```

completed successfully with 3,567 jobs. The terminal axiom reports contain
only `propext`, `Classical.choice`, and `Quot.sound`; the load-bearing modules
contain no `sorry`, `admit`, project-local axiom, or unsafe replacement.

## Canonical implications

- Admit one global zero-detecting presentation lift.
- Treat deep contours as already scalar for that same lift.
- Restrict the outstanding semi-normalization theorem to simultaneous
  correction of nondeep essential contours; singular paths and deep contours
  are no longer part of its frontier.
