# Campaign mandate: mesh--ray comparison

Date: 2026-08-28T20:40:42+09:00
Owner approval: campaign begun in conversation on 2026-08-28
Execution status: complete at proved/agent level

## Exact target

Let `k` be algebraically closed, let `P` be a finite ray category for which
`B=kP` is representation-finite, and let `Gamma_B` be the
Auslander--Reiten quiver of `B`.  Prove, without using the classical
Bretscher--Gabriel standard-form theorem, that

```text
Pro(k(Gamma_B)) is equivalent to B
```

and hence that

```text
k(Gamma_B) is equivalent to ind B.
```

Here `k(Gamma_B)` is the mesh category, with the ordinary polarization data
made explicit, and `Pro` denotes its full subcategory on the projective
vertices.  Equivalently, the additive hull of the mesh category is equivalent
to `mod B`.

Applied to Claim 9, where `char(k) != 2` and `A` is a basic
representation-finite algebra with `A isomorphic to k ray(A)`, this must give
the familiar mesh-category standardness of `A`.

The primary target is the comparison proof itself.  A citation to an existing
resolution does not complete the campaign.

## Intended proof quality

The proof must be self-contained relative to standard textbook
Auslander--Reiten theory.  It should isolate a short conceptual mechanism and
avoid reconstructing the Bretscher--Gabriel universal-cover and equivariant
cohomology arguments.

The preferred route is through the categorical radical filtration, the mesh
presentation of its associated graded category, and a finite Auslander
realization argument.  This route is not mandatory.  A shorter direct proof is
preferred if it survives the same dependency audit.

## Allowed baseline

The campaign may use without proof:

- elementary finite-dimensional algebra, category, quiver, and functor
  theory;
- Krull--Schmidt, categorical radicals, irreducible morphisms, almost split
  sequences, Auslander--Reiten translation, and ordinary mesh relations;
- standard projective presentations and the elementary Yoneda lemma; and
- Claims 1 and 9 of this thread, including the already proved ray calculus and
  the isomorphism `A isomorphic to k ray(A)` away from characteristic two.

Any specialized radical-layers theorem, mesh reconstruction theorem,
tau-category realization theorem, covering theorem, uniqueness of standard
forms, or comparison of ray and mesh standardness must be proved at the exact
strength used.  Iyama's work may guide the proof and serve as a regression
source, but it may not remain an opaque load-bearing input.

## Excluded load-bearing inputs

The following may be read for ideas and comparison but may not complete a
proof step by citation:

- Bretscher--Gabriel, Theorem 3.1 or an equivalent standard-form theorem;
- BGRS standardness or preservation-of-Auslander--Reiten-quiver conclusions;
- Bongartz--Gabriel covering reconstruction;
- universal-cover descent or equivariant cohomology; and
- the old parked `bgrs-standardness` proof claims.

## Required proof interfaces

The campaign must settle explicitly:

1. the convention relating the algebra, its indecomposable projectives, and
   the projective vertices of the mesh category;
2. the exact kernel of the path functor to the associated graded category,
   including why mesh relations generate every higher radical-layer relation;
3. why the projective corner of that graded category has the ray
   multiplication of `kP`, rather than merely the same vector-space
   dimensions;
4. why the graded mesh category is the indecomposable module category of its
   projective corner; and
5. the final passage from `B=kP` to the already proved algebra `A`.

The distinction between the full mesh category and its projective corner must
remain explicit throughout.

## Evidence and completion

The final proof is at most `proved/agent` until owner checked.  Every
nonbaseline lemma must have a readable proof in this thread, with conventions
and dependencies stated.  A final whole-closure audit must test small boundary
examples, including truncated polynomial algebras where the full
module-category radical filtration on projective Hom spaces differs from the
ordinary algebra-radical filtration.

The campaign completes only when the exact comparison and its mesh-standard
corollary have one continuous proof, no excluded theorem remains
load-bearing, and the ledger and compact claim catalog record the result at
its actual evidence level.

## Completion record

Completed on 2026-08-28.  The continuous proof is
[Mesh--ray comparison and mesh standardness](notes/2026-08-28-222952-mesh-ray-comparison-and-standardness.md).
Its three self-contained interfaces are the finite radical-layer mesh
presentation, finite layered mesh lift and ray-grade additivity, and finite
Auslander realization.  The status is `proved/agent`, not
`proved/owner-checked`.  The boundary and dependency audit is
[Whole-closure audit of the mesh--ray comparison](notes/2026-08-28-223623-mesh-ray-whole-closure-audit.md).
The final self-containedness repair is
[Post-closure strengthening of the mesh--ray proof](notes/2026-08-28-224903-mesh-ray-post-closure-proof-strengthening.md).
