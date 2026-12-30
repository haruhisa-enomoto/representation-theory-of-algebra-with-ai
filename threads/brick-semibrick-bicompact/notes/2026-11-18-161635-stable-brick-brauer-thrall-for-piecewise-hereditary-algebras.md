# Stable brick Brauer–Thrall II for piecewise hereditary algebras

Date: 2026-11-18T16:16:35+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a representation-infinite piecewise hereditary algebra over an
algebraically closed field k of any characteristic. There exist an ordinary
dimension vector b and an integral weight θ for which infinitely many
pairwise nonisomorphic A-modules of vector b are θ-stable. If A is basic
of dimension D, the family can be chosen with total dimension at most
max(30,4D). The proof produces an integral g-vector outside the two-term
silting fan from any infinite family of pairwise nonisomorphic
indecomposable A-modules of a single dimension vector. One can take b
coordinatewise at most that family's vector.

## What integral coverage forces on a projective presentation

Let A for the moment be any finite-dimensional algebra over k. Fix
projectives P₁,P₀ and p:P₁→P₀. Write C for this complex in degrees
−1,0, M=coker p, K=ker p and g=[P₀]−[P₁]. In Kᵇ(proj A) the
Euler form χ is bilinear and satisfies χ([P],[Q])=dim Hom_A(P,Q)
on projectives. The only possibly nonzero shifted endomorphism spaces
of C occur in degrees −1,0,1. A degree −1 chain map is exactly a map
P₀→P₁ annihilated by p on both sides, and there are no homotopies
in that degree. Thus

    dim End(C) − dim Hom(C,C[1]) = χ(g,g) + dim Hom_A(M,K).       (1)

If g≠0 and g belongs to a cone of the two-term silting fan, the
right side of (1) is at least one for every p with these terms.
Indeed an integral point in a cone is a nonnegative integral
combination of the classes of its presilting summands, since their
classes extend to a lattice basis. In minimal form a two-term
presilting complex has disjoint projective types in its two terms.
It follows that this combination is represented on exactly P₁,P₀
after adding contractible identity complexes on the common
projectives. Such a differential has an open orbit in Hom_A(P₁,P₀).
The cokernel of the tangent map (a,b)↦bp−pa is Hom(C,C[1]),
and the stabilizer is open in the linear space of commuting pairs.
At the open orbit (1) is at least one since the class g is nonzero.
The dimension of the degree −1 chain maps is upper semicontinuous
in p, being the nullity of the two linear equations. This proves
the lower bound everywhere in the affine presentation space.

Consequently one p with g≠0 and χ(g,g)+dim Hom_A(M,K)≤0 certifies
that g is missing. In particular a nonzero-class two-term complex
with End(C)=k and Hom(C,C[1])≠0 certifies a missing class. When p
is a minimal presentation of M and K=Ω²M, there is an equivalent
module formula. Apply Hom(C,−) to K[1]→C→M→K[2]. As a two-term
complex of projectives, C has Hom(C,N[j])=0 for any module N and
j outside 0 and 1. Also Hom(C,N)=Hom_A(M,N) and
Hom(C,N[1])≅Dₖ Hom_A(N,τM) by the presentation formula. Hence

    dim End(C) = dim End_A(M) + dim Hom_A(K,τM),
    dim Hom(C,C[1]) = dim Hom_A(M,τM).

For a brick M of nonzero presentation class it suffices to have
dim Hom_A(M,τM)>dim Hom_A(Ω²M,τM).

## The classes of an infinite family of indecomposables

