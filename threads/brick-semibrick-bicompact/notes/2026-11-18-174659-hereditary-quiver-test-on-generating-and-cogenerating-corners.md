# A hereditary quiver test on generating and cogenerating corners

Date: 2026-11-18T17:46:59+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field k. Let u and v be two sums of vertex idempotents. A module X
is generated at u if A(uX)=X and cogenerated at v if every simple
submodule meets v. Write C=uAu, D=vAv and P=vAu, a D–C-bimodule.
The corners may overlap. Vertices outside both are allowed.

Fix finite semibricks L₁,…,Lₘ of C and R₁,…,Rₙ of D. Within each list
the modules are pairwise Hom-orthogonal bricks. Consider the bricks
X generated at u and cogenerated at v with uX in add(⊕Lᵢ) and vX
in add(⊕Rⱼ). A hereditary Euler form on a rational polyhedral cone
decides whether there are only finitely many isomorphism classes
of such bricks. In the infinite case this same class contains an
infinite semibrick of one ordinary dimension vector. If each list is
jointly stable for an integral weight on its own corner and its
ordinary classes are linearly independent there, the family can
be chosen stable at one integral A-weight. Both extra hypotheses
hold on brick-finite corners.

## The map from induction to coinduction

For arbitrary C-module Y and D-module Z set

    K(Y,Z) = Hom_D(P⊗_C Y,Z) = Hom_C(Y,Hom_D(P,Z)).

A row map φ:P⊗_C Y→Z with adjoint column φ♯:Y→Hom_D(P,Z)
corresponds by adjunction to a map
Φ:Au⊗_C Y→Hom_D(vA,Z). At v this restricts to φ and at u to φ♯.
Call φ admissible if φ is onto and φ♯ injective. Then X=im Φ
has uX identified with Y and vX with Z, is generated at u and
cogenerated at v. Conversely every such X occurs, using the
canonical epimorphism from induction and monomorphism to coinduction.

For two admissible maps, a morphism X→X′ is precisely a pair of
module maps a:Y→Y′ and b:Z→Z′ satisfying

    b φ = φ′ (1_P⊗a).

A map X→X′ gives this equation by A-linearity. Conversely the equation
gives a commuting square on the induced and coinduced modules, hence
a map on the images restricting to a,b. These restrictions determine
the map by generation. In particular the isomorphism classes at fixed
Y,Z are exactly the orbits of Aut_C(Y)×Aut_D(Z) on the admissible
open subset of the vector space K(Y,Z). Admissibility is preserved
by direct sums and direct summands of pairs.

## The quiver and the cone of admissible multiplicities

Write Y=⊕ᵢ Lᵢ⊗kᵃⁱ and Z=⊕ⱼ Rⱼ⊗kᵇʲ. Take a basis fⱼᵢₗ of
Hom_D(P⊗_C Lᵢ,Rⱼ) and let gⱼᵢₗ:Lᵢ→Tⱼ=Hom_D(P,Rⱼ) be its adjoints.
Put one arrow i→j for each basis element in a quiver Q on the
disjoint union of the two lists. A representation of Q assigns
multiplicity matrices Mⱼᵢₗ:kᵃⁱ→kᵇʲ to these arrows. These matrices
give every φ and every φ♯ by evaluation. Since the two lists are
semibricks, the equation on morphisms is exactly the usual one at
each quiver arrow. Thus the admissible quiver representations give
a full subcategory of mod A, with isomorphism classes and all Hom
spaces preserved by taking im Φ.

The closed cone of admissible multiplicities up to multiplication
by a positive integer is given by aᵢ,bⱼ≥0 and the following tests on
ordinary k-linear subspaces Uᵢ⊆Lᵢ and Vⱼ⊆Rⱼ*:

    Σᵢ aᵢ dim Uᵢ  ≤  Σⱼ bⱼ dim(Σᵢ,ₗ gⱼᵢₗ(Uᵢ)),                 (1)
    Σⱼ bⱼ dim Vⱼ  ≤  Σᵢ aᵢ dim(Σⱼ,ₗ fⱼᵢₗ*(Vⱼ)).                (2)

Here * is the k-linear dual; the last images lie in (P⊗_C Lᵢ)*.
There are finitely many possible joint integer dimension tuples for
each test, by the dimensions of the fixed spaces. Denote this closed
rational polyhedral cone by F. An integral tuple lies in F exactly
when some positive integral multiple of it is admissible.

Indeed nonexistence of a shrunk subspace for the column operator
space is precisely (1). For any W⊆⊕ Lᵢ⊗kᵃⁱ take Uᵢ to be the span
of all contractions of its projection to the ith summand with
linear functionals on kᵃⁱ. The span of the images of W under all
column operators is ⊕ⱼ(Σᵢ,ₗ gⱼᵢₗ(Uᵢ))⊗kᵇʲ, since each coefficient
matrix can independently be any matrix of the specified size. Also
dim W≤Σ aᵢ dim Uᵢ. In the opposite direction take W=⊕ Uᵢ⊗kᵃⁱ,
setting Uᵢ=0 on inactive source vertices. Allowing arbitrary Uᵢ
there merely enlarges the right side. Apply the same argument to
the k-linear dual of the row for (2).

