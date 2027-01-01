# Thread: ZFC independence and homological conjectures

Status: active
Active mode: directed investigation
Last updated: 2027-01-01T10:49:05+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

The owner requests a new thread investigating whether classical homological
or related representation-theoretic conjectures might be independent of ZFC,
motivated by the Whitehead problem, with a brief explanation requiring no
prior knowledge of logic or forcing. This authorizes the present initial
investigation, not a full-resolution independence campaign.

Owner direction (2027-01-01, on independence in representation theory)

> I want you to pursue a kind of "this natural questions etc are independent over ZFC (or up to natural usual set theoretic axioms)" kind of situations. Maybe currently there are lots, but pursue as many as you can

Interpretation (agent): pursue individual questions and families in the
existing representation-theoretic scope, separating arithmetic independence
on finite inputs from set-theoretic effects on arbitrary modules.

Owner direction (2027-01-01, clarification of the scope)

> Also obviously I am interested in finitely generated module categories.

## Conventions

The homological conjectures concern finite-dimensional unital algebras over
the stated fields and finitely generated left modules. FDC means little
finitistic dimension. GSC explicitly compares both regular module sides.
An Artin algebra is finite over a commutative Artinian ring. Results
for Artin algebras, general Artinian rings and big FDC (arbitrary
left modules) are indicated separately.

Independence means neither provability nor refutability in ZFC.
Forcing invariance means agreement between a ground universe and its
set-forcing extension; it does not mean agreement among all models of ZFC
or provability in ZFC. Independence results retain their consistency
hypotheses.

## Current theory map

**Left approximations, all wild algebras.** [A partition test
for adjoining modules to three covariantly finite classes](notes/2027-01-01-104905-adjoining-finite-modules-to-covariantly-finite-subcategories.md)
is equivalent to CH for every wild algebra over ℂ. The test always
passes in tame or finite type. Sharp thresholds hold for d classes
(Claim 29, proved/agent).

**Submodule-closed subcategories.** For every wild algebra over ℂ,
[the duals of the largest-quotient functors](notes/2027-01-01-104636-largest-quotients-in-submodule-closed-subcategories-detect-ch.md)
have projective dimension at most three for all such subcategories
iff CH holds (Claim 28, proved/agent).

**Every wild algebra over ℂ.** In [one principal right ideal
in the transfinite radical ending at a simple](notes/2027-01-01-104426-subfunctors-of-the-transfinite-radical-at-one-simple-of-every-wild-algebra.md),
the bound three on projective dimensions of its subfunctors
is equivalent to CH. The nonzero subfunctors are bricks
(Claim 27, proved/agent).

**Ideals of maps to a simple.** Over the three-arrow Kronecker
algebra or ℂ[x,y,z]/(x,y,z)² [the bound three on projective
dimension of right ideals in the infinite radical](notes/2027-01-01-104112-projective-dimensions-of-square-zero-ideals-in-the-infinite-radical.md)
is equivalent to CH. The same holds for their square-zero
two-sided ideals (Claim 26, proved/agent).

**Components and derived classes.** On a single symmetric algebra
over 𝔽₂ [every partition of a list of finite indecomposables](notes/2027-01-01-103756-arbitrary-partitions-by-auslander-reiten-components-and-derived-equivalence.md)
is consistent as the partition by AR components. There are simultaneous
versions for derived equivalence and tilting mutations (Claim 25,
proved/agent).

**Frobenius structures on finite modules.** [Common nonprojectives](notes/2027-01-01-103500-common-frobenius-exact-structures-on-finite-modules.md)
on the two-arrow Kronecker algebra over 𝔽₂ give independence even
at fixed continuum ℵ₂. The threshold for arbitrary exact structures
in infinite representation type over countable fields is 𝔭
(Claim 24, proved/agent).

**Sequences modulo eventual equality.** Even for 𝔽₂-vector spaces,
[rigidity over uniformly bounded families](notes/2027-01-01-103333-equivalences-of-categories-of-sequences-of-finite-modules.md)
is independent. For varying connected algebras there is a full
Morita classification under forcing axioms and a failure of that
classification under CH (Claim 23, proved/agent).

