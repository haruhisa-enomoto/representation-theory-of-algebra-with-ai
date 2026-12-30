# Periodic syzygies with exponentially growing Auslander–Reiten translates

Date: 2026-12-16T12:49:05+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let k be any field, p≥1 any integer. Use the [sphere construction](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md)
with the original one-step embedding F of A-mod. Write T₀ for its
multiplicity matrix and λ for its Perron eigenvalue. Write d for the
shift before adding the sphere dimension p+1. Choose d sufficiently
large with d≡1 mod p.

**Theorem.** There is a connected split basic finite-dimensional
algebra R' over k with finite left and infinite right regular injective
dimensions and, for each simple S_i of A, an infinite sequence of
pairwise nonisomorphic indecomposable nonprojective Gorenstein-projective
left R'-modules G_{i,m}, m≥0, with the following properties.

1. Every G_{i,m} has least syzygy period p, as an ordinary module.
2. In the exact category of finite Gorenstein-projectives, there is
   an almost split sequence ending at G_{i,m} and starting at G_{i,m+1}.
   Its triangle is Auslander–Reiten even in the full singularity
   category. There is no almost split sequence starting at G_{i,0}
   in this exact category, and no Auslander–Reiten triangle starting
   there in the singularity category.
3. For constants 0<c≤C independent of i,m,

       c λᵐ ≤ dimₖ G_{i,m} ≤ C λᵐ.

4. The Gorenstein-projectives are not covariantly finite among finite
   left modules. The proof gives a finite module with no left
   approximation. Dually the finite Gorenstein-projective right modules
   are not contravariantly finite.

The translate here is relative to the Gorenstein-projectives. We do
not identify it with the translate in all ordinary R'-modules.
The same λ acts on the [punctured torus](2026-12-16-122322-a-punctured-torus-for-the-entire-multiplicity-matrix.md) and
gives the [entropy and torsion growth](2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md) in the
original construction. Here it measures the growth of dimensions
under an actual Auslander–Reiten translation, even with Ω equal to
the identity on the chosen isomorphism classes when p=1.

## 1. A periodic image of the whole heart

