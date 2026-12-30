# Relative projective and injective counts in global dimension two

Date: 2026-12-03T14:11:13+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check pending.

Write `p(ℰ)` and `i(ℰ)` for the numbers of isomorphism classes of indecomposable
projectives and injectives in the inherited exact structure of an extension-
and summand-closed subcategory `ℰ ⊆ mod A`. Modules are finite right modules,
and `n(A)` counts the simple A-modules up to isomorphism.

**Theorem.** Over `𝔽₂(q,H₁,H₂)` there is a three-simple algebra of global
dimension two and a subcategory ℰ with enough projectives and injectives and
`(p(ℰ), i(ℰ)) = (9,8)`. Over each characteristic-zero field, one fixed
three-simple algebra of global dimension two has such subcategories with
counts `(50,50+r)` for every finite `r ≥ 0` and `(50,ℵ₀)`. All these
ambient algebras are connected and split basic, with radical cube zero.
Finite counts give a finite Ext-progenerator or Ext-injective cogenerator
by taking the direct sum of one representative of each type.

Global dimension two is the least possible for either phenomenon. Moreover,
if ℰ is resolving over an algebra A of *any* finite global dimension and has
enough injectives, then `p(ℰ) = i(ℰ) = n(A)`. This answers both versions of
[SOP-020](../QUESTIONS.md#sop-020) and the existence question in
[SOP-021](../QUESTIONS.md#sop-021).

## Passing to a three-simple algebra

For a nonzero finite-dimensional k-algebra B put

    A = [ k   B   B ]
        [ 0   k   B ]  ⊆ M₃(B),
        [ 0   0   k ]

where the diagonal entries are scalar multiples of the unit. Neeman, Ranicki
and Schofield used this triangular algebra with the vertex order reversed.
The module embedding below is the one in auslander-questions:34.
[Neeman–Ranicki–Schofield, v2 TeX lines 861–877 and 1023–1025](https://arxiv.org/abs/math/0205034v2) ·
[Three-layer embedding](../../auslander-questions/notes/2026-09-11-231611-three-layer-reduction-and-the-self-injective-boundary.md)

The radical consists of the strictly upper triangular matrices. Its cube is
zero and the quotient is k³. Put
`h = dim_k B` and denote the three indecomposable right projectives, in
diagonal order, by P₀, P₁, P₂, with tops S₀, S₁, S₂. Then P₂ = S₂ and
`rad P₁ ≅ P₂^h`. The projective cover `P₁^h → rad P₀` is an isomorphism at
vertex 1. At vertex 2 it is the multiplication map `B ⊗ₖ B → B`. Its kernel
is `P₂^(h²−h)` inside the radical of the cover. This computes the minimal
resolution of S₀ and gives `gl.dim A = 2` when `h > 1`. The two nonzero
successive off-diagonal blocks connect all three vertices.

Send a B-module X to the row module `F(X) = (X,X,X)` restricted to A.
Using the matrix units, put `u = 1_B E₀₁` and `v = 1_B E₁₂`. They act as identities between
successive vertex spaces. Conversely, if u and v act as isomorphisms,
use them to identify the three spaces. The identities
`(bE₀₁)v = u(bE₁₂)` and `(bE₀₁)(cE₁₂) = (bcE₀₁)v` give one unital right
B-action on the common space. A morphism of two such modules is exactly
a B-linear map on that space. Kernels, cokernels and short exact sequences
are computed vertexwise. In a short exact sequence whose end terms have
invertible u and v, the two maps are invertible on the middle term as well.

Thus F is an exact equivalence onto a wide, summand-closed subcategory.
For every extension- and summand-closed `𝒞 ⊆ mod B`, its essential image
`F(𝒞)` is extension- and summand-closed in `mod A`, with precisely the
transported short exact sequences. In particular F preserves and reflects
indecomposability, relative projectivity and injectivity, and the existence
of the required generating epimorphisms and cogenerating monomorphisms.

## The two examples

For the finite pair take B to be the opposite of the eight-simple algebra
Λ in OpenAI's Auslander–Reiten counterexample over `k = 𝔽₂(q,H₁,H₂)` with
algebraically independent parameters. A nonprojective indecomposable
summand N of the source module, viewed as a right B-module, satisfies
`Ext_B^{>0}(N,N ⊕ B) = 0` by additivity. [Source theorem, frozen TeX lines 26–38](https://github.com/openai/math/blob/7ef5c0cc5ca4b0e072b7a050fca09ab24bc6fa3a/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/build/01-introduction.tex#L26-L38)

Put `G = B ⊕ N` and take `𝒞 = {X : Ext_B^{>0}(G,X) = 0}`. This subcategory
is closed under extensions and summands, and G belongs to it. For X in 𝒞
take a map `G^m → X` with components a k-basis of `Hom_B(G,X)`. It is
surjective because G contains B. Surjectivity on `Hom_B(G,−)` and the
long exact Ext sequence put its kernel in 𝒞. Thus G is an Ext-progenerator.
Every X embeds in a finite injective B-module J. Both J and the cokernel
belong to 𝒞, the latter by dimension shifting. Thus the k-dual of the left
regular B-module is an Ext-injective cogenerator. Splitting these sequences
for relative projectives and injectives shows that their additive categories
are exactly `add G` and `inj B`. This gives nine projective types and eight
injective types, which F takes to the same counts in `mod A`. The
perpendicular-category argument also appears for symmetric algebras in
[Enomoto's answer to Q5](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules).

In characteristic zero, use the opposite of the 50-simple symmetric algebra
from enomoto-questions:38. Over this *same* source algebra, the resolving
closures in Corollaries 3 and 4 have the regular module as Ext-progenerator.
Their indecomposable relative injectives consist of the 50 projectives and
the chosen nonprojective modules, with enough injectives for a finite choice
and for the full countably infinite family. Applying F to each closure
gives the asserted counts over the same A. The short exact sequences suffice
for this conclusion, without any comparison of ambient higher Ext groups.
[Source construction, Corollaries 3 and 4, proved/agent](../../enomoto-questions/notes/2026-12-03-114042-infinitely-many-orthogonal-self-orthogonal-modules-and-eno004.md)

## The hereditary and resolving cases

For an exact category ℰ with enough projectives and injectives, suppose every
object has a finite projective resolution and a finite injective coresolution
in ℰ. Then

    K₀^split(Proj ℰ) ≅ K₀(ℰ) ≅ K₀^split(Inj ℰ).

Indeed, the alternating sum of a finite projective resolution inverts the
map induced by inclusion. Comparison of resolutions gives independence of
the resolution, and the horseshoe construction gives additivity on short
exact sequences. The injective argument is dual. In our Krull–Schmidt
categories each split group is free on the indecomposable types, including
when there are infinitely many. Its rank therefore gives `p(ℰ) = i(ℰ)`.

Suppose first that `gl.dim A ≤ 1`. For any X in ℰ choose a short exact
sequence `0 → K → P → X → 0` in ℰ with P relatively projective. For every
Y in ℰ, extension closure gives `Ext¹_A(P,Y) = 0`. The ambient long exact
sequence and `Ext²_A(X,Y) = 0` give `Ext¹_A(K,Y) = 0`. Thus K is relatively
projective. Dually, every object has an injective coresolution of length at
most one in ℰ. The rank equality applies, so a finite Ext-progenerator also
forces finiteness of the injective count.

Finally suppose `gl.dim A = d < ∞` and ℰ is resolving. It contains the
ambient projectives and all syzygies of its objects. Hence ambient
projective resolutions compute its intrinsic Ext groups, and its relative
projectives are exactly `proj A`. Given enough injectives, take d successive
injective embeddings in ℰ starting at Y. For the last cokernel C one has
`Ext¹_ℰ(X,C) ≅ Ext^{d+1}_ℰ(X,Y) = 0` for every X in ℰ (take C = Y if
d = 0). This gives an injective coresolution of length at most d. Both
split groups consequently have rank `n(A)`.
