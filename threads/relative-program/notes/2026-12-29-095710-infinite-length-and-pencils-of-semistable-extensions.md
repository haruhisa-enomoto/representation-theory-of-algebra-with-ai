# Infinite length at a weight and pencils of semistable extensions

Date: 2026-12-29T09:57:10+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take finite right modules over a finite-dimensional algebra over a
field k. For an integral weight x, write t,T for the strict and weak
positivity conditions on nonzero quotients, F for nonpositivity on
submodules and J for the category of semistables, the objects of F
of weight zero. Use the HRS tilt H=F[1] ∗ t.

**Theorem.** Over an algebraically closed field H fails to have
finite length if and only if there are U,V with x[V]>0 and a
two-dimensional subspace of Ext¹(V,U) all of whose nonzero
elements have middle term in J.

Over an arbitrary field the criterion is that for some fixed
positive d there are subspaces as above of arbitrarily large
finite dimension with x[V]=d, allowing U and V to vary.

In the forward direction one can take V in t and U in F with
V and U[1] representing the same simple of H/J[1]. If this
quotient has just one simple and x is primitive then d=1.

## From extensions to infinite length

Write Q:H→L=H/J[1]. By the [length criterion](2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md)
L is length with finitely many simple types, H is length exactly
when L is Hom-finite, and x measures a positive integral size on L.

In any given family of nonzero extensions

    0 → U → Y → V → 0,            Y∈J,          x[V]=d>0,

we have U∈F and V∈T. Pull back along tV→V. The middle term stays
in J since it is the kernel of Y→V/tV between semistables. Thus
the ordinary connecting morphism tV→U[1] becomes an isomorphism
in L, since its cone is this new middle term shifted by one.
This linear construction sends every nonzero member of the subspace
to an isomorphism between objects of size d.

If H is length, all such spaces of maps have bounded dimension
for fixed d by composition series. Over an algebraically closed
field even two independent such maps are impossible. Divide by
one of them and use that in a finite-dimensional k-algebra some
scalar translate of any element is a nonunit.

## Finding both representatives

Suppose H is not length. Take a simple s of L with infinite-dimensional
endomorphism ring. A representative can be taken in t or F[1]. In the
torsion decomposition of any lift in H exactly one term survives.

First obtain a representative in t. If we have only a representative
U[1] with U in F, choose U of least ordinary length. Then U[1]
has no nonzero J[1]-subobject since its quotient would still be in
F[1] and give a shorter representative. By the Serre quotient formula
some proper subobject B of U[1] has quotient in J[1], since otherwise
End_L(s) would already be finite-dimensional. If H⁰B=0 this again
gives a shorter representative by ordinary cohomology. Thus H⁰B
is nonzero in t, and its image in L is s because it is a quotient
of B in H.

Now choose V of least ordinary length in t representing s. It has
no nonzero J[1]-subobject. Some endomorphism of s cannot be represented
by an endomorphism of V in H, so take a fraction

    V ← B → V

in H with the left arrow monic and cokernel in J[1]. Then B∈t and
the left arrow is an ordinary epimorphism with kernel R∈J. The right
arrow restricts to a nonzero map R→V, since otherwise it factors
through the left one.

**This map R→V is surjective.** Its image I belongs to T. If V/I
is nonzero, V→V/I is nonzero in L since the target is in t. Its
image under Q is therefore monic. Thus tI=0 since tI→V would also
survive if tI were nonzero. Hence I∈J, so V→V/I is an isomorphism
in L, contradicting minimality of V. This proves the assertion.
The kernel U of R→V belongs to F and the resulting extension gives
QV≅Q(U[1]).

## The pencil

Choose any finite number of linearly independent maps QV→Q(U[1]).
By the Serre quotient formula we can represent all of them on a
common subobject of V and a common quotient of U[1], unchanged in
L. These still belong to t and F[1] respectively. Rename them
V and U[1]. Every nonzero combination is monic in H since its
kernel belongs to J[1] and V has no such nonzero subobject. Its
cokernel is in J[1]. Hence the corresponding ordinary extension
has middle in J by cohomology. Here d=x[V] is the size of s,
independent of the number of maps chosen. If s is the only simple,
d divides every coordinate of x by alternating cohomology.

This proves the theorem. It also gives invariance of finite length
under ordinary duality and sign reversal. Dualize the extensions
using x[U]=−x[V]. In the [application to Lemma 2](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md)
the representative of each sign already follows from the uniqueness
of the simple and the presence of both signs, so the argument in
§2 for finding both representatives can be omitted there.

## Lifting through a semistable category

For the [two endpoints argument](2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md#induction)
over an algebraically closed field, the internal induction can now
be checked by keeping one pencil. Let w be an internal passing ray
with a tilt of infinite length. Take the pencil just constructed.
Impose semistability of **all** its middle terms as well as the
finitely many tests for the sign condition. This uses finitely
many inequalities since the middle terms have a fixed composition
vector. An extreme lift with nonzero restriction passes the ambient
sign test by the same active equations. The pencil remains independent
since the internal category is full and extension-closed. Hence the
ambient tilt also has infinite length, a contradiction.

Over an arbitrary field the same reasoning works with a sufficiently
large finite-dimensional subspace. Under the induction hypothesis
each ambient passing ray is an old extreme ray. There are finitely
many, and on any one restricting to a positive multiple of w the
size of V is fixed independently of the subspace. Take the dimension
larger than all the corresponding bounds on spaces of maps in L.
