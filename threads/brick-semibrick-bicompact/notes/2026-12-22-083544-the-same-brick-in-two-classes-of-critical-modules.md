# The same brick in two classes of critical modules

Date: 2026-12-22T08:35:44+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let I=[u,s] be a maximal interval avoiding functorially finite
points for a finite-dimensional E-finite algebra A. In mod A set

    f=s^⊥,         C=Sub N,

where N is the set of negatives at s, the nonzero objects
of f with all proper quotients in s. Thus C consists of
the finite modules embedding in members of N, and is additive.
Write L(C) and G(C) for the largest and least definable
categories with these finite submodules as in the
[fiber theorem](2026-12-22-082857-least-definable-categories-with-prescribed-finite-submodules.md). Also set ℱ=L(f).
For a critical module J of such a class let

    K(J) = intersection of the kernels of the nonsections
           from J to modules in the class.

Here a section is a split monomorphism. One may replace the
class by any other definable category with the same finite
submodules, by further embeddings. K(J) is nonzero.

## Passing to the extension closure

The extension closure of C is f, and

    G(C)=𝓜_I,                  G(f)=ℰ(I).                      (1)

These are disjoint minimal nonzero definable categories.
For f use the filtration by negatives. The first identity
is in the fiber theorem. For the second use the
[product theorem](2026-12-22-083136-wide-generation-and-products-of-split-injectives.md) and the fact that
W_I=s∩u^⊥ is the extension closure of the degree-zero
simples at s. Indeed W_I is Serre in the small heart at s
and a length category in degree zero, and it contains all
those simples by the [component description](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
Use [separation](2026-12-22-081025-two-hom-vanishings-force-first-extensions-at-every-torsion-pair.md) for disjointness.

In fact if X belongs to B_s(s), the category with
[pure shifted subquotients](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md),
then **every composite**

    X → J → Y,       J∈ℰ(s),   Y∈L(C),                          (2)

is zero. Here ℰ(s) consists of objects of ℱ with Ext¹ from f
zero, so in particular J may be any member of ℰ(I).

Take the [persistent extension](2026-12-22-081025-two-hom-vanishings-force-first-extensions-at-every-torsion-pair.md#a-nonsplit-sequence-that-persists-under-every-embedding)
0→U→E→V→0 between two negatives with every E→Y killing U.
Every U→J extends over E. Thus the composite kills all maps
from U into X. If it had nonzero ordinary image B, the kernel
would be a shifted subobject of X[1], as B∈ℱ. Hence B belongs
to B_s(s), with X→B pure epic. But then U embeds in B by the
finite submodule theorem, and this embedding lifts to X, a
contradiction. No pure-injectivity is needed in (2).

## The comparison of envelopes

Take any infinite almost torsion G at s with label I. Such a
G has G[1] simple and belongs to B_s(s). There is a critical
module J_G of ℱ with

    K(J_G) = G,               J_G ∈ ℰ(I).

More precisely work over A/sA as in the product theorem.
The large torsion-free class stays ℱ. The shifted simple
remains simple. Indeed the module tests for being almost
torsion depend only on ℱ, by the proper quotient test and
the cokernel condition for embeddings into ℱ. Take the
injective envelope of G[1] in that large heart. By the
product theorem it is J_G[1] for a critical module J_G of ℱ.
The cokernel is shifted, so J_G/G∈ℱ. Any map from J_G
to an object of ℱ nonzero on G is monic after shifting by
essentiality, hence is an ordinary monomorphism. It splits
by split injectivity. The quotient by G now proves the
assertion about K, and membership follows from (1).

Put M_G=PE(G), the ordinary pure-injective envelope. The
following are equivalent.

* G is absolutely pure in L(C), i.e. every embedding into
  a member is pure.
* M_G is split injective in L(C).
* M_G is critical there.

When they hold then M_G∈𝓜_I and K(M_G)=G. Indeed by the
fiber theorem it remains to show that the first condition
gives criticality with that kernel. A map M_G→Y∈L(C) nonzero
on G is monic on G by the proper quotient test. Thus it is
pure there, and the inverse on G extends to a map back
to M_G. Minimality of the envelope gives a splitting.
The quotient M_G/G lies in L(C) by purity, proving equality
of the kernel.

These conditions are realized, over countable fields, for
each simple in **any** of the embeddings with
[universal purity](2026-12-22-080558-making-all-embeddings-of-module-categories-pure-on-the-finite-submodule-class.md). In particular there
are |k|^ℵ₀ pairwise nonisomorphic G realizing both critical
modules, by taking, for example, a countable tensor product
of two-by-two matrix algebras over the center field.
Here one can take the simple direct limits of the standard
columns with transitions v↦v⊗w_i for a sequence of nonzero
column directions w_i. They are simple since any nonzero
vector generates every sufficiently late column. A nonzero
map between two limits forces equal directions eventually:
compare the images of one nonzero vector under the two
matrix actions on every later tensor position. Once its
image is in a fixed finite column, the annihilator of that
vector at each later position determines the direction.
There are |k|^ℵ₀ tail classes (repeat each digit infinitely
often). Full faithfulness and closure under shifted subobjects
and quotients give the desired simples.

For any two such G,H one has a surjection by restriction

    Hom_A(M_G,J_H) → Hom_A(G,H),

whereas every map J_H→M_G kills H. Indeed the socle of
J_H[1] in the indicated heart is H[1], and maps into J_H
extend along G⊆M_G by pure-injectivity. Use (2) in the
reverse direction. Moreover

    End_A(M_G)/rad ≅ End_A(G) ≅ End_A(J_G)/rad.

For each envelope restriction is defined on endomorphisms,
by the heart socle on one side and invariance of K on the
other (precompose any nonsection with an endomorphism of
an indecomposable pure-injective). A scalar on G extends
by the respective injectivities. An endomorphism with
nonzero restriction is a split monomorphism, hence invertible
by indecomposability. This proves the two identities.
