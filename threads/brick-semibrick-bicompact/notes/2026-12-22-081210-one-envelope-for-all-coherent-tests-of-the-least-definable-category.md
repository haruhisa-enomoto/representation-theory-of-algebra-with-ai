# One envelope for all coherent tests of the least definable category

Date: 2026-12-22T08:12:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [least definable category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
for an infinite label I=[u,s] of an E-finite algebra A
over **any** field k. Write ℙ=pp(𝓜_I) for the abelian
category of coherent tests modulo those vanishing on 𝓜_I.

## The result

On both ℙ and ℙᵒᵖ one has the following properties.

1. The category is Serre simple and has no simple objects.
   Any finite list of nonzero objects contains, in each
   object, arbitrarily many disjoint copies of a common
   nonzero object. For ℙ that common object can be taken
   to be Hom(N,−) for a negative label N at s, with
   arbitrarily large N. For ℙᵒᵖ use D P⊗− viewed in the
   opposite category, for a positive P at u.
2. In the ind-category all nonzero finitely presented objects
   have isomorphic injective envelopes. The common injective
   is superdecomposable and isomorphic to every nonzero
   summand of itself, with simple regular endomorphism ring
   modulo its radical.

Consequently 𝓜_I contains an ordinary superdecomposable
pure-injective with these self-similarity and endomorphism
properties. In (2) it is important that the field need not be
countable. We do not assume that morphism spaces in the Serre
quotient ℙ have countable dimension.

## A countable collection of spaces of maps

Serre simplicity follows from minimality by the
[Serre correspondence](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md). For the opposite
use elementary duality and the right version of the theorem.
It therefore suffices to treat ℙ.

For any object represented by an ordinary coherent test Φ,
write H_N=Hom(N,−). Consider in ℙ the following family
of maps into Φ, one space of maps per negative N:

    H_N → Φ        induced by elements of Φ(N).                 (1)

There are at most countably many N, and each indicated space
of maps has finite k-dimension, since Φ(N) is finite-dimensional.

Every nonzero subobject of Φ contains the image of a
**monomorphism** in (1). Indeed in the original category
lift the subobject to a subobject of Φ. For this standard
Serre quotient operation, represent its inclusion by a map
to a quotient by a killed subobject, take the image and pull
back. Apply the surviving element test of the least category
theorem to this lift. Composing its natural injection with
the inclusion gives precisely the required map. All H_N
are nonzero by the common core tests.

Given finitely many such monomorphisms with sources H_N,
choose a common arbitrarily large negative N′ satisfying

    Hom(N′,Y) ⊗_{End(N′)} N′ → Y      monic for Y∈s^⊥,

by [interpolation with bricks](2026-12-22-012045-varying-an-infinite-simple-with-its-finite-submodules-fixed.md#interpolating-with-bricks).
The assertion for arbitrary s-free modules follows by finite
submodules. For each given N the dimension of Hom(N,N′)
over End(N′) tends to infinity, by the positive normalized
Hom test on every cluster profile and the uniform bound
on the endomorphism dimensions of finite bricks. Take m
independent maps N→N′ over that division ring. They induce
a monomorphism H_{N′}^m→H_N on 𝓜_I: a linear relation with
entries in Hom(N′,Y) vanishes already in the displayed
tensor product on each vector of N. Expanding the entries
in a right basis then gives a left linear relation among
the chosen m maps. Thus (1) of the result follows.

## Matching the envelopes

Here is why the finite-dimensional **spaces** in (1) suffice.
First choose a simple S of Ind(ℙᵒᵖ) **receiving nonzero
maps from all H_Nᵒᵖ**. Enumerate the H_N. Start with the
first, and at each step take a nonzero common subobject
of the current term and the next object on the list.
This is possible by 1. On passing to opposites the system
has epic transitions and nonzero colimit. Otherwise the
map from the first object to the colimit would be zero,
hence already zero at a finite stage by finite presentation.
The colimit is a quotient of the first object and therefore
has a simple quotient S. This gives exactly the required
maps by composition from the enumerated objects.

Set

    L(X) = Hom_{Ind(ℙᵒᵖ)}(Xᵒᵖ,S),            D=End(S).

This left exact functor detects nonzero objects by (1) and
the choice of S. Each L(X) for X≠0 has infinite dimension
over D by the common direct sums in 1.

We recall the [matching argument](2026-12-22-070517-common-small-subobjects-and-one-injective-envelope-for-all-finite-presentations.md#a-simple-as-a-limit-of-epimorphisms).
Write S=colim A_iᵒᵖ with A_i∈ℙ and epic transitions on the
opposite side by dividing a finitely presented cover by
the directed family of finitely presented subobjects of its
kernel. The index set here need not be countable. Finitely
many D-independent vectors in L(X) can be represented at a
common sufficiently late stage by a monomorphism A_i^m→X.
Indeed the opposite map to S^m is epic by simplicity and
independence. The corresponding cokernels at finite stages
form an epic system with zero colimit, starting at a finitely
generated object. Thus one of them is zero. The vectors lie
in the image under L of this monomorphism by construction.
Likewise for independence modulo L(U) for a subobject U⊆X:
represent lifts at a stage using the same proof for X/U,
so the monomorphism into X remains monic modulo U.

To match two objects X,Y, we need only countably many vectors
in each L-space. For X=Φ fix for each N a nonzero vector
v_N∈L(H_N). Take the images of v_N under L applied to a
k-basis of the space (1), for all N. These countably many
vectors suffice, because if a directed union of subobjects
has their span in the union of the corresponding L-spaces,
it meets every nonzero subobject. Indeed any such subobject
has a nonzero finitely presented subobject by local coherence,
then contains the image of a monic f in (1). The nonzero vector
L(f)v_N lies in the indicated span, so left exactness applied
to an intersection proves the assertion. Make the same choices
for Y.

Starting with U=0 in X and similarly in Y, match these
countable lists one term at a time. Maintain that the
quotient L(X)/L(U) is nonzero. It is then infinite-dimensional,
since any one nonzero class lifts to a stage A_i→X monic
modulo U, contributing a copy of L(A_i). Take two independent
classes including the next requested vector if it is nonzero
modulo L(U). On both sides lift at a common stage as above.
Adjoin the first copy of A_i to each sum, reserving the second
to keep the invariant. This produces isomorphic essential
subobjects in Ind ℙ. The injective envelopes therefore agree.
The [absorption argument](2026-12-22-070517-common-small-subobjects-and-one-injective-envelope-for-all-finite-presentations.md#matching-essential-subobjects)
applies verbatim: any nonzero summand meets the original
object, hence contains a nonzero finitely presented subobject
and a copy of this envelope. This proves 2.

## Pure-injectives

For clarity apply 2 to Ind(ℙᵒᵖ). Its injectives identify
with the pure-injectives in 𝓜_I. Indeed an injective is
represented on ℙ by an exact functor to vector spaces.
Any such exact functor comes from evaluation at a module
in 𝓜_I: compose with the quotient from ordinary tests, take
the value at Hom(A,−) with its induced action, and compute
Hom(V,−) by a finite presentation of V, then all tests by
their presentations. Natural transformations are just module
maps by the same calculations. A pure inclusion of modules
gives a monomorphism of the corresponding objects since it
is injective on every test. Thus an injective gives a
pure-injective, by splitting the inclusion into the ordinary
pure-injective envelope, which stays in 𝓜_I. Conversely
embed the functor of a pure-injective into an injective.
The resulting module map is monic on every test, hence
pure, and splits. This proves the identification and the
last assertion.
