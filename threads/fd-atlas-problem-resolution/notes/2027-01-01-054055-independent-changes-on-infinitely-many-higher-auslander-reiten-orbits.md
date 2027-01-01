# Independent changes on infinitely many higher Auslander–Reiten orbits

Date: 2027-01-01T05:40:55+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. Let C be
an n-cluster tilting subcategory of finite right modules, n≥2.
Call an orbit cyclic if it is a cycle of indecomposables under
τₙ with no projectives or injectives. Here τₙ=τΩ^{n−1}.

**Theorem.** Suppose C contains infinitely many cyclic orbits.
There are countably many such orbits Dᵢ, disjoint from any
prescribed finite list in C, with the following properties.
Write P for what remains of C after deleting all the Dᵢ.
As usual we take additive closures and keep direct summands.

* P is functorially finite and n-precluster tilting.
* The n-cluster tilting subcategories containing P are given
  by **independent choices** in countably many triangulated
  categories, one with a finite n-cluster tilting object on
  each orbit. There are at least n disjoint alternatives on
  each orbit, and arbitrary simultaneous choices work.
* For n=2 there are **exactly two choices** per orbit. This
  describes every completion of P by a sequence of bits.
  Two completions differ in finitely many indecomposables
  exactly when their sequences differ in finitely many places.

In particular there are continuum many such subcategories,
even up to k-linear equivalence as additive categories. There
are also continuum many components for any notion of mutation
changing just finitely many indecomposables at a time. For
n=2 one may prescribe agreement with C on any finite list
of modules, including prescribed nonmembers. The latter
assertion also holds for higher n.

In particular this applies to **all** the actual infinite
2-cluster tilting examples in [Claim 107](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md)
and [Claim 109](2027-01-01-024349-infinite-two-cluster-tilting-over-rational-function-fields.md) over the fields where
they exist. In those stable categories τ₂ is the Serre
functor followed by [−2] and has finite order, as computed
in the respective proofs. Every nonprojective indecomposable
in C therefore lies in a cyclic orbit. This counts categories
with **both** approximation properties.

## Sources and method

