# Faithful self-extensions and the minimum size of a wild source

Date: 2026-12-23T16:53:39+09:00
Agent: Codex
Evidence: proved/agent

Let k be any field. Wild means the exact k-linear functor of Atlas
§2.2, preserving indecomposables and reflecting isomorphism classes.
Write s(A) for the number of simple classes. We use no separability
hypothesis. The source of a **full** exact embedding in this note
is assumed k-linear in the test of ranks. The [matrix list](2026-12-23-165339-matrix-and-geometric-lists-of-nagase-minimal-wild-algebras.md)
also treats unrestricted full exact embeddings.

## A matrix test on one indecomposable

For a unital matrix algebra R⊆End_k(U) (an arbitrary unital subalgebra),
choose three derivations ∂₀,∂₁,∂₂:R→End_k(U). These are k-linear and
satisfy ∂(ab)=a∂(b)+∂(a)b. For every square pair X,Y of the same
size over k compute two ordinary commutants.

1. E is the commutant of X,Y.
2. D is the common commutant, for a in a basis of R, of

       [ a⊗1     ∂₀(a)⊗1 + ∂₁(a)⊗X + ∂₂(a)⊗Y ]
       [  0                      a⊗1          ].

For a finite-dimensional algebra H write
`σ(H)=Σ mᵢ²` if its semisimple quotient has matrix sizes mᵢ over
its division rings. This is also the maximum number of matrix units
in a disjoint union of full matrix unit systems with nonzero diagonal
idempotents, including 1 by 1 systems. Indeed such systems survive
modulo the radical, and a size m system requires m copies of some
common primitive type. Allocating disjoint systems cannot exceed
the sum of squares. Conversely choose a complete primitive decomposition
of the regular module and isomorphisms among isomorphic summands.
Thus σ uses only finite systems of equations over k for a given input.

Require

    σ(D) = σ(E) for every pair X,Y of every positive size.         (1)

The following two statements explain why this test gives a source
of the entire list of minimal wild algebras.

* Every R passing (1) is wild.
* Every quotient-minimal wild algebra occurs **faithfully on one
  indecomposable U**, passing (1). One can further require the three
  derivations to be linearly independent modulo inner derivations.

For the first assertion the block matrices define a representation by
the derivation rule. Use two copies of 1⊗f on intertwiners f.
This functor is exact and faithful. For a finite module M, σ of
its endomorphism algebra is the sum of squares of its Krull–Schmidt
multiplicities. On indecomposable inputs (1) forces preservation
of indecomposability. On sums of two nonisomorphic indecomposables
the value 2 rules out merging the two images. This suffices by
Krull–Schmidt and proves also necessity of (1) for such a representation
embedding. The form of the matrices makes every image an extension
of two sums of the **same** module U, independently of X,Y.

## Obtaining a faithful indecomposable

Put L=k⟨x₀,x₁,x₂⟩/(all quadratic monomials). It is local and wild
by the triple (1,X,Y) acting from one copy of a vector space to
another, zero on the latter. Endomorphisms have common diagonal
commuting with X,Y and a square-zero off-diagonal ideal. For a
quotient-minimal wild algebra A, restrict a wild embedding to mod L
by Brenner's full exact embedding into the free two-generator
category (Atlas Theorem 2.12). Call this restriction F. The module
F(L) is faithful. Its annihilator kills all F-images by presentations,
and any nonzero annihilator would therefore give a proper wild quotient.

We need the **simple** at the source to give a faithful image too.
Here is an exact representation embedding H:mod L→mod L taking the
simple to a faithful module. Work first with the three-arrow Kronecker
quiver. Let N have maps (1,e₁₂,e₂₁) on two k² spaces. It has
endomorphism ring k and dim Ext¹(N,N)=5 by the hereditary Euler
formula. Choose independent classes η₀,η₁,η₂ and represent them
by triples of off-diagonal matrices D₀,D₁,D₂. As usual these are
taken modulo changes of the two splittings at the vertices, by
writing the matrix of an extension in triangular form.

Send a module (V;b₀,b₁,b₂) over L to the three maps

    N⊗1_V + Σ Dᵢ⊗bᵢ,

using the corresponding coordinates of the triples. This exact
functor is fully faithful. Let S=⋂ ker bᵢ. The result is an extension
of N⊗(V/S) by N⊗S with class Σ ηᵢ⊗b̄ᵢ, where bars denote maps
V/S→S. All maps from N land in N⊗S by the connecting map and joint
injectivity of the b̄ᵢ. Consequently morphisms preserve these indicated
subobjects. On the subobject and quotient their matrices are scalar
on N. Compatibility of the two extensions says, by independence of
the classes, exactly that the induced matrices commute with the three
b̄ᵢ between the relevant spaces. Choose arbitrary vector space
splittings to lift them to a map of L-modules. The difference still
to lift factors from the quotient into the subobject and also lifts
since End N=k. Faithfulness follows from the definition on maps.