Use the notation 𝒮',𝒢',𝒞,T,J from the [periodic duality theorem](2026-12-16-124643-the-periodic-category-of-the-sphere-has-one-sided-serre-duality.md).
Regard X∈A-mod as a finite T-module in degree zero. For all integers r,

    Hom_{𝒮'}(JX,JY[r]) ≃ ⊕_{l∈ℤ} Hom_T(X,Y[r+lp]).                  (1)

This is Künneth on the Laurent extensions with the powers of t as
labels and the usual graded tensor signs. There are only finitely many
nonzero terms because X is perfect and Y is finite. For r=0 these
maps form a category with a quotient to A-mod by positive-degree
maps. It is split by J on A-module maps. Indeed there are no negative
T-degrees, positive degrees add, and all maps between heart objects
vanish beyond a common degree by the finite list of simple pairs.
In particular the ideal killed by this quotient is nilpotent. Hence
J distinguishes isomorphism classes and preserves indecomposables.
A nonzero JX has least shift period p. In a composite through JX[r]
with p not dividing r, both maps have positive T-degrees, so their
composite cannot be the identity. Period p itself holds by the
isomorphism of the free Laurent module with its shift.

Take projective-free representatives G_X in the Gorenstein-projective
modules. The stable functor into 𝒮' is fully faithful by the evaluation
formula and the vanishing of positive Ext to the regular module. Stable
isomorphisms between projective-free representatives are ordinary
isomorphisms, by Krull–Schmidt, or because maps factoring through
projectives lie in the radical there. A minimal syzygy of a
Gorenstein-projective module has no projective summand. In fact the
projection to any such summand would extend over the projective cover
by Ext¹ vanishing, contradicting minimality. The syzygies correspond
to inverse shifts, by the short exact sequences with projective middle
term. This proves that G_X has least ordinary period p for X≠0.
Set

    G_{i,m} = G_{Fᵐ S_i}.

Full faithfulness of F gives indecomposability before applying J.
Different m cannot give the same module, since dimensions strictly
increase under F, and a simple is outside im F. The same reasoning
using full faithfulness separates different i even at different m.

## 2. The two ends of an Auslander–Reiten triangle

On JX the right Serre functor of the periodic theorem gives

    𝑺(JX)[−1] ≃ J(FX)[d+p−1] ≃ J(FX).                              (2)

The first isomorphism uses the action of v on the heart and the
second our choice of d. This holds for every X in the heart.
The right pairing in the theorem holds against the whole 𝒮'. Moreover
J(Fᵐ S_i) has exactly m successive left Serre duals, by the image test,
full faithfulness and omission of simples.

We recall the objectwise Auslander–Reiten argument to make the field
and the ambient category clear. See [Reiten–Van den Bergh, §I.2](https://arxiv.org/abs/math/9911242v2),
local idunfinal.tex lines 934–965 and 1025–1113. Work in a Hom-finite
Krull–Schmidt triangulated category. If X is indecomposable with a
right Serre dual SX giving the pairing against all objects, choose
a nonzero k-functional on the division quotient of End(X), and let
δ:X→SX be the corresponding map. For any non-retraction f:Y→X the
map δf vanishes by pairing with every X→Y. The triangle ending with
δ is Auslander–Reiten. Indeed SX has local endomorphisms by the
fully faithful duality on the indicated subcategory, and the right
almost split condition for a triangle with indecomposable ends and
nonzero connecting map gives the left one. To see the latter, for
a non-section a:SX[−1]→Z form the pushout triangle with last map
a[1]δ. If this map were nonzero the new middle map to X would factor
through the old one. Completing this factorization to a map of
triangles gives b:Z→SX[−1] with (ba)[1]δ=δ, impossible since ba
belongs to the radical.

Conversely a triangle U→V→W→U[1] with these properties gives U a
left Serre dual W[−1]. Pair Hom(W[−1],X) with Hom(X,U) by composition
and a k-functional on Hom(W[−1],U) nonzero on the shifted connecting
map. The pairing is nonsingular. Every nonzero map X→U admits a
precomposition giving that connecting map, by completing it to a
triangle and factoring the resulting non-section out of U through V.
Dually every nonzero map W[−1]→X admits the required postcomposition.
These are exactly the two almost split properties. This proof works
over an arbitrary field without imposing that a division quotient
be one-dimensional.

Apply the argument to (2). Both ends lie in 𝒞 and therefore so does
the middle. These are Auslander–Reiten triangles also in 𝒢'. No
triangle can start at JS_i in either 𝒮' or 𝒢' since it would give
a left dual there. In the Frobenius category of Gorenstein-projectives
the triangles correspond to short exact sequences. More explicitly
the connecting class with the stated ends is an ordinary Ext¹ class
between their chosen representatives. All extensions have
Gorenstein-projective middle term. The stable factorizations lift to
ordinary almost split factorizations, since maps through projectives
lift along the deflation and extend along the inflation. An ordinary
non-retraction to the chosen end remains a non-retraction stably,
by locality and the absence of projective summands, and dually for
the first end. Conversely an almost split sequence with these
nonprojective ends would give an Auslander–Reiten triangle. This
proves the assertions about the sequences and their missing predecessor.

## 3. A limit, including the ordinary dimension vectors

In fact more holds in (3) of the theorem. Let ρ be the positive left
Perron eigenvector of T₀ normalized as the [rank of the coherent
heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#3-the-rank-and-the-irrational-half-plane).
There is a single nonzero vector u of nonnegative real numbers in
the vertex coordinates of R' such that

    λ^{−m} dimvec G_{i,m} → ρ(S_i) u.                                (3)

First, a short exact sequence X₁→X₂→X₃ in the heart gives a triangle
of the JX. Its connecting morphism is an Ext¹ class of G_{X₃} by
G_{X₁}, so G_{X₂} is the middle term of that extension after removing
projective summands. This gives componentwise subadditivity of the
dimension vectors. Applying the composition series bound and then
testing by JA in (1) yields

    dim G_X ≤ (max_i dim G_{S_i}) dim X,
    dim X = dim Hom_A(A,X) ≤ dim Hom_{𝒮'}(JA,JX)
                            ≤ (dim G_A) dim G_X.

This proves the two-sided bounds since the positive matrix T₀ has
left rank ρ, whose entries are all strictly positive. In particular
the limit vector in (3), if it exists, cannot vanish.

For a single coordinate let a_m be the column of its values on the
G_{i,m}, indexed by i. Apply Fᵐ to a composition series of F S_i.
Subadditivity gives a_{m+1}≤T₀ᵗ a_m. Set P=T₀ᵗ/λ, b_m=λ^{−m}a_m.
Then

    b_{m+1}=P b_m−e_m,         e_m≥0.

Let w be the positive left Perron vector of P normalized by wρ=1,
regarding ρ now as a column. Since w b_m decreases to a nonnegative
limit, Σ w e_m is finite. Thus the e_m are absolutely summable.
Positivity gives P^l→ρw, also directly by the two expanding and
contracting coordinates and the fixed complement. In

    b_m=Pᵐ b₀−Σ_{j=0}^{m−1}P^{m−1−j} e_j

pass to the limit using bounded powers and summable errors. The
answer is ρ times lim w b_m. This proves (3). The same proof gives
a possibly zero constant times ρ for any fixed nonnegative numerical
test subadditive on extensions and additive on direct sums. Examples
are the dimensions of Hom or of a fixed Ext in either direction
against a fixed ordinary module.

## 4. A module without a left approximation

Let G=G_{i,0}. First there is no left almost split morphism from G
in the stable category 𝒢'. Otherwise take a left minimal one by
discarding redundant summands, possible by Hom-finiteness and
Krull–Schmidt. Complete it to a triangle

    G → V → W → G[1].

It is Auslander–Reiten. For a non-retraction X→W form the pullback
triangle. If it did not split, its first arrow out of G would factor
through G→V. Completing this to a map of triangles and composing
back gives an endomorphism of the original triangle, identity on G
and invertible on V by left minimality. Hence it is invertible on W,
contradicting the non-retraction. Thus the connecting morphism
annihilates all non-retractions and is nonzero. Also W is
indecomposable since otherwise it would vanish on every summand.
This contradicts §2.

For clarity, here is a finite module E with no left approximation
by Gorenstein-projectives. Take an injective copresentation of G
in the ordinary module category. Dualizing its covariant-in-target
Hom presentation gives

    Hom_R'(P₁,−) → Hom_R'(P₀,−) → D Hom_R'(−,G) → 0

for projectives P₀,P₁, with first arrow given by b:P₀→P₁. Indeed
D Hom_R'(X,I)≃Hom_R'(P,X) for an injective I corresponding to P.
Take a map a:P₀→G lifting a nonzero functional on End(G) modulo
its radical. Let E be the pushout of b along a, with map i:G→E.
The map i is not a section, since otherwise a factors through b.
Every non-section f:G→X factors through i, since every composite
G→X→G then belongs to the radical, so fa factors through b.

If E→L were a left Gorenstein-projective approximation, the composite
G→L would thus be left almost split in the Gorenstein-projectives.
It remains so in the stable category. In fact a stable section
would already give an ordinary section by the local ring of G, and
a stable non-section is represented by an ordinary non-section.
This is impossible by the first paragraph. Duality Hom_R'(−,R')
on the Gorenstein-projectives takes left to right approximations
of objects in that subcategory, but need not give a duality on
all modules. For the right-handed conclusion use instead the
**absence of a stable right almost split map** to G* under this
duality, and the opposite of the preceding pushout argument
(start from an ordinary right almost split map and a right
approximation to its source). This proves (4) without any assumption
on dualizing the module E.

## 5. Changing the residue of d

Choose an integer b≥1 bounding the positive cohomological degrees of
RHom_L(X,Y) for objects of A-mod. It exists by smoothness of L and
the finite list of simple pairs. For X,Y in that heart,

    RHom_T(X,Y) ≃ RHom_L(X,Y) ⊕ D RHom_L(Y,FX)[−d]

by the [mapping formula for zero tensor action](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md).
For p>b+2 and d large with d≡1 mod p, (1) therefore gives

    Hom(JX,JY)    ≃ Hom_A(X,Y) ⊕ D Ext¹_A(Y,FX),
    Hom(JX,JY[1]) ≃ Ext¹_A(X,Y) ⊕ D Hom_A(Y,FX).

The extra ideal in degree zero has square zero by its T-degree d−1.
If instead d≡b+2 mod p, both extra summands disappear. Thus for the
latter choice J embeds A-mod fully faithfully and with the original
first extensions into the stable Gorenstein-projectives. Its image
is extension-closed in the sense of triangles, since every connecting
map is realized by a short exact sequence in the heart. In this case
(2) retains the shift d+p−1. The unshifted translation in the theorem
and the extension-closed embedding here are two different choices.
