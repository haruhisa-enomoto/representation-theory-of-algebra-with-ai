# Fresh import audit: zero detection and coarse endpoint reduction

Date: 2026-08-26T09:29:22+09:00
Agent: codex
Status: proved/agent; freshly audited formal proofs admitted across the clean boundary

## Scope of the import

This note admits exactly two structural inputs from the existing Lean
development:

1. one simultaneous ray-arrow lift detects every zero path and makes every
   deep contour scalar; and
2. every nondeep essential contour has one of three coarse endpoint forms:
   a simple side, a two-port bridge, or a one-object folded power.

No completed fold, penny-farthing, diamond, disjointness, standardness,
multiplicative-basis, scalar-exactness, or form theorem is imported.  The
Lean declaration names retain “BGRS” as historical vocabulary, but their
proofs reconstruct the statements from the split-basic
representation-finite interface.

## 1. Exact zero-detection theorem

Let `k` be algebraically closed, let `A` be a finite-dimensional split-basic
representation-finite `k`-algebra, and let `P=ray(A)`.  There exists one
choice `L` of ordinary representatives of all irreducible ray arrows such
that, for every quiver path `p`,

```text
L(p)=0  ⇔  p=0 in P.                                  (1.1)
```

For the same `L`, if `p,q` form a deep contour, then `L(p)` and `L(q)` are
nonzero scalar multiples.

The exact terminal declaration is

```text
CartanDeterminant.CriticalFigure16Quotient.
  exists_zeroDetectingLift_scalar_on_deep_contours
```

in

```text
formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
  ScalarPresentation/DeepRayPath.lean:244
```

Its proof installs distributive Hom structure and ray-product dichotomy from
representation-finiteness, invokes the reconstructed singular-pair matching
theorem, and proves the deep assertion from endpoint-socle one-dimensionality.

## 2. Exact endpoint theorem

For a nondeep essential contour `{p,q}:x→y`, modulo proper contextual
interlacement and exchange of the two sides, one of the following holds.

1. One side is simple: it has no proper nontrivial closed subpath.
2. There is a full-Hom generator path `g:x→y` and positive endpoint-power
   paths `ℓ_x,ℓ_y` with

   ```text
   p ~ ℓ_x g,        q ~ g ℓ_y.                       (2.1)
   ```

3. One has `x=y`, and both sides are interlaced with positive powers of the
   same local radical parameter representing the common contour ray.

The exact exhaustive declaration is

```text
CartanDeterminant.SplitBasicIdempotents.
  IsBGRSNonDeepEssentialContour.exists_section27_reducedInput
```

in

```text
formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
  ScalarPresentation/BGRSSection27Normalization.lean:913
```

It returns six constructors: left simple, right simple, the two orientations
of (2.1), and initial/final endpoint collision.  The collision constructors
are proved diagonal (`x=y`); their generator path is then the full diagonal
generator, hence the identity ray.  Each side is interlaced with a local
parameter power, at least one power is positive, and equality of the nonzero
path rays forces both to be the same positive corner power.  The theorem
`BGRSDumbbellInterlacementInput.endpointLoops_positive` proves positivity in
the bridge cases.

Thus the three human alternatives are a direct finite regrouping of the
formal six-constructor result, not an additional contour classification.

## 3. Fresh build and axiom audit

At repository commit

```text
ae84178b9c182ba8120cdd520008fcd445db78b6
```

the command

```text
cd formalization/cartan_determinant
lake build \
  CartanDeterminant.RepresentationTheory.ScalarPresentation.BGRSSection27Normalization \
  CartanDeterminant.RepresentationTheory.ScalarPresentation.DeepRayPath \
  CartanDeterminant.AxiomAudit
```

completed successfully with `3,567` jobs.  The terminal axiom report for all
load-bearing declarations lists only

```text
propext, Classical.choice, Quot.sound.
```

A fresh source scan of the two terminal modules, the singular-pair matching
module, and the axiom audit found no `sorry`, `admit`, project-local `axiom`,
or `unsafe` declaration.

## 4. Role in the refactored proof

These two imports remove singular-path normalization, deep contours, and
arbitrary internal self-intersections from the new human proof.  The remaining
structure problem is sharply delimited:

```text
simple side or two-port bridge
  ⇒ ordinary filtered unit-pivot blocks,

one-object folded power
  ⇒ the order-two fold block and its isolation laws.  (4.1)
```

The implications in (4.1) are not proved or imported here.  In particular,
the difficult carrier and overlap package remains a genuine obligation of the
new campaign.

## Canonical implications

- The refactor may start from one zero-detecting, deep-scalar lift.
- Its nondeep classifier needs only the three endpoint alternatives above.
- No later exploratory carrier conclusion passes through this audit.