The first Kronecker map is invertible, being the identity plus a
square-zero operator. Glue source to sink by taking their direct sum,
with the three maps now acting as radical generators. This preserves
indecomposables and reflects isomorphism classes by projection to
the two diagonal blocks as for (1,X,Y). The image of the simple
is faithful since the three maps in N are linearly independent.
This is H.

Now FH sends the simple to an indecomposable U. It is faithful
as an A-module, since any faithful finite L-module contains a copy
of L in a finite sum of its copies by evaluation on generators of
its vector space, and F is exact and F(L) is faithful. By presentations
FH is tensor by the image of L with its induced right action.
Exactness makes this right L-module projective, hence free. Choose
a free basis. The left A-action is a matrix over L,

    a ↦ R(a) + Σ ∂ᵢ(a) xᵢ,

with constant term the action on U, which identifies A with a subalgebra
of End_k(U). The linear coefficients are exactly derivations. Any
nonzero combination gives a nonsplit self-extension of U since the
corresponding two-dimensional L-module is indecomposable. Thus they
are independent modulo inner derivations. Applying the tensor functor
to (1,X,Y) proves (1).

## A rank formula using only filtrations

For a wild algebra A let r_k(A) be the minimum s(B) over all wild
algebras with k-linear full exact embeddings mod B→mod A. There is
a formula without quantification over B. In all quotients R of A
take faithful indecomposable U with derivations as above satisfying
(1). Regard U as an A-module. Then

    r_k(A) = min |S| over finite semibricks S with U ∈ Filt_A(S),

where the minimum includes the choices of R and U. A semibrick
consists of nonzero pairwise Hom-orthogonal modules each having
division endomorphism ring. Filt means a finite filtration by
members of S. The formula works also with R=A alone if A is
quotient-minimal wild.

Indeed reduce a minimizing B by quotients to a quotient-minimal
wild one. Its faithful module U₀ constructed above goes under the
full exact embedding to U with the same property for the image
algebra R=A/ann U. To see this use the tensor construction on the
composite functor from mod L sending the simple to U. Indeed the regular B
embeds into a finite sum of U₀, so ann U kills the image of B
and thus the whole functor.
The simple B-modules give the required semibrick.

Conversely if U has an S-filtration of length l, the representations
in (1) have Loewy length ≤2l inside W=Filt_A(S), by their displayed
extension structure. The subcategory of W of Loewy length ≤2l
is the module category of a finite-dimensional algebra with |S|
simples, fully and exactly embedded in mod A. The functor of (1)
lands there, so this algebra is wild. The following argument supplies
the finite-category assertion, including for nonsplit division rings.

## Finite truncations

W is an abelian length category with simples S, full and extension-closed
in mod A. For the kernel and cokernel assertion, any nonzero map from
a member of S to a filtered object is monic with filtered cokernel,
by induction on its target filtration and orthogonality. For a map
between filtered objects, restrict to the first simple in a filtration
of the source. A zero restriction reduces to the source quotient,
and a nonzero one permits cancelling that simple in both source and
target, proving the assertion by induction. The subcategory W_n of
objects of Loewy length ≤n is closed under W-subquotients and finite
sums, hence abelian with the same simples. Its Ext¹ between fixed
objects is a subspace of ordinary Ext¹, so finite-dimensional.

Here is a direct construction inside W_n. For each simple start with
P₁ that simple. Given Pⱼ take an extension Pⱼ₊₁→Pⱼ by a semisimple
kernel Kⱼ₊₁ representing simultaneously a basis over each End(Sᵢ)
of Ext¹(Pⱼ,Sᵢ). It is obtained by finite sums and pullback along
a diagonal. The boundary Hom(Kⱼ₊₁,Sᵢ)→Ext¹(Pⱼ,Sᵢ) is an isomorphism,
so the top stays simple and pullback kills every extension by a
simple. Stop if already projective.

Inductively Kⱼ₊₁=radʲ Pⱼ₊₁ and Pⱼ₊₁ has Loewy length ≤j+1.
Here radicals are internal to W_n, equivalently W. For j=1 this
is the top assertion. In general radʲ Pⱼ₊₁⊆Kⱼ₊₁ by the quotient.
If this were proper, push out by a simple quotient of Kⱼ₊₁ killing
radʲ Pⱼ₊₁. The new extension by a simple is nonsplit, but its
restriction to Kⱼ=rad^{j−1}Pⱼ is split. Indeed the new middle term
has radical power j zero and the inverse image of Kⱼ is its
(j−1)-st radical power plus the simple kernel, hence semisimple.
We used that epimorphisms carry radical powers onto radical powers
in a length category, immediate from the largest semisimple quotient.
This is impossible since restriction to Kⱼ is injective on Ext¹
by the preceding universal extension. This proves the induction.
At j=n there is no room for a nonzero new kernel, so each tower
ends with a projective. Vanishing against simples suffices for
projectivity by induction. The direct sum is a finite projective
generator by lifting along simple quotients. Its endomorphism algebra
is finite-dimensional, proving the assertion by Morita theory.

In the algebraically closed case a complete-algebra version is also
available in the [finite-semibrick model](../../brick-semibrick-bicompact/notes/2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md)
at agent evidence level. No complete-algebra theorem is needed here.
