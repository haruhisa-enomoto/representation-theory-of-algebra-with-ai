# Actual extriangulated roofs: a cancellation lemma and the remaining orientations

Constructing author: `/root/paper_candidates`, 2026-09-27.
Status: `proved/agent` local cancellation lemma and bounded unsuccessful
realization attempt. Not independently audited or owner-checked. No claim of
resolution of GNP Conjecture 5.41.

This continues the author's finite exact-diagram countermodel. It does not
inspect another agent's argument.

## Why the literal countermodel cannot simply be realized

The earlier countermodel imposes exact sequences

    0 -> G(a_j) --u_j--> G(b_j) -> 0,

thereby creating inverse horizontal maps. Suppose an attempted actual
realization imposes such a condition in degree zero on the entire bifunctor
Hom_C(-,-), with u_j induced by a fixed morphism u:A->B. Then
Hom_C(X,u) is invertible for every X. Yoneda makes u itself an isomorphism.
Its inverse is therefore already a horizontal operation in the original
operation category. The long localized paths would then already be raw
paths, subject to the positive-extension vanishing bound.

Thus that literal uniform realization is impossible. An actual example
would have to make u invertible only in selected negative degrees, owing
to the vanishing of suitable terms of its conflation sequence, while
retaining a noninvertible map in degree zero. Such degree-dependent
inverses are exactly where the earlier abstract calculation gives no
extriangulated realization.

## A genuine cancellation supplied by positive long exact sequences

Let C be an extriangulated category with E^(n+1)=0, where n>=1. Let F be
any mixed-compatible bivariant delta-functor with the prescribed positive
extensions. For a positive extension theta in E^n(A,Z), write theta_# for
its n-fold covariant connecting operation

    F^d(X,A) -> F^(d+n)(X,Z).

These operations are well defined by the positive Yoneda action. Fix a
conflation

    A --u--> B --v--> C.

### Inverse inflation in the covariant variable

Every theta in E^n(A,Z) is the restriction u^*(theta_tilde) of some
theta_tilde in E^n(B,Z). Indeed, the positive long exact sequence contains

    E^n(B,Z) --u^*--> E^n(A,Z) -> E^(n+1)(C,Z)=0.

Naturality of connecting operations gives

    theta_# = theta_tilde_# F^d(X,u).

Consequently, whenever F^d(X,u) is invertible, the localized operation

    theta_# F^d(X,u)^(-1)

is the raw operation theta_tilde_#. The conclusion holds pointwise at a
pair (d,X); no assertion that u itself is invertible is needed. It also
holds as a natural transformation whenever F^d(-,u) is naturally
invertible. Different lifts have the same action on this domain, since
the displayed naturality identity and invertibility determine that action.

### Inverse deflation in the contravariant variable

Dually, every theta in E^n(Z,C) lifts along v to some theta_tilde in
E^n(Z,B), because

    E^n(Z,B) --v_*--> E^n(Z,C) -> E^(n+1)(Z,A)=0.

Whenever the contravariant horizontal map
F^d(v,Y):F^d(C,Y)->F^d(B,Y) is invertible, the composite of its inverse
with the n-fold operation for theta is the n-fold raw operation for the
lift theta_tilde. Again this is an exact naturality identity.

These are actual consequences of the extriangulated positive extension
long exact sequences, whose construction uses ET3/ET4. They are stronger
than raw operation nilpotence: they eliminate particular inverse
horizontal arrows after a positive block of length n.

## The orientations not covered

For an inverse deflation in the covariant variable, the analogous claim
would require an arbitrary theta in E^n(B,Z) to descend along v. The
relevant exact sequence is instead

    E^n(C,Z) --v^*--> E^n(B,Z) --u^*--> E^n(A,Z).

The obstruction is u^*(theta), a class in degree n, not n+1. Finite
positive global dimension n does not force it to vanish. There is the
dual obstruction for an inverse inflation in the contravariant variable.

The obstruction can be nonzero even in an ordinary hereditary module
category: use a split conflation A->A direct-sum C->C and a nonzero
class in Ext^1(A,Z), extended by zero on C. This observation only
disproves unconditional lifting of extension classes in this orientation.
It is not a counterexample to equality of their induced operations on a
particular negative F-term: those operations may vanish for other reasons.

What is missing is a theorem that the obstructions act trivially on the
specific negative groups on which the horizontal map becomes invertible,
with sufficient uniform control to commute and eliminate all such roofs.
The mixed square permits interchanging the two positive connecting
families. It does not by itself supply the absent lift of an extension
class in the displayed sequence.

## Restrictions on an actual counterexample search

The normalization in the existence hypothesis of Conjecture 5.41 rules
out a straightforward construction in any category with enough projective
objects or enough injective objects: the dimension-shifting argument in
the companion note already proves the 2n bound in either case. Standard
finite windows A*A[1]*...*A[n] in perfect dg categories have both and
therefore cannot implement the proposed violation while satisfying the
normalization.

Ordinary exact categories also do not implement this route: their
terminal negative extension is zero. Merely placing an exact category in
a triangulated category with extra negative morphisms does not identify
those ambient groups with the terminal negative functor required by the
conjecture.

This bounded pass produced no topological extriangulated realization of
the finite countermodel and no proof that all its possible replacements
vanish after 2n. Its concrete output is the two-orientation cancellation
lemma and the precise remaining degree-n obstruction. No mathematical
computation, new source acquisition, data output, canonical edit, or
manuscript edit was made.

## Source locator

The controlled source is
`references/items/arxiv/2103.12482v1/source/Extensions_in_extriangulated_categories-arXiv.tex`.
The ET3/ET4 axioms occur at 633–705; positive extension long exactness is
developed in Section 3. The existence normalization and target are at
3374–3382. The published mixed-square correction is preserved in the
preceding GNP source/reduction records. No additional literature theorem
is used in the new cancellation calculation.
