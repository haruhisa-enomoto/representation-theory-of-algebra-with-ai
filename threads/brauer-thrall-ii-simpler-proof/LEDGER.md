# Thread: a simpler proof of Brauer--Thrall II

Status: resolved (Artin BTII proved/agent without BGRS in Claim 12 & Claim 19; arbitrary-field case proved/literature via `hexagon:2612.04906v1` in Claim 17)
Active mode: none (target achieved; optional simplification/audit open)
Last updated: 2026-12-31T21:44:21+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

Created 2026-09-02 at the owner's request after a factual discussion of the
dependence of the accepted proofs of the second Brauer--Thrall conjecture on
BGRS ray-category and covering theory.  The owner is considering whether a
simpler proof might be possible.

Owner direction (2026-12-16, after discussing Tang and the classical fixed-dimension statement)

> Okay good, find for simpler conceptual proof for BT2!

Interpretation (agent): investigate a simpler proof, with the Artin case in view. No manuscript work.

Owner direction (2026-12-16, after identifying the support bound in the subspace theorem)

> Good. Try to simplify argument further about discrete subspace theorem

## Exact target

Understand whether classical Brauer--Thrall II for finite-dimensional algebras
over an algebraically closed field admits a substantially simpler proof than
the accepted BGRS/ray-category proofs.

For this purpose the weakest sufficient target is the fixed-dimension form:
every representation-infinite finite-dimensional algebra has infinitely many
pairwise nonisomorphic indecomposable modules of one common dimension.  The
representation-embedding theorem `mod k[T] -> mod A` is a stronger target and
is not required merely to prove BTII.

## Conventions

- Classical BTII here means the fixed-dimension/strongly-unbounded theorem over
  an algebraically closed field, not a brick, stable, derived, or exact-category
  variant.
- `BT0` means Bongartz's no-gap theorem for composition lengths; it is owned by
  [`no-gap-indecomposable-lengths`](../no-gap-indecomposable-lengths/LEDGER.md).
- `BGRS` means Bautista--Gabriel--Roiter--Salmeron, *Representation-finite
  algebras and multiplicative bases*, Invent. Math. 81 (1985), 217--285.

## Current theory map

