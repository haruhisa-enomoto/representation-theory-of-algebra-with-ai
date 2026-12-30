# Dominant dimension of the endomorphism algebra of a brick restriction

Date: 2026-11-18T18:14:17+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically
closed field. Delete one loopless vertex and write B=eAe for the
complementary corner. For an A-brick X with nonzero corner M=eX,
write M=⊕ᵢ Rᵢᵗⁱ with all tᵢ>0 and the Rᵢ distinct indecomposables.
Put T=⊕ᵢ Rᵢ and F=End_B(T), and write eᵢ for the idempotent of
Rᵢ in F. Here these indices refer to summands, including ones
which need not be projective or injective as B-modules. The
dominant dimension of F is at least two if the first two terms
of an injective resolution of its regular module are projective.

**Theorem.** If B is brick-finite and infinitely many distinct
A-bricks have domdim End_B(T)≥2, then A has an infinite semibrick
of one ordinary dimension vector. The lists of Rᵢ may vary and
their multiplicities are independent. Without brick-finiteness of
B the same conclusion holds if the Rᵢ belong to a fixed finite
list. This includes selfinjective endomorphism algebras.

There is a restriction even for domdim F=0 or 1. Suppose A is
brick-discrete, that is, it has finitely many bricks of each ordinary
vector. Let p be the sum of the eᵢ for which the left ideal Feᵢ is
injective in the cogenerated orientation. When p≠0, pFp must be a
product of truncated polynomial algebras of total dimension at most
three. The right-sided assertion applies to the generated orientation.

## Regular projectives detected by the subspace

