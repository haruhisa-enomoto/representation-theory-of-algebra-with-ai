# Campaign mandate: pre-formalization simplification of normalization and form theory

Date: 2026-08-26T09:03:44+09:00
Owner approval: approved in conversation on 2026-08-26
Execution status: completed at `proved/agent` on 2026-08-26 after independent
whole-closure and repair regression audits

## Exact target

Produce a complete, independently supported, formalization-ready proof of the
normalization and form theorem at the following scope.

Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra. Put `P=ray(A)`. Prove
within this campaign that:

1. `A` has a normed multiplicative basis containing the identities and
   compatible with every radical layer;
2. if `char(k)≠2`, then `A≅kP`;
3. if `char(k)=2`, there is an intrinsic finite set `R(P)` of critical
   completed order-two folds, every subset `Y⊆R(P)` defines an associative
   representation-finite marked form `kP_Y` with ray category `P`, every
   representation-finite marked form is uniquely of this kind, the empty set
   is standard, and unmarked isomorphism classes are the `Aut(P)`-orbits; and
4. the categorical statement gives the corresponding normed multiplicative
   basis for arbitrary finite-dimensional representation-finite algebras in
   the same Morita scope.

This is a new-proof campaign. Merely pointing to the completed exploratory
proof, rewriting its prose, or replacing its claims by equivalent-strength
names is not completion.

## Simplification and formalization standard

The final argument must expose a small stable public interface suitable for a
later Lean development. The working target is at most six principal theorem
packages, although each may have as many elementary internal lemmas as its
proof genuinely needs. The public packages should separate:

- representation-finite structure from abstract normalization;
- finite carrier or critical-pair verification from its human completeness
  theorem; and
- algebraic normalization from representation-type transport.

A successful package must state all data, hypotheses, orientations, measures,
and compatibility laws explicitly. Phrases such as “the remaining cases are
similar,” appeals to an unrecorded contour census, or unexplained basis
choices do not meet the formalization standard.

The intended central simplification is a convergent marked rewriting theorem:
orient comparisons toward chosen stable paths and orient a marked seam so that
each rewrite strictly increases radical depth. If termination and local
confluence are proved, unique normal forms should simultaneously give the
basis, multiplication, associativity, and radical compatibility. This route
is preferred but not mandated; a different architecture is admissible when it
is demonstrably shorter and equally explicit.

## Fresh-evidence and source exclusions

The completed `normalization-form-theory` thread is not a prerequisite
catalog. It may be read to generate ideas, locate fragile seams, and test the
new theorem against known configurations. No claim from it is load-bearing
unless this campaign independently reproves it or performs a fresh exact
audit and records an explicit import. The old integrated theorem is the
target specification, not proof evidence.

The campaign may use general independently established foundations after
matching exact hypotheses and conventions. It may use and reprove concepts
such as contours, rays, cleaving categories, coverings, correction cocycles,
rewriting, and penny-farthings. It may not import from BGRS or a later
equivalent source as a black box any conclusion that already performs a
load-bearing part of:

- normed or multiplicative basis existence;
- singular-path or essential-contour classification;
- carrier disjointness or compatibility;
- characteristic-not-two standardness;
- characteristic-two form classification; or
- representation-finiteness of all marked forms.

The operational rule remains: natural BGRS structure may be rebuilt, but it
may not be assumed.

## Computer-assisted proof

Exact computation is authorized when it replaces a long finite case analysis
by a shorter human theorem. A load-bearing exhaustion must include:

1. a human proof that every minimal obstruction lies in a stated finite search
   space;
2. an exact encoding of objects, axioms, equivalences, and rejection tests;
3. complete enumeration with justified pruning and symmetry reduction;
4. exact output and a checkable certificate;
5. a substantially smaller independent verifier when practical; and
6. a human interpretation of the surviving classes.

The generator may not hard-code the BGRS list. Later comparison with that list
is permitted. Durable computations follow `docs/COMPUTATIONS.md`.

## Evidence and independent review

Every principal package must have a durable proof note and explicit
dependencies. A final dependency audit must verify:

- no silent inheritance from the exploratory thread;
- no circular use of the target theorem;
- all characteristic and sidedness conventions;
- termination and exhaustiveness of any rewrite or finite classifier;
- arbitrary-subset associativity, not only forms arising from the initial
  algebra;
- the projective-row and `Ext¹` details in representation-type transport; and
- agreement of the resulting theorem with the full target scope.

After the lead proof is frozen, one independent reviewer is to audit the whole
proof chain and every durable claim. Reviewer approval is necessary for
campaign completion but does not upgrade the evidence to
`proved/owner-checked`.

## Completion and return conditions

The campaign completes only when the exact target has a complete new proof,
the formalization interface and all computational certificates are recorded,
and the independent audit closes every load-bearing issue. The evidence
status is then at most `proved/agent` until the owner checks it.

A narrower theorem, an abstract theorem with the bridge from an arbitrary
representation-finite algebra still open, a finite experiment without a
completeness bound, or an unaudited compression is progress rather than
completion.

Continue while a credible in-scope route has worthwhile expected value.
Return to the owner only on exact completion, a precise owner-dependent choice,
a durable obstruction after reasonable pivots, or clearly diminishing
expected value. Lean implementation and paper editing require their later
owner-authorized phases and are outside this campaign.