**Products of finite module categories.** [Retractions of the diagonal](notes/2027-01-01-102921-retractions-of-the-diagonal-on-finitely-generated-module-categories.md)
are classified by highly complete ultrafilters. A non-coordinate
one over 𝔽₂ for some index set exists exactly at measurable-cardinal
strength (Claim 22, proved/agent).

**Sequences of indecomposables.** [Uniqueness up to equivalence
of their ultrapowers](notes/2027-01-01-102827-when-the-category-of-indecomposables-is-independent-of-the-ultrafilter.md) detects CH for every
algebra of infinite representation type over a finite field or ℂ.
The same dichotomy for functorially finite torsion classes uses
τ-tilting finiteness (Claim 21, proved/agent).

**One-dimensional inputs.** [On a marked simple](notes/2027-01-01-102407-independent-vanishing-on-a-one-dimensional-simple-and-its-endomorphism-algebra.md)
positive regular and self-Ext vanishing are freely independent.
There are also linked examples for both Tachikawa tests and
infinite dominant dimension (Claim 20, proved/agent).

**Correct halting answers.** Assuming consistency after adding all
true Π⁰₁ arithmetic statements, [the two little dimensions still
vary](notes/2027-01-01-102118-independence-with-all-ordinary-halting-questions-settled-correctly.md) as to finiteness. [All the generalized
Auslander–Reiten cutoffs](notes/2027-01-01-102254-all-auslander-reiten-cutoffs-on-one-algebra-with-correct-halting-answers.md) can still occur on
one finite algebra. This gives 49 joint patterns in the CM-free
case with Generalized Nakayama true (Claims 18–19, proved/agent).

**One simple module.** [A two-simple quadratic algebra with J³=0](notes/2027-01-01-101815-self-orthogonality-of-one-simple-at-radical-cube-zero.md)
has a simple whose self-orthogonality is independent. The same test
decides Koszulness and whether the complementary ideal is stratifying
(Claim 17, proved/agent).

**Short commutative rings.** On [one pair of finite linear modules](notes/2027-01-01-101546-one-pair-over-a-ring-of-length-nine-with-infinitely-many-independent-ext-tests.md)
over the tensor square of 𝔽₂[x,y]/(x,y)², infinitely many questions
about vanishing along progressions have jointly independent answers.
There are also examples for syzygies, Betti series, Koszulness and
the residue field (Claims 15–16, proved/agent).

**Global dimension.** [Claims 13–14](notes/2027-01-01-101343-global-dimension-gorenstein-symmetry-and-bounds-with-no-provable-numeral.md)
give independence of finite global dimension on 36 simples, and
of Gorenstein symmetry on a different connected algebra. For
n-dimensional 𝔽₂-algebras, ZFC proves existence of the maximum finite
global dimension yet, assuming consistency, proves no numerical upper
bound at any sufficiently large standard n (proved/agent).

**Exact finitistic dimensions.** [One connected algebra with J³=0 and
three simples](notes/2027-01-01-101210-consistent-values-of-all-four-finitistic-dimensions-on-one-algebra.md) has undecided little
dimension one versus two. Twelve simples and J⁵=0 allow *any* two
positive little dimensions including ∞, with the big dimensions
arbitrary above them, consistently on a single table (Claim 12,
proved/agent).

**CH in finite module categories.** Already for the three-arrow
Kronecker algebra over ℂ, [a partition question about left approximations](notes/2027-01-01-101013-approximations-of-modules-of-length-three-and-the-continuum-hypothesis.md)
involving lengths two and three is equivalent to CH. The same holds
for ℂ[x,y,z]/(x,y,z)², with a general theorem for dim Ext¹(S,T)≥3
(Claim 11, proved/agent).