Over k a rectangular matrix space has a full-column tensor blowup
if and only if it has no shrunk subspace. One may square it by
adjoining arbitrary columns on a complement and use the square
tensor blowup theorem. A blowup here allows all coefficient matrices
at the simultaneously enlarged multiplicities. For (1) and (2)
take a common multiple of the two successful blowup orders, by
repeating the individual solutions on the diagonal. Full rank of
each evaluation is now a nonempty open condition on the same
irreducible affine space, so both hold at some point. This proves
the claim in arbitrary characteristic. [Ivanyos, Qiao and
Subrahmanyam on tensor blowups](https://arxiv.org/abs/1512.03531)
and [the rectangular reduction](2026-11-18-123402-extension-spaces-of-embedding-pencils-and-finite-brick-families.md#matrix-substitutions-and-the-finite-conclusion).

## Finiteness and the fixed-vector semibrick

Let q(a,b)=Σ aᵢ²+Σ bⱼ²−Σⱼ,ᵢ dim K(Lᵢ,Rⱼ) aᵢbⱼ be the quiver
Euler form on the diagonal. If q is strictly positive on F away
from the origin, it has a positive lower bound on the unit sphere
in F, when that sphere is nonempty. A brick has q≤1 by the Euler
identity for quiver Hom and Ext¹. Only finitely many integral tuples
can then occur, and at each nonzero one with a brick q=1. Such a
brick has open orbit in the irreducible affine representation space,
so is unique up to isomorphism at that tuple.

Otherwise take a nonzero integral z∈F with q(z)≤0. To see this
when q is nonnegative on F, put a nonzero real zero in the relative
interior of its least face. The restriction of q to the span of
that face is positive semidefinite and the zero lies in the kernel
of its rational symmetric matrix, by varying in both directions in
the face. Rational kernel points in the relative interior approximate
the zero. A strictly negative point is handled directly by rational
density. Clearing denominators proves the assertion.

Some multiple of z has a nonempty admissible open locus. Intersect
it with the open set for Kac's canonical decomposition. The
indecomposable summands of a general representation there have
Schur roots, and there is a choice for which the summands are bricks
and have zero Ext¹ between distinct summand positions. If all the
roots were real the whole representation would have zero self-Ext¹
and q would equal its positive endomorphism dimension. Hence some
summand has a Schur root δ with q(δ)≤0. Direct summands are admissible,
so there is a nonempty open set of admissible bricks at δ. Their
orbits have codimension 1−q(δ)>0. [Kac's canonical decomposition
and its Ext criterion, Derksen–Weyman, Theorem 1](https://doi.org/10.1023/A:1020007100426).

For completeness there is one common quiver stability weight on
a nonempty open subset of these bricks. Write ⟨−,−⟩ for the Euler
pairing of Q and put ψ(e)=⟨δ,e⟩−⟨e,δ⟩. For any subdimension e, the
incidence variety of a representation and invariant e-dimensional
vertex subspaces has dimension dim rep(Q,δ)+⟨e,δ−e⟩, by counting
Grassmannian and free matrix entries. Thus on a nonempty open set,
simultaneously every subrepresentation U of a module M there has
⟨e,δ−e⟩≥0. For a nonzero proper U in a brick, Hom(M/U,U)=0 and the
sequence fails to split. Hence ⟨δ−e,e⟩<0 and ψ(e)<0, with ψ(δ)=0.
Intersect the admissible brick locus with this open set. Distinct
ψ-stable modules there are Hom-orthogonal. Their images in mod A
have the same Hom spaces. To fix the ordinary A-vector, use the
ranks of Φ at the finitely many vertices: on a dense open subset
all attain their generic values. Thus one ordinary vector suffices
also when some vertices lie outside both corners.

## Stability for an ambient weight

Suppose the Lᵢ are stable for θᵤ and the Rⱼ for θᵥ on the respective
corners, and each list has rationally independent classes there.
Extend both weights by zero to the ordinary vertices and add them,
obtaining η. For any submodule U of one of the images X, both its
u- and v-restrictions have nonpositive individual weights, since Y
and Z are direct sums of stable modules of weight zero. Equality
η(U)=0 therefore forces equality individually. The two restrictions
are then subobjects of these semisimple objects in their respective
abelian categories of semistable modules. Thus they come from
multiplicity subspaces at every Lᵢ and Rⱼ.

The inclusion P(uU)⊆vU says precisely that those multiplicity
subspaces are preserved by all the Q-arrow matrices: after taking
the quotient at the targets this follows by independence of the
basis fⱼᵢₗ for each pair. For 0≠U⊊X they form a nonzero proper
subrepresentation, since cogeneration ensures vU≠0 and generation
ensures uU≠uX. On the selected ψ-stable quiver representations the
sum of ψ over these multiplicity spaces is strictly negative.
Use independence of the corner classes to extend the prescribed
source and target coefficients of ψ rationally to the respective
ordinary Grothendieck groups. Extend them by zero, add them on A,
and clear a common denominator, obtaining ξ. On η(U)=0, ξ evaluates
to the corresponding positive multiple of ψ. Over the common
ordinary vector of the family, only finitely many ordinary subvectors
occur. Thus for one integer n≫0 every member is stable for nη+ξ.
Overlapping corners simply add their two contributions at a vertex.

On a brick-finite corner every semibrick is left finite and is
contained in a common semistable category as a subset of its
stable simples with independent composition classes. [The
shared-weight and independence argument](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#a-common-stability-weight-for-four-incomparable-summands).
Thus if both corners are brick-finite the stable conclusion applies
even if the two semibricks vary with the input modules: only finitely
many lists occur.