Reduce to a connected component. A piecewise hereditary algebra has
a k-linear derived equivalence to the bounded derived category
of representations of a finite acyclic quiver, or to that of coherent
sheaves on a weighted projective line. Write H for this hereditary
category. Its indecomposable derived objects are X[s] with X an
indecomposable object of H, since the cohomology truncations split
in a hereditary category. In both models, the class of an
indecomposable is a nonzero positive root. A positive root of
positive Euler square is real and admits a unique indecomposable.
For the weighted line the null direction δ is orthogonal to the
whole lattice for the symmetrized form. The roots α+rδ inherit
the square of α, and rδ has square zero. These facts use Happel's
classification, Kac's root theorem and its weighted-line analogue.
[Happel, Theorem 3.1](https://doi.org/10.1007/s002220100135),
[Kac, Infinite root systems, representations of graphs and invariant theory](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0056/PPN356556735_0056.pdf),
[Crawley-Boevey, Kac's theorem for weighted projective lines, Theorem 1](https://arxiv.org/abs/math/0512078v2)
(source lines 276–324).

Start with infinitely many nonisomorphic indecomposable A-modules M
of the same dimension vector. Their minimal projective presentations
have finitely many possible pairs of terms. Indeed P₀ has at most
dimₖ M summands, and its kernel has dimension at most dimₖ P₀.
Pass to an infinite subfamily with one pair of projectives. The
complex C of each presentation is indecomposable. A nontrivial
decomposition of a minimal complex would split M unless a nonzero
summand had zero zeroth cohomology. Such a summand would be a
projective shifted to degree −1, contrary to projective-cover
minimality of P₁→im p. Distinct M give distinct C by zeroth
cohomology.

The hereditary images X[s] of these complexes have finitely many
possible s, since all are cones of maps between the same two
bounded derived objects. Pass to a single s. All X have the same
class x, the image of (−1)ˢg under the derived equivalence. Hence
g≠0 and χ(g,g)=χ_H(x,x). Infinitely many distinct X of this
one class rule out a real root, so χ(g,g)≤0. Furthermore
Hom(C,C[−1])=Hom(X,X[−1])=0 for each of these indecomposable
complexes. Formula (1) now proves that g is missing. This uses the
class of the minimal presentation, which can differ from the
derived class of its cokernel by its second syzygy.

The classical second Brauer–Thrall theorem supplies the starting
family for every representation-infinite A. More precisely, apply
Bongartz's representation embedding from k[t]-modules to the
one-dimensional modules k[t]/(t−λ). For basic A of dimension D
their images have a common total dimension at most max(30,4D).
Pass to one ordinary dimension vector d.
[Bongartz, Representation embeddings and the second Brauer–Thrall conjecture](https://arxiv.org/abs/1611.02017v5)
(source lines 749–765).

The stable family follows from Mousavand–Paquette's missing-vector
theorem. To see the coordinatewise bound, use the projectives just
chosen. On a nonempty open subset of Hom_A(P₁,P₀) the dimension
of each vertex cokernel is at most the corresponding entry of d
by semicontinuity. For each differential in this open set take
a minimum nonzero image of a map coker p→ker(νp), where ν is the
Nakayama functor. Such a map always exists because g is missing.
The incidence proof gives infinitely many nonisomorphic minimum
images on any nonempty open subset, since any fixed module occurs
only in a proper closed subset. All these images are quotients of
coker p. Restricting to one dimension vector b≤d fixes the weight
θ=(dimₖ B)g−g(B)[A] for the whole family.
[Mousavand–Paquette, Theorem A and the minimum-image argument](https://arxiv.org/abs/2609.31417v2),
[fixed presentation spaces and their minimum images](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## Computing missing classes in the acyclic quiver model

When H=rep Q, a finite list of closed rational polyhedral cones also
describes exactly the hereditary vectors x admitting some X for
which X[s] is represented by a two-term projective A-complex.
Write the images of the ordinary simples Sᵢ as Uᵢ[tᵢ]. A has finite
global dimension since the mutually shifted hereditary images of its
finitely many simples give a uniform upper bound on Ext degrees
between simples. Thus Ext¹_A(Sᵢ,Sᵢ)=0 by the strong no loop theorem,
and each Uᵢ has an open orbit in its quiver representation variety.
[Igusa–Liu–Paquette, A proof of the strong no loop conjecture](https://arxiv.org/abs/1103.5361v1)
(source lines 504–530).

The inverse image of X[s] is two-term precisely when its Hom into
Sᵢ[j] vanishes for j outside 0,1 and all i. A bounded minimal
projective complex detects each of its terms by these Hom spaces,
as its differential becomes zero on mapping to a simple. Thus
one must require Hom_H(X,Uᵢ)=0 if s−tᵢ is outside 0,1 and
Ext¹_H(X,Uᵢ)=0 if s−tᵢ+1 is outside 0,1. Only s from the finite
list tᵢ−1,tᵢ,tᵢ+1 need consideration for nonzero complexes.

For a fixed Uᵢ in its open orbit, Schofield's formula and the Euler
identity give the following minima over quiver representations X of
dimension x, with ⟨−,−⟩ the quiver Euler pairing.

    min dim Ext¹(X,Uᵢ) = max {−⟨x,dim F⟩ : Uᵢ surjects onto F},
    min dim Hom(X,Uᵢ)  = max { ⟨x,dim L⟩ : L is a submodule of Uᵢ}.

Include the zero object. Rigidity makes the fixed Uᵢ a general
target. Its finitely many submodule and quotient dimension vectors
therefore give homogeneous rational linear inequalities for each
required vanishing. All individually nonempty vanishing opens
intersect in the irreducible affine quiver variety of vector x.
Together with x≥0 the inequalities give the stated cone for s,
including its boundary, with exactly the desired integral points.
Every nonzero integral x in this cone satisfying ⟨x,x⟩≤0 gives
the missing class represented by the inverse image of X[s], by (1).
The preceding infinite-family argument guarantees at least one such
point in the representation-infinite case.
[Schofield, General representations of quivers, Theorem 5.4](https://doi.org/10.1112/plms/s3-65.1.46),
[Derksen–Weyman, The combinatorics of quiver representations](https://arxiv.org/abs/math/0608288v2)
(source file stab.tex, lines 823–845, including field independence).