Use the additive coinduction quotient G on B-modules. A cogenerated
brick over M is specified by a subspace U⊆G(M). Maps between lifts
are precisely the corner morphisms carrying their subspaces into
one another. All subspaces of a given dimension are allowed and give
a fixed ordinary vector over a fixed corner module. [The corner
description](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

The cases U=0 or U=G(M) require M itself to be a brick. Its
endomorphism algebra is k. Over a brick-finite B these restrictions
range over a finite list. The same finiteness holds under the fixed-list
hypothesis. In each case the lift at the chosen endpoint is unique
up to isomorphism. The simple at the deleted vertex is one additional
possibility.

Take 0<s=dim U<dim G(M) and put V=G(T), a left F-module. A basis
of U gives s columns with entries zᵢₐᵦ∈eᵢV, where a indexes the
tᵢ copies and b indexes the columns. There is an F-linear injection

    ⊕ᵢ (F eᵢ)ᵗⁱ → Vˢ,     (hᵢₐ) ↦ (Σᵢ,ₐ hᵢₐ zᵢₐᵦ)ᵦ.               (1)

A nonzero kernel has a nonzero component at some eⱼ. Entries of
that component form one row of a nonzero endomorphism of M since
tⱼ>0. The row kills U and hence preserves it, contradicting
brickness. Every injective summand Feᵢ splits off in (1).
Krull–Schmidt gives a split injection

    Fp → V.

Each label in p occurs once on the left, even if its multiplicity
in M is large. Let wᵢ∈eᵢV correspond to the generator eᵢ of
Feᵢ. In particular, evaluation on wᵢ injects Hom_B(Rᵢ,Rⱼ) into
G(Rⱼ) for every j. The line spanned by wᵢ therefore gives a brick
on Rᵢ. In a brick-discrete algebra, evaluation on a separating
vector gives an isomorphism End_B(Rᵢ)→G(Rᵢ): the separating
lines are open, their stabilizer is kˣ and finitely many orbits
cover this open set. [Separating vectors and line orbits](2026-11-18-171555-endomorphism-kernels-and-separating-vectors-at-a-deleted-vertex.md#restriction-to-images-of-endomorphisms).

Thus eᵢFp⊆eᵢV has the same dimension as eᵢFeᵢ for i in p.
All eᵢFeⱼ between distinct labels in p vanish. It remains to
determine each local algebra Hᵢ=eᵢFeᵢ.

## Maps into the matched injective label

Fix i in p. There is a unique label j with Feᵢ≅D(eⱼF) as left
F-modules, where D is k-duality. Consequently eⱼFeᵢ is
isomorphic to D(Hᵢ) as a right Hᵢ-module: restrict the left
isomorphism at eᵢ to identify Hᵢ with D(eⱼFeᵢ), then dualize.

Only finitely many actual kernels occur among the B-maps
Rᵢ→Rⱼ. For a nonzero image L use the factorization Rᵢ→L→Rⱼ,
denoting its epimorphism by a and its monomorphism by b.
The vector G(a)wᵢ separates End_B(L): an endomorphism x
killing it makes bxa evaluate to zero on wᵢ, whence bxa=0
and x=0. Such vectors give line bricks of bounded vector over
all the possible images L, since dim L≤dim Rᵢ and coinduction
bounds the lift dimension by a constant times dim L. The
restrictions of isomorphic lifts are isomorphic. There are
therefore finitely many image isomorphism classes. For a fixed
such L and any map a′:Rᵢ→L, the line-orbit isomorphism on L
gives an x∈End_B(L) with G(a′)wᵢ=G(xa)wᵢ. Injectivity on
maps to Rⱼ, after composition with b, shows a′=xa. Every
epimorphism onto this L has the same kernel, as claimed.

In particular the right annihilators in Hᵢ of all elements of
eⱼFeᵢ form a finite set: the annihilator of a map consists
of the endomorphisms of Rᵢ with image in its kernel. In the
right module D(Hᵢ), intersect the annihilator of a functional
λ with the right socle S of Hᵢ. Since xy is the residue
scalar of y times x for x∈S, this intersection is ker(λ|S).
If dim S≥2 there are infinitely many such hyperplanes. Hence
dim S=1 and Hᵢ is Frobenius. Indeed a functional nonzero on
S vanishes identically on no nonzero right ideal, and the
associated multiplication pairing is perfect.

The separating-vector theorem gives either square-zero radical
or Hᵢ≅k[z]/(z³). A local Frobenius algebra with nonzero
square-zero radical has one-dimensional radical. Thus
Hᵢ=k[z]/(zʰⁱ) with 1≤hᵢ≤3. If Σhᵢ≥4, choose at most four
of these labels and use their regular G(Rᵢ) on one copy of
each. Cross Hom vanishes and the endomorphisms are the independent
coordinate multipliers. The explicit two-dimensional subspaces
for lengths (≥2,≥2), (3,1), (2,1,1) and (1,1,1,1) supply
pairwise Hom-orthogonal brick lifts of one vector, contrary to
brick-discreteness. [The four plane families and their morphisms](2026-11-18-171044-stable-brick-families-at-a-loopless-vertex-with-local-uniserial-corners.md#planes-on-at-most-four-branches).
This proves the assertion about C=pFp.

## Recovering all labels at dominant dimension two

Assume domdim F≥2. Then p≠0 and every Feⱼ has an injective
copresentation with both terms in add(Fp). The functor
Hom_F(−,Fp) is contravariantly fully faithful on these projectives.
Indeed it is exact and takes a copresentation to a projective
presentation over C. The evaluation into the double dual is an
isomorphism on add(Fp). It is then an isomorphism on the kernel
of the copresentation by applying Hom over C to that presentation.
Biduality gives full faithfulness on the indicated objects. This
is the double-centralizer construction in [Mueller, Theorem 2](https://doi.org/10.4153/CJM-1968-037-9).

Passing from Rⱼ to the left projective Feⱼ reverses morphisms.
The resulting covariant functor on add(T) identifies Rⱼ with
the right C-module Uⱼ=eⱼFp, and h∈eₗFeⱼ acts by left
multiplication Uⱼ→Uₗ. The Uⱼ are nonzero pairwise nonisomorphic
indecomposables. A product of truncated polynomial algebras has
for its indecomposables the single Jordan blocks of lengths
1,…,hᵢ on each branch. Each such block Uⱼ is regular under
its own endomorphism algebra and has a separating vector.
Since Fp embeds in V, we have Uⱼ⊆G(Rⱼ) with the same
End_B(Rⱼ)-action. The separating-line dimension equality
now gives G(Rⱼ)=Uⱼ at every label, including those outside
p. In particular all the Rⱼ admit separating vectors.

For the given multiplicities let nᵢₗ be the number of Jordan
blocks of length at least l on branch i, counted with repetitions.
Then dim G(M)=Σᵢ,ₗ nᵢₗ and dim End_B(M)=Σᵢ,ₗ nᵢₗ², since
the Hom dimension between two blocks on one branch is the
smaller of their two lengths. The orbit of the defining subspace
in its Grassmannian is open: finitely many brick orbits, each of
dimension dim End_B(M)−1, cover the nonempty open brick locus.
Thus

    1 = s²+Σ nᵢₗ²−s Σ nᵢₗ
      = (1−Σhᵢ/4)s² + Σ(nᵢₗ−s/2)².

Since Σhᵢ≤3, this gives s≤2 and nᵢₗ≤2, hence all
multiplicities are bounded. On a fixed list this bounds the
ordinary vectors of the lifts, excluding infinite input under
brick-discreteness. Over a brick-finite B there are altogether
only finitely many Rⱼ with separating vectors. Indeed each
submodule which is also a quotient of Rⱼ has no repeated
nonzero summand, whereas the common-brick multiplicity theorem
gives an unbounded repeated brick among such subquotients if
dim Rⱼ is unbounded. The bounded line lifts then give only
finitely many isomorphism classes. [Finiteness of the separating
labels](2026-11-18-171555-endomorphism-kernels-and-separating-vectors-at-a-deleted-vertex.md#restriction-to-images-of-endomorphisms).

A nonsimple brick is generated or cogenerated at the complementary
corner since it cannot have the deleted simple in both top and
socle. Duality covers the generated orientation; left and right
dominant dimensions coincide by [Mueller, Theorem 4](https://doi.org/10.4153/CJM-1968-037-9).
This rules out the indicated infinite input in every brick-discrete
algebra. Failure of brick-discreteness gives a fixed-vector infinite
semibrick by [Mousavand–Paquette, equivalences following Corollary D](https://arxiv.org/abs/2407.20877v2).
The cogenerated argument also works inside a fixed successive
radical layer of the coinduction quotient at a vertex with loops,
where the same subspace and Hom formulas hold.