We use [Iyama–Solberg](https://arxiv.org/abs/1608.04179v2),
arxiv-source.tex 845–877, 914–922, 1099–1133 and 1166–1313,
for higher translation, reduction by an n-precluster tilting
subcategory, the Serre functor and the correspondence for
n-cluster tilting. The single-orbit result for n=2 is due to
[Iyama–Yoshino](https://arxiv.org/abs/math/0607736v3),
source lines 1626–1651 and 1710–1745. In their terminology
mutation is suspension after passing to a subfactor category.

Our task is to separate infinitely many orbits *in all
suspension degrees* after a single reduction and to ensure
functorial finiteness on deleting them simultaneously. Avoiding
just direct irreducible arrows is useful for the second step.
For the first we separate the simple functors in all degrees
before taking the quotient.

## A locally finite relation

For X∈C use H(X)=Hom_A(X,−)|_C. Work in the abelian category
of all additive k-linear covariant functors on a skeleton of
C, with values in vector spaces. The representables H(X)
are projective. Write S_X for the simple top at an indecomposable
X, obtained by dividing out the categorical radical.

Each S_X has a resolution of length at most n+1 by finite
representables. Indeed take a left almost split map out of X
in modules and compose with a left C-approximation of its target.
For injective X use the projection onto X/soc X in the first
step. The composite X→V is left almost split in C and gives

    H(V) → H(X) → S_X → 0

with left kernel Hom_A(coker(X→V),−)|_C. Resolve this kernel
by successive left C-approximations of the module and then of
the cokernels. These maps are monic since C contains injectives.
After n−1 steps the remaining cokernel is in C by dimension
shifting and the perpendicular equality. Dually the analogous
contravariant simples have finite resolutions of the same form.
Pointwise duality on the latter resolutions gives injective
coresolutions of the covariant simples. The dual of a
contravariant representable is injective by dual evaluation,
and the dual of a contravariant simple is the covariant simple
at the same object, also for a nonsplit division algebra.

Join two distinct indecomposables X,Y if either

    Extʲ(S_X,S_Y) ≠ 0      or      Extʲ(S_Y,S_X) ≠ 0

for some j. This relation has finite neighborhoods. For the
first condition use the finite resolution of S_X and evaluation
on its finitely many terms. For the second use its finite
injective coresolution. In particular the same local finiteness
holds between finite orbits. Select the Dᵢ successively,
avoiding the neighbors of previous choices. For each nonmember
of C one wants to keep out, first reserve a witness in C to
one of the nonzero Ext tests, using the perpendicular equality.
Protect its indecomposable summands along with any prescribed
members when making the selection.

## Simultaneous deletion

Let P be as in the theorem. For each deleted X in Dᵢ, take
a minimal left almost split map in C. Every indecomposable
in its target is in P or Dᵢ. Indeed the target represents
the projective cover of rad H(X). A different type Y there
gives Ext¹(S_X,S_Y)≠0 by the defining sequence for S_X.
Here minimality can be checked by deleting redundant summands
in a finite representable epimorphism. Equivalently, every
endomorphism over that epimorphism is an automorphism.

Every map from X to an object in P factors through the almost
split map. Repeat on the components belonging to Dᵢ. Products
of sufficiently many radical maps within Dᵢ are zero by
nilpotence of the radical of the endomorphism ring of the sum
of those finitely many types. Thus finitely many composites
into P, combined into one map, give a left P-approximation of X.
The dual argument gives a right approximation. Equivalently use
the contravariant simple functors, with the two labels in Ext¹
exchanged by duality. Composing with C-approximations proves
functorial finiteness in modules.

Since P contains the projectives and injectives, is closed
under τₙ and its inverse, and inherits rigidity in degrees
1 through n−1, it is n-precluster tilting. Its reduction is

    Z = P^{⊥_{n−1}} = {}^{⊥_{n−1}}P,       U = Z/[P].

Here Z is Frobenius with ordinary short exact sequences,
projective-injectives P and stable suspension Σ. The Serre
functor on U is Σⁿτₙ. The image D of C, consisting of the
remaining Dᵢ in the quotient, is n-cluster tilting in U. All
these assertions and the correspondence with completions
are the Iyama–Solberg results cited above.

## Separating the orbits in all degrees

Fix i and X in Dᵢ. First remove **just Dᵢ**, calling the
resulting subcategory Pᵢ. The same proof gives its reduction.
Start with X⁰=X and use short exact sequences

    0 → Xᵃ → Pᵃ → X^{a+1} → 0            (a≥0)

from minimal left Pᵢ-approximations. All Xᵃ lie in Z(Pᵢ).
Use H also for the restriction of Hom_A(M,−) to C when M
is an arbitrary module. We have

    0 → H(X^{a+1}) → H(Pᵃ) → H(Xᵃ) → Fᵃ → 0.                      (1)

The cokernel Fᵃ vanishes on Pᵢ. Hence it has finite length
with simple factors labelled by Dᵢ, by evaluation on their
finite sum.

For any Y in another deleted orbit we prove, simultaneously
for all b≥0, that

    Extᵇ(H(Xᵃ),S_Y)=0.                                              (2)

At a=0 this is projectivity and evaluation. In (1), write I
for the image of the middle map. All Ext from Fᵃ to S_Y,
including Hom, vanish by orbit selection and finite length.
Thus the induction hypothesis gives Extᵇ(I,S_Y)=0 for all b.

The epimorphism H(Pᵃ)→I is right minimal by minimality of
the approximation and Yoneda. Therefore Pᵃ has no summand Y.
Indeed a nonzero projection H(Pᵃ)→S_Y would descend to I.
Otherwise the kernel of the epimorphism would map onto S_Y,
and projectivity of H(Pᵃ) would lift the projection to that
kernel. Subtracting this lift from the identity contradicts
right minimality.

Now H(Pᵃ) has zero Ext to S_Y in all degrees, including
zero, so (1) gives (2) at a+1. This completes the induction.

In particular every Pᵃ already belongs to P. The same exact
sequences therefore compute ΣᵃX in the simultaneous reduction U.
Every map Xᵃ→Y goes through Pᵃ because Y belongs to Pᵢ. Thus

    Hom_U(Σᵃ Dᵢ,Dⱼ)=0                   (a≥0, i≠j).

The other direction of shift follows in degrees 1 through n−1
by rigidity of D, and in degrees n and higher by the Serre
functor Σⁿτₙ, since τₙ preserves each Dᵢ. Hence all shifts
are orthogonal in both directions between distinct orbits.

## Taking arbitrary choices

Let Uᵢ be the thick subcategory of U generated by Dᵢ.
Then

    U ≅ ⨁ᵢ Uᵢ

as triangulated categories, with objects of finite support.
Indeed the orthogonality just proved persists under thick
closure and ensures that the finite sums form a thick
subcategory. Idempotents split since this stable category
is Krull–Schmidt. To see generation, take triangles on right
D-approximations. The first kernel term has vanishing first
extensions from D. Iteration adds another degree of vanishing
each time by rigidity. After n−1 steps the remaining object
belongs to D by the perpendicular equality.

Each Dᵢ is n-cluster tilting in Uᵢ, by the decomposition.
Taking n-cluster tilting subcategories in U is exactly taking
one in each Uᵢ, since Ext tests and approximations separate
componentwise and an object has finite support. On each
component one can use ΣᵃDᵢ for a=0,…,n−1. These are disjoint
on indecomposables by rigidity. For n=2 the Serre functor
followed by Σ⁻² acts transitively on each Dᵢ, so the cited
two-complement theorem gives precisely these two options.

Indecomposables outside P retain distinct labels on passing
to the quotient, by their local endomorphism rings. Thus the
choices give the stated comparison of finite differences.
Changing one orbit at a time for n=2 is exactly mutation
in the corresponding one-orbit reduction. In particular
each bit sequence can be reached as a coordinatewise limit
of finite changes, although a sequence with infinitely many
changes cannot be reached by a finite succession of them.

## Counting abstract categories

In each dimension there are only finitely many rigid modules
up to isomorphism. Over an algebraic closure use open orbits
as in the [rigid descent proof](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md).
Isomorphism after this extension reflects isomorphism. Descend
the isomorphism to a finite field extension of degree d and
restrict to get an isomorphism of d-fold sums, then cancel
by Krull–Schmidt. Hence the total set of possible labels is
countable. Each class modulo finite changes is countable,
and there are at most continuum many subcategories.

Any k-linear equivalence between two such n-cluster tilting
subcategories is induced up to isomorphism by a Morita
autoequivalence on the ambient module category. Indeed
categorical epimorphisms are ordinary epimorphisms, as an
injective cogenerator belongs to the subcategory. Categorical
projectives are precisely the ordinary projectives by using
ordinary projective covers. An equivalence thus identifies
the two copies of the category of finite projectives. The
corresponding Morita equivalence agrees on all objects and
maps by applying Hom from projectives.

Pass to a basic algebra. The sum of one of each indecomposable
projective is preserved up to isomorphism, so the action comes
from algebra automorphisms. The identity component of the
algebraic automorphism group over the algebraic closure fixes
every rigid isomorphism class. For each rigid module its orbit
under change of bases is open, so the preimage under twisting
of each isomorphism class attained by the component is open.
These disjoint open sets cover the connected component. There
are only finitely many components, giving a finite image on
the set of all rigid labels simultaneously, also over k by
reflection of isomorphism.

Consequently equivalence cannot reduce the cardinality below
continuum. This also holds after allowing both equivalence and
finite changes, since each resulting class is countable.