**Finitely generated modules.** For each consistent computably axiomatized
extension T of ZFC, [one connected algebra over 𝔽₂](notes/2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md)
has exactly 100 consistent joint answers to weakly Gorenstein, generalized
and ordinary Auslander–Reiten, Strong and Generalized Nakayama on the
two sides. A symmetric algebra admits all three generalized and ordinary
Auslander–Reiten patterns. The same constructions work over every field
(Claim 10, proved/agent).

[The exact nilpotency index of the phantom ideal](notes/2027-01-01-100235-the-exact-powers-of-the-phantom-ideal-for-exterior-algebras.md)
over the exterior algebra on four generators over ℂ is three under CH
and four otherwise. The triple-product test also detects CH over group
algebras in characteristic p at the indicated p-ranks (Claim 9,
proved/agent).

[One explicit extension of two exceptional bricks](notes/2027-01-01-100115-one-short-exact-sequence-that-splits-exactly-under-ch.md)
over an eight-vertex complex algebra of finite global dimension splits
exactly under CH. This also decides rigidity of their direct sum and of
one indecomposable over a related acyclic quiver (Claim 8, proved/agent).
These modules have infinite dimension.

The [introductory explanation](README.md) gives the initial assessment
without assuming logic background. For relative independence of a right
approximation in the category of all modules over a hereditary algebra, and further large-cardinal / Whitehead-splitting results (including transport of Claim 5 to `k[x,y]/(x,y)²` in Claim 39), see
[lpac-implications](../lpac-implications/CLAIMS.md) (Claims 1 and 4–41).

Whitehead independence and Osofsky's global-dimension/CH equivalence are
proved/literature examples involving uncountable groups or an infinite
product ring. They provide no independence theorem for a finite-dimensional
conjecture.

[Arithmetic bounds for all Artin algebras](notes/2026-12-31-211030-arithmetic-forms-over-all-artin-algebras.md) now give
Π⁰₁ for Cartan determinant, Π⁰₂ for ARC, GSC and big FDC, and Π⁰₃
for little FDC. They apply also over arbitrary fields, fixed finite
fields and ℂ. Any CDC failure in these scopes would have a finite
checkable certificate. [Finite coefficient descent](notes/2026-12-31-210817-finitistic-dimensions-and-finite-coefficient-data.md)
preserves both finitistic dimensions even in mixed characteristic.
For a fixed left Artinian ring, [big finitistic dimension](notes/2026-12-31-210917-finite-certificates-for-big-finitistic-bounds.md)
is forcing invariant. Claims 6–7 include the general Artinian ring
bounds and distinguish the one-sided case. These homological
applications are proved/agent, without independent audit or owner check.

The initial targeted search (2026-11-21) found no independence theorem for ARC,
little FDC, GSC or CDC. Subsequently, **three of the four conjectures have been refuted in ZFC over every field** (hence are decidable/false in ZFC, assuming `Con(ZFC)`): ARC over every nonzero commutative ring (`hexagon:2612.03817v1`, `PALOMAR-2026-12-24-000158`), GSC over every field (`hexagon:2612.01488v1`, `PALOMAR-2026-12-23-000024`), and little FDC over every field (`hexagon:2612.01488v1` Cor. B; `openai-homological-counterexample-audit:5, 9`). The little FDC counterexamples also refute universal big FDC. **CDC** remains open.

For the ordinary Kronecker algebra over ℂ or 𝔽₂, [splitting against one countable-dimensional module and its direct sums](notes/2026-11-21-150155-whitehead-splitting-for-kronecker-modules.md) gives a Whitehead-type independence theorem in the category of all modules.

## Evidence

- [Logical complexity, countable descent and forcing](notes/2026-09-25-235043-logical-complexity-and-forcing.md).
- [Source checks and search boundary](notes/2026-09-25-235043-source-checks.md).
- [Related homological conjecture map](../homological-implications/LEDGER.md).

## Current opportunities

Whether the Cartan determinant conjecture is provable or independent
remains open. The arithmetic bounds restrict the possibilities for
independence. Changing CH by forcing cannot change these assertions.
