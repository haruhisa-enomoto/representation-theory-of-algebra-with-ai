# Least definable categories with prescribed finite submodules

Date: 2026-12-22T08:28:57+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent for the deductions. No independent audit or owner check.

Let A be an artin algebra. Use left modules. For a class 𝒟
of modules let sub 𝒟 be the finite modules embedding in finite
sums of members. Let C be an additive submodule-closed
subcategory of mod A, and write

    L(C) = {Y∈Mod A : sub Y ⊆ C}.

By [Krause–Prest](https://arxiv.org/abs/1112.0799v1)
(source arxiv-source.tex, lines 344–374, 392–405 and 558–607),
L(C) is the definable closure of C. The map sub from definable
categories to such C is a quotient of ordered sets with L as
right adjoint. Here we give the other end of **each fiber**.
This does not make that endpoint monotone in C.

## The interval

There is a least definable category G(C) having sub G(C)=C.
In fact

    sub 𝒟=C   ⇔   G(C) ⊆ 𝒟 ⊆ L(C)                              (1)

for definable 𝒟. The following give G(C).

* Take the definable closure of the split injectives of L(C),
  i.e. the modules in L(C) for which every embedding in another
  member splits. It suffices to take the critical indecomposables.
* Take the vanishing locus of all coherent covariant tests Φ
  such that

      for every X∈C there is an embedding X→X′ in C
      with Φ(X)→Φ(X′) zero.                                      (2)

  Moreover (2) holds for **every** test vanishing on G(C).
* Take the definable closure of the modules Y∈L(C) whose
  embeddings into members of L(C) are all pure. Every module
  of L(C) embeds into such a Y, even with cardinal at most
  the maximum of the original cardinal, |A| and ℵ₀.

Both the split injectives and the critical points are **identical**
throughout the fiber, computed in the respective categories.
Consequently sub 𝒟=sub 𝒟′ iff the critical points coincide,
equivalently iff the split injectives coincide.

For (1) use [Angeleri Hügel–Herzog–Laking](https://arxiv.org/abs/2205.11883v2),
Simples_in_a_cotilting_heart_final.tex lines 891–913 and
930–955. In any definable category each object embeds into
a product of critical modules, and each critical module is
split injective there. These are results about arbitrary
definable categories, independent of the cotilting hypothesis
in their Theorem A.

If sub 𝒟=C then **every** X∈L(C) embeds in a member of 𝒟.
Take an ultraproduct of embeddings of its finite submodules
into members of 𝒟, using an ultrafilter containing the upper
sets of each finite submodule. More explicitly send each
element to the class of its images, using zero where it is
undefined. This gives the desired embedding by finitary
linearity and injectivity. Thus every split injective of
L(C) belongs to 𝒟. Conversely if J is split injective in 𝒟,
compose any embedding into a member of L(C) with a further
embedding into 𝒟. This proves equality. The asserted least
category follows, using finite length to replace an embedding
of a finite module into a product by finitely many coordinates.

Here is the detail for critical points. A critical module J
has a nonzero element x such that any map from J nonzero
on x with target in the category is a split monomorphism.
Indeed take x in the kernel of a nonmonic left almost split
map in the pure-injectives, using the target's pure-injective
envelope. Conversely this element property makes J split
injective, hence pure-injective. Also it is indecomposable,
by the summand projections. To get the required left almost
split map, take the product of maps out of J to members of
the category killing x, with targets of cardinal at most
max(|J|,|A|,ℵ₀), up to isomorphism. Follow this map by the
pure-injective envelope of the product. It is nonmonic.
Every nonsection to a pure-injective factors through it:
first take a pure submodule of the target of the indicated
size containing the image, then use the projection and
pure-injectivity. Such a small pure submodule is obtained by
successively adjoining solutions of solvable finite systems.
The element property is unchanged on passing between 𝒟
and L(C), by the same further embeddings.

## Coherent tests and persistence under embeddings

A coherent test is presented by a map between representables
Hom(V,−) with V finite. We use its extension to all modules.
It commutes with products and filtered colimits, hence also
ultraproducts. Its values on finite modules have finite length
over the commutative artin base.

If Φ vanishes on G(C), embed X in a member of G(C) and take
a finite enlargement killing generators of Φ(X). Conversely,
given (2) and a split injective J in L(C), take a finite
X⊆J. For all finite Z⊆J containing X choose embeddings
as in (2) for Z. The ultraproduct construction gives an
embedding J→Y in L(C) killing the image of Φ(X). By splitting
that image was already zero. This proves the second description.
Equivalently Φ is nonzero on G(C) iff **some element** of
some Φ(X) survives every embedding of X in C. To see this
choose an embedding minimizing the length of the image of
Φ(X) and use any nonzero element in that image.

For the third description call Y absolutely pure in L(C)
when each indicated embedding is pure. This means that
each induces injections on all coherent tests by the finite
equations criterion. For a direct verification, a lifting
problem for a finite system with parameters is a map V→Y
to be factored through a given V→W of finite modules.
Its obstruction is an element of coker(Hom(W,−)→Hom(V,−)).
The preceding ultraproduct proof therefore puts Y in G(C).

Starting at any X∈L(C), enumerate all elements of the values
of a set of representatives of coherent tests on X. For each
in turn take an extension inside L(C) killing that element
if still possible. It suffices to add a finite set of generators
to the current module, by the presentation of the test. Use
unions at limits and repeat the whole process on each new
round, for ω rounds. The result has the stated cardinal bound.
Every element of a test on the union comes from some round,
and one killed in an extension would already have been killed.
Thus the union is absolutely pure in L(C).

Equivalently, Y is absolutely pure in L(C) iff every nonzero
element of every Φ(Y) comes from a finite submodule on which
it already survives **all** embeddings in C. If this persists
at a finite stage, vanishing under a larger embedding would
have a finite witness. In the other direction use the
ultraproduct argument on all larger finite parts. Also Y is
absolutely pure in L(C) iff its ordinary pure-injective
envelope is split injective there. For necessity restrict any
embedding of the envelope to Y. Purity extends the inverse
on Y to a map back to the envelope. Use minimality. For
sufficiency push an embedding of Y out along the envelope
inclusion. The pushout belongs to L(C) since it is a pure
extension of two members. Splitting there proves purity of
the original embedding.

## Minimal infinite subcategories

If C is minimal among infinite additive submodule-closed
subcategories, then G(C) is minimal nonzero definable and
contains no nonzero finite modules. It is the **only**
minimal nonzero definable category in L(C) with that
property. More precisely, for any nonzero Y∈L(C) with no
nonzero finite direct summand,

    sub Y=C,                  G(C) ⊆ Def Y.                     (3)

For the first assertion about finite modules use
[Ringel, Theorem 2(b)](https://arxiv.org/abs/1009.0864v1)
(arxiv-source.tex lines 111–140). Every object of C embeds
in an indecomposable of arbitrarily large length in C, by
first adding sufficiently many copies. For each finite
indecomposable V the coherent simple test
Hom(V,−)/rad(V,−) therefore satisfies (2). Here coherence
uses a left almost split map, using V→V/soc V for an
indecomposable injective. This rules out every nonzero
finite module in G(C).

If sub Y were of finite type, Y∈L(sub Y) would be a sum
of finite modules by the finite-type observation of
Krause–Prest, lines 690–698. Otherwise minimality gives
(3), using sub Def Y=sub Y. Apply (3) to members of G(C)
and of any other candidate to obtain both assertions.
In particular different minimal infinite C give disjoint
minimal categories, and every infinite additive submodule-
closed class yields at least one by Ringel's Theorem 1.

## Application to E-finite algebras

In the notation of the [two finite lists](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
over a finite-dimensional E-finite algebra, take C=Sub N
at an infinite label I. Then G(C)=𝓜_I, since the latter
is a minimal nonzero definable category with that sub.
Dually it is the least category for the prescribed finite
quotients Fac P. In particular it is generated by the
critical modules of L(C) over arbitrary fields. Every
nonzero absolutely pure module in L(C) belongs to 𝓜_I.
We have not assumed that Sub N is minimal infinite in
Ringel's sense.