[Claim 17](CLAIMS.md#17-simultaneous-progressions-with-prescribed-jordan-blocks-over-fields)
records [hexagon:2612.04906v1](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md) at proved/literature.
For finite-dimensional algebras over fields it gives progressions with
equal-size Jordan blocks, including exponential counts and prescribed
endomorphism residue fields over finite fields. Its finite-cover proof
of the subspace theorem avoids the disputed deletion step in Tang.
[Claim 18](CLAIMS.md#18-uniform-bounds-and-definability-of-representation-type)
records the same source's recursive bounds and existential definition of
infinite type. The broader Artin statements below retain their agent provenance.

**[Start here for the discrete subspace theorem](notes/2026-12-16-091449-a-proof-of-the-discrete-subspace-theorem.md).** This gives one proof over a separably closed field. In the algebraically closed case skip Section 2 and the paragraphs marked *Imperfect fields*. Finite cyclic gradings separate repeated rows. Finite approximations give the root equation, and [growing two roots](notes/2026-12-16-090803-grow-two-roots-inside-one-multiplicity-vector.md) bounds the support directly inside a single multiplicity vector. Over an imperfect field [choosing a complement](notes/2026-12-16-090349-removing-a-scalar-derivation-by-choosing-a-complement.md) removes scalar derivations with all labels present and gives common representatives at each matrix shape. Status proved/agent, without independent audit or owner checking.

**Reading the full proof of BTII.** Insert the subspace theorem between Sections 1 and 6 of [grading one subspace at a time](notes/2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md) for the classical proof, or between Sections 1 and 7 of [the Artin companion](notes/2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md) for the Artin proof. Both reductions use [a simple right ideal](notes/2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md) and Tang's passage to subfunctors.

[Every multiple of one endolength](notes/2026-12-16-042355-every-multiple-of-one-endolength.md) gives a positive integer b with infinitely many indecomposables of endolength nb for every n≥1 in infinite type. For infinite central residue field k there is a fixed nonzero composition vector d with |k| classes of simultaneous vector nd and endolength nb, each carrying a radical endomorphism of index n. For [the original Artin theorem and block criterion](notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) only Sections 1–2 and 5 of the new pencil proof are needed. [Individual radical elements of every index](notes/2026-12-16-012729-prescribed-individual-nilpotence.md) also exist over finite residue fields. Status proved/agent without independent audit or owner checking.

For the stronger assertions about representatives defined over constants on the equal part, see [normalization](notes/2026-12-16-033453-two-shifts-and-normalization.md) and [elimination at one shape](notes/2026-12-16-035327-eliminate-quotients-killing-scalar-derivatives-first.md) using [Tang's central-target argument](notes/2026-12-16-033559-return-from-constants-by-matrices.md). An alternative proof for unequal labels uses [intervals after restriction](notes/2026-12-16-040334-intervals-after-restriction.md).

[One linear pencil](notes/2026-12-16-034630-one-linear-pencil-with-nilpotent-kernel.md) gives the split case after the first family. The projection from maps between its cokernels to ordinary intertwiners has a nilpotent kernel, with the same exponent even in infinite dimension. For infinite fields one gets every positive multiple of a single composition vector.

[The alternative classical argument](notes/2026-12-16-005821-classical-bt2-with-a-local-input.md) uses one local basis input. [Finite graded supports](notes/2026-12-16-003656-discrete-algebras-with-cancellative-bases.md) replace the global universal cover, classification of critical algebras and classification of large sincere algebras. [One socle layer](notes/2026-12-16-012621-one-socle-layer-and-split-descent.md) also supplies an independent reduction to connections over a field.

- BTI is not the relevant theorem: Roiter's proof predates BGRS.
- The accepted classical BTII proofs of Bautista, Fischbacher, and
  Bretscher--Todorov use multiplicative bases, ray categories and their
  coverings, and the structure of large indecomposables over simply connected
  algebras.  Bongartz explicitly identifies this common dependency.
- The common outer reduction is short: pass to a basic minimal
  representation-infinite quotient and split into non-distributive and
  distributive cases.
- The non-distributive branch has a direct projective-presentation construction
  of a Kronecker-type representation embedding.
- The distributive branch is the bottleneck.  It identifies the algebra with
  the linearization of its ray category, passes to an interval-finite universal
  cover with free fundamental group, and finds either a critical/tame-concealed
  finite convex subcategory or a periodic-line/special-biserial band
  configuration.  Either alternative supplies a Kronecker or `k[T]` family;
  covering theory controls pushdown.
- Bautista's 1985 contradiction proof packages the same infrastructure into
  the nonexistence of a mild ghost.  Iterated universal-abelian-cover residues
  produce compatible bounded closed paths whose number of self-intersections
  would have to decrease indefinitely.
- Bautista--Perez--Salmeron (2025) use bocses, ditalgebras, and reduction
  functors to obtain a bounded-PID representation embedding and an
  endolength-BTII theorem over perfect fields.  Their argument begins with the
  earlier theorem that a representation-infinite algebra over a perfect field
  is not endolength-discrete, so it does not by itself replace the classical
  fixed-endolength starting step.
- The [idempotent deletion step](notes/2026-12-16-012548-deletion-and-the-first-family.md) cited by Tang lacks a reverse implication in the published proof. [Discrete subspace problems are finite](notes/2026-12-16-030842-discrete-subspace-problems-are-finite.md) now proves exactly the algebraically closed input of Tang's endolength paper without that transfer. It uses the [small rectangles and pair bounds](notes/2026-12-16-030717-local-rows-and-pair-bounds.md), a minimal-row count giving separation, and a root argument. Status proved/agent. [The rectangular theorem and normalization](../bounded-endomorphism-rings/notes/2026-12-31-214421-the-first-family-after-deletion-in-rectangular-problems-and-connections.md)
also repair the inference for the constant connection category used
in Tang's Loewy-length argument (proved/agent). The unrestricted
ditalgebra statement remains disputed.
- The separate tree approach starting with [two rows](notes/2026-12-16-014644-the-subspace-problem-with-at-most-two-rows.md) includes [trees of triangles](notes/2026-12-16-024841-trees-of-triangles.md) and [forests of positions](notes/2026-12-16-025423-cycles-of-objects-and-forests-of-positions.md). It is no longer necessary to settle the remaining cycle cases by that method.
- The published multiplicative-basis paper ([`hexagon:2610.00505v1`](https://hexagonmath.org/2610.00505v1), `PALOMAR-2026-10-23-000004`) is restricted to
  representation-finite algebras.  An actual BTII proof would require
  representation-infinite mild-algebra structure not presently contained in
  that paper.

The detailed source-backed summary is
[`notes/2026-09-02-210603-classical-btii-proof-strategy.md`](notes/2026-09-02-210603-classical-btii-proof-strategy.md).

[Claim 19](CLAIMS.md#19-explicit-uniform-bounds-and-a-radical-test-over-every-artin-base) gives explicit primitive recursive bounds for the finite-type test over arbitrary commutative Artinian bases. Descent uses a power of the categorical radical. [One endomorphism of a bounded presentation](notes/2026-12-23-143231-detecting-infinite-type-by-one-bounded-presentation.md) witnesses infinite type. [AUS-015](../auslander-questions/status/AUS-015.md) applies this to triangular matrix algebras.

## Current opportunities

*(Note: BGRS-free BTII is now proved for all Artin algebras in Claim 12 [`proved/agent`] and for all fields in Claim 17 [`proved/literature`, `hexagon:2612.04906v1`], with explicit Artin uniform bounds in Claim 19. Only optional simplification, independent audit, or formalization work remains.)*

- Optionally audit or formalize the Artin-algebra proof (Claims 12 and 19) or test whether a direct cancellation-free grading argument further simplifies it.
