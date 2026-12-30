# Stable additive quotients and the discrepancy on syzygies

Date: 2026-12-26T11:56:44+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let E be a Hom-finite idempotent-complete k-linear exact category over
a field k, with underlying dualizing k-variety and finite projective
generator. Write δ(E) for the number of indecomposable injective types
minus the number of indecomposable projective types. We use the
[resolving realization](2026-10-08-201702-dualizing-exact-equivalences.md)
and [relative AR duality](2026-10-21-021726-ar-boundary-kernel-and-heart-brick.md#relative-ar-duality-and-a-heart-object).

## An invariant of additive quotients

**Proposition.** For any finite object U, the additive category E/[U]
determines δ(E), where [U] consists of maps factoring through add U.
In particular an additive equivalence between two such quotients
preserves the discrepancy. There is no claim that the quotient itself
has the stated kind of exact structure.

Indeed the quotient leaves exactly the indecomposable types outside
add U, since factorizations through U are radical on objects with
no U-summands. On any cofinite set of nonprojectives on which it has
values outside add U, the AR translation is an injection with cofinite
image. The size of the complement of its image minus that of the
complement of its domain, computed in the surviving object set, is
δ(E). Removing any further finite subset from the domain and its image
from the codomain leaves this difference unchanged.

The translation on a cofinite set is intrinsic to the quotient.
Consider an AR conflation

    L → Y → X,             L=τX,

with both ends outside add U and with Y having at least one
indecomposable summand outside add U. The latter condition costs at
most finitely many additional exclusions. Each nonzero middle term
in add U has an irreducible component into X from a summand of U,
and each such summand has a left almost split map. A middle term
cannot be zero in a conflation with nonzero ends.

Write g,f for the two maps. The image of f in E/[U] is right almost
split and right minimal. For minimality, if f(1−b) factors through
an object of add U, the second factor lifts across f by right almost
splitness, since X is not in add U. Thus f(b+c)=f for a map c
factoring through add U, and b+c is invertible. Right almost
splitness in the quotient follows since a retraction upstairs stays
a retraction and the image of f cannot split by locality at X.
The image of g is a weak kernel of the image of f by the same lifting
argument. It is nonzero because the component into a summand of Y
outside add U is irreducible and cannot factor through add U.
Its source has local endomorphism ring, so the weak kernel is
right minimal. The minimal right almost split map and its minimal
weak kernel recover L intrinsically. Two candidate translations
therefore agree on a cofinite set, as required.

## The whole first syzygy category

Let C be a contravariantly finite resolving subcategory of mod A,
where A is finite-dimensional over k. Write P=A, T for its relative
injective cogenerator, Ω for minimal syzygy, and put

    D = add(P ∪ ΩC),       R = {X in C | Ext¹(X,P)=0}.

Here and below D denotes a subcategory, not the vector-space dual.
On D use the short exact sequences preserved by Hom(−,P).

**Theorem.** With this exact structure D has a contravariantly finite
resolving realization and δ(D)=δ(C). It is also functorially finite
as a full additive subcategory of mod A.

Use the [rigid perpendicular theorem](2026-12-26-110250-rigid-perpendicular-and-boundary-matchings.md)
on the opposite realization with the rigid object P. It gives R
with the inherited exact structure, δ(R)=δ(C) and a resolving
realization. P is projective-injective in R.

For K in D choose a minimal left add P-approximation K→Q_K.
It is monic with cokernel in C. Indeed every map K→T₀ with T₀ in
add T factors through a projective, since this holds on syzygies
of C by relative injectivity and passes to sums and summands. Append
a relative injective embedding K→T₀ with cokernel X in C. The resulting
map is monic and its cokernel is an extension of X by Q_K. By the
factorization just proved, K→Q_K is itself monic and the enlarged
cokernel splits as the desired cokernel plus T₀. Write ΔK for the
desired cokernel. It belongs
to R by the approximation property. Conversely for X in R the
cover sequence ΩX→P_X→X has a left add P-approximation as its first
map. These constructions induce inverse additive equivalences

    R/[P]  ≃  D/[P].

For detail, a map of cokernels lifts to a map of the presentations
by projectivity, with different lifts giving kernel maps differing
by a factorization through add P. A kernel map extends to the middle
terms by the approximation property, with the same uniqueness on
cokernels modulo add P. A factorization through add P on either end
can be lifted so that the induced map on the other end is zero.
The two operations therefore invert each other modulo add P,
and redundant approximation or cover summands affect only add P.

D is extension-closed in the exact structure on C given by Hom(−,P)
properness. For a proper sequence K₁→K₂→K₃ with ends in D, extend
the map K₁→Q₁ across K₂ and combine this extension with the map
through K₃→Q₃. This embeds K₂ in Q₁⊕Q₃ with cokernel X₂ an extension
of X₃=ΔK₃ by X₁=ΔK₁. Since R is extension closed, X₂ belongs to R.
The middle embedding is therefore a left add P-approximation and
K₂ belongs to D. Conversely the usual projective horseshoe for
any conflation in R gives a proper sequence of kernels in D, using
Ext¹(X₃,P)=0 to see properness. Indeed any map K₁→P extends over Q₁.
These are conflations of D since restricting an exact structure
to an extension-closed subcategory is exact.

A conflation of kernels just described splits if and only if its
corresponding conflation in R splits. Splitting in either category
gives splitting modulo [P] in the other by the additive equivalence.
A section modulo [P] of a deflation lifts to a section by correcting
the error through projectives in add P. This also shows, using
arbitrary projective presentations in place of the minimal ones,
that the syzygies of projectives of R are projective in D. The
horseshoe applied to a deflation from a projective in R now gives
a deflation from a member of one fixed finite additive class onto
each K in D, up to adding the projectives in add P. More explicitly,
for X=ΔK use K→Q_K→X as the last presentation in the horseshoe.
The middle kernel is a syzygy of a projective of R plus a projective
A-module. Thus D has a finite projective generator.

For functorial finiteness first take X in C. Embed it into T₀ in
add T with cokernel in C, and pull back a projective cover of T₀
along this embedding. The pullback is a submodule of the projective
with cokernel in C, hence in D. It gives a right D-approximation of X,
since maps from any D-object to T₀ extend across its presentation
into add P by relative injectivity of T₀.

For a left approximation take any module X and a left add P-
approximation a:X→Q with cokernel Z. Choose a left R-approximation
b:Z→Z' in mod A, available from the rigid perpendicular construction
in C and functorial finiteness of C. Lift the map Q→Z→Z' to a
projective cover of Z'. On X this gives a map c:X→ΩZ'. Then
(a,c) is a left D-approximation. In fact a map X→ΩY with Y in R
extends, after composing with the embedding in P_Y, over Q. The
resulting map Z→Y factors through b. Lift Z'→Y to the projective
covers. Subtracting the composite Q→P_(Z')→P_Y from the original
extension leaves a map Q→ΩY. This proves factorization, and the
objects ΩY and add P suffice by the presentations above.

Composing the right approximations with those for C proves both
finiteness assertions in mod A. Thus D is dualizing. Its finite
projective generator gives the required realization. The quotient
proposition applied to R and D yields δ(D)=δ(R), proving the theorem.

## Canonical implications

The entire syzygy category carries the original discrepancy, in
addition to the persistent Hom relations in the positive direction.
After [finite deletion](2026-12-26-115644-discrepancy-under-finite-additive-changes.md) of the projectives, all its remaining modules
are annihilated by J^(l−1) when J=rad A and J^l=0, since each embeds
into a sum of radicals of projectives. This does not give induction
on l. The new exact structure need not be the ordinary resolving
one over A/J^(l−1).
