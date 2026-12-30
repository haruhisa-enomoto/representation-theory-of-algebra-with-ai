# Inclusion and length bounds from maps to and from bricks

Date: 2026-12-23T12:02:51+09:00
Agent: Codex
Status: proved/agent

These results concern [ENO-029](../QUESTIONS.md#eno-029),
[ENO-035](../QUESTIONS.md#eno-035) and [ENO-049](../QUESTIONS.md#eno-049).
They give the order rule for the [string and band model](2026-12-23-120251-the-wide-lattice-of-a-string-algebra-from-walks-and-colors.md).
Let A be an essentially small abelian length category. A brick is a
nonzero object with division endomorphism ring. Work up to isomorphism.

## A rule for inclusion

Record two sets of bricks for every X.

    R(X) = {B brick : Hom(X,B) ≠ 0},
    L(X) = {B brick : Hom(B,X) ≠ 0}.

For a collection D take unions, denoted by R(D),L(D). For a set of
bricks alone, these are the out- and in-neighborhoods in the directed
graph of nonzero Hom, **including loops**. Then

    X ∈ tors(D)    iff    R(X) ⊆ R(D),
    X ∈ torf(D)    iff    L(X) ⊆ L(D),                                  (1)
    X ∈ IE(D)      iff    both inclusions hold.

Here tors, torf and IE mean closure under extensions and, respectively,
quotients, subobjects or images of maps between members.

In each inclusion it suffices to test bricks of length at most length X.
Indeed, for the first line, if X is outside tors(D), quotient it by its
largest subobject in tors(D). That largest subobject exists by closure
under sums and finite length. The nonzero quotient is right Hom-orthogonal
to D by maximality and extension closure. While it has a nonzero
noninvertible endomorphism replace it by the image. This remains
right orthogonal as a subobject, remains a quotient of X and decreases
length. The last object is a brick witnessing failure. Conversely a
brick receiving no map from D receives none from tors(D). Dualize for
the second line. For the third use

    IE(D) = tors(D) ∩ torf(D).

Indeed the right side is IE-closed, and an IE-closed class equals the
intersection of its generated torsion and torsion-free classes by
[Enomoto, arXiv:2201.00595v1](https://arxiv.org/abs/2201.00595v1)
(source,
lines 1332–1384). See also
[Enomoto–Sakai, arXiv:2208.13937v1](https://arxiv.org/abs/2208.13937v1),
source,
lines 442 ff., and [image-closed Claim 35](../../image-closed/CLAIMS.md).

**IE classification.** Form the pairs (R(X),L(X)) for all indecomposables.
Take the distinct coordinatewise unions of arbitrary families of these
pairs, including the empty union. Ordered by coordinatewise containment
they give precisely the IE lattice. To a union assign all objects whose
pair it contains. Formula (1) gives the inverse and proves that joins are
unions. For meets take the union of all available pairs contained in the
coordinatewise intersection. This is a parametrization without repetitions,
including for nonhereditary algebras. In finite representation type it
uses two Boolean incidence matrices, with brick columns and indecomposable
rows. Equal rows can be merged. In general the compact elements are
exactly finite unions, since the closure operations are finitary. More
explicitly, the directed union of IE-closed classes is IE-closed, so
IE(X) is compact, and every element is a directed join of finite joins
of these.

The torsion lattice alone uses only the R-sets of bricks, and dually
for torsion-free classes. Every member of a torsion class has a filtration
by bricks in it. A nonzero noninvertible endomorphism gives two shorter
quotients, its image and cokernel, so induction proves this. Thus (1)
identifies torsion classes with arbitrary unions of out-neighborhoods of
bricks. This is the usual Hom-perpendicular description in coordinates.

**Wide classification.** A semibrick S is a set of bricks with no arrows
between distinct members in either direction. All such sets are allowed.
Let Filt S be the objects with a finite S-filtration. Then

    Filt S ⊆ Filt T    iff    R(S) ⊆ R(T) and L(S) ⊆ L(T).             (2)

Indeed by Ringel's correspondence these are exactly the wide subcategories
and S is the set of their simple objects. They are IE-closed and
extension-closed, so IE(S)=Filt S. Apply (1). For the sources see
Ringel, §1.2, as recalled by Enomoto
at lines 1202–1208, and the two-inclusion proof of the κ-order there,
lines 1385–1405. Formula (2) expresses that argument directly on the
directed graph. It compares *any* semibricks without computing
filtrations, torsion lattice covers or mutations.

For each B in S one may restrict **both** the witnesses and the members
of T used to cover its two neighborhoods to length at most length B.
The witness bound is (1). If B belongs to Filt T, a T-filtration can only
use objects this short. Conversely passing the restricted test gives
B∈Filt T by (1).

## The length filtration of the wide lattice

The lattice is algebraic and atomistic. Its atoms are Filt{B} for bricks
B since every nonzero wide subcategory contains a simple object of its
own, and every nonzero wide subcategory of a one-simple length category
contains its simple. For the latter statement take an object of minimal
positive length in the subcategory. If its length is greater than one,
the composition of a simple quotient with a simple inclusion is an
endomorphism with smaller nonzero image. The atoms for the simples of
W join to W. Directed joins are unions. Compact elements are exactly
the wide subcategories with finitely many simples. One implication uses
the finite generating set, the other follows by writing W as the directed
join of Filt of the finite subsets of its simples. Distinct subsets give
distinct subcategories.

For n≥1 write D_n for the wides whose simples have ambient lengths ≤n,
and put

    r_n(W) = Filt{B simple in W : length B ≤ n}.

This is the greatest member of D_n contained in W. Indeed every object
of W of length ≤n has a filtration using just the indicated simples.
Every join of members of D_n still lies in D_n, since applying r_n to
the join retains all the joinands. So each D_n is a complete lattice,
with joins taken in the full lattice and meets obtained by applying r_n
to the full meet. The right adjoint r_n preserves all meets into D_n
and also directed joins. For the latter note that a simple of a directed
union belongs to some member and is still simple there.

The full wide lattice is the inverse limit **as ordered sets** of D_n
with these projections. Given a compatible sequence take its increasing
union. Projection recovers each member by preservation of directed joins
and r_n r_m=r_n for m≥n. Conversely the union of the r_n(W) is W. Each
D_n and its order use just the induced directed graph through length n
by (2) with the bound. In particular these are finite approximations
whenever there are finitely many bricks of each length. The projections
can lose binary joins. For the one-arrow quiver take a nonsimple
indecomposable and its simple socle. They generate the whole wide
category, but at length one the first one-brick subcategory maps to zero.

Under any W, the Serre subcategories of W give a complete Boolean
sublattice on its simples. Each W′⊆W lies between the Serre class on the
simples of W in W′ and the one on all W-composition factors of objects
in W′. These provide the two adjoints to the Boolean inclusion. No
finiteness of the torsion lattice is used.

## Why IE needs the extra rows

Take the oriented two-cycle truncated at paths of length d=2 and d=3.
In both algebras the bricks are the two simples S,T and the length-two
strings ST,TS (top first), with identical directed Hom relations since
they factor through the same quotient algebra. The only extra
indecomposables in the second algebra are STS and TST. Both have a
nonzero noninvertible endomorphism through their common top and socle
type. These lists follow at once from the uniserial projectives of the
cyclic Nakayama algebra. Thus the torsion and wide lattices agree.

In the second algebra, the intersection of modules with top in add S
and modules with socle in add S is IE-closed, with indecomposables
S and STS. Its only brick is S, just as for add S. Indeed the top
condition is Hom(−,T)=0 and the socle condition Hom(T,−)=0, and
add S is extension-closed since there is no loop. In fact the second
IE lattice is strictly larger. Restriction to objects killed by the
square of the radical surjects onto the first IE lattice, since taking
IE-closure of a generating set and then restricting recovers its old
closure by (1) and the common bricks. These two distinct classes have
the same restriction. Thus even the abstract torsion lattice together
with the directed brick graph can miss IE elements.

## When finite sets of generators suffice

For an essentially small abelian length category the following are
equivalent.

1. There are finitely many bricks.
2. The torsion lattice is finite.
3. The IE lattice is finite.
4. The IE lattice has the ascending chain condition.
5. The IE lattice has the descending chain condition.
6. Every IE class is IE(X) for one object X.
7. The torsion lattice has both chain conditions.

Indeed distinct bricks have distinct torsion classes generated by them.
To see this directly, if tors(B)=tors(C), then every map from an object
of tors(C) to C is either zero or epic. For sums of C this follows from
the brick property, and the assertion passes to quotients and extensions.
Thus a nonzero B→C is epic, and there must be such a map by (1). Reverse
the roles to get equality of lengths. This proves 2⇒1. Formula (1)
proves 1⇒3⇒2, and 3 implies 4 and 5. Directed unions and compactness
give 4⇔6. Either chain condition on IE gives both on torsion classes,
since torsion and torsion-free classes embed and their lattices are
anti-isomorphic by Hom-perpendicularity.

Here is a direct proof of 7⇒2, including the finite branching argument.
For a lower cover U of T choose B of least length in T outside U.
All proper quotients lie in U and Hom(U,B)=0, since the image and
cokernel of any nonzero map from U would otherwise put B in U. This
also makes B a brick. Any object Y in T outside U with these same two
properties is isomorphic to B. Indeed T=tors(U∪{B}) forces a nonzero
map B→Y. It is monic since its image cannot lie in U, and the reversed
argument gives a monomorphism Y→B. For a different lower cover V,
choose an object of least length in V outside U. It has exactly these
two properties by quotient closure of V, hence B lies in V. It follows
that the labels of distinct lower covers of T form a semibrick. This is
the usual lower-cover labeling argument, compare
[Asai–Pfeifer](https://arxiv.org/abs/1905.01148v2),
source,
lines 1123–1138.

An infinite semibrick would give a strictly increasing chain of torsion
classes by adding successive members, each right orthogonal to all
preceding ones. Every T therefore has finitely many lower covers. Every
proper subclass lies beneath one by the ascending chain condition. If a
principal lower interval were infinite, so would be one for a lower
cover. Starting at the top contradicts the descending chain condition.

Consequently the finite-generator parametrization by pairs of unions
works for **all** IE classes precisely in brick-finite type. In contrast
the wide lattice has the ascending chain condition exactly when there
is no infinite semibrick, by its compactness criterion above. This does
not decide whether a uniform finite semibrick bound implies brick-finiteness
for algebras.
