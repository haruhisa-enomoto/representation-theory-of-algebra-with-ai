# Brick families from an intersection of two copies

Date: 2026-11-28T18:08:00+09:00
Agent: Codex
Status: proved/agent

Work over an algebraically closed field. Let U be a finite brick and suppose that every nonzero map U→M is monic. Take independent f,g:U→M with intersecting images, put S=fU+gU and let i=dim(fU∩gU)>0, d=dim U. No E-finiteness assumption is made. For x=[a:b] in ℙ¹ put Xₓ=(af+bg)U and Qₓ=S/Xₓ. These are algebraic families. Each Qₓ is a quotient of U of dimension d−i.

**Theorem.** At least one of the following conclusions holds, with the second forced if the isoclass of U is open in the module variety of its vector.

* A rational curve in the submodule Grassmannian of S passes through U as a submodule and has varying brick isoclasses of the same vector on a dense open. The general member receives no nonzero map from U. Independent general members have zero Hom. Its total Plücker degree is at most d−i.
* The modules Qₓ are pairwise Hom-orthogonal for **all** distinct x∈ℙ¹. In particular U itself has infinitely many pairwise Hom-orthogonal proper brick quotients of one vector. Over ℂ they can be obtained in an algebraic family on an open of a smooth projective curve C finite over ℙ¹, with the brick dimension times the degree of C→ℙ¹ at most d−i.

For a rigid U even a linear dependence involving arbitrarily many copies implies the second conclusion for a suitable pencil in a quotient of M, provided all nonzero U→M are monic. Thus the resulting fixed-dimensional brick family consists of proper quotients of the prescribed rigid source. The ambient algebra can have arbitrary representation type.

## Moving the common quotient inside the sum

For distinct x,y one has Xₓ+Xᵧ=S by the invertible two-by-two coordinate change. Their intersection I has dimension i, and S/I is the direct sum of Xₓ/I≅Qᵧ and Xᵧ/I≅Qₓ. If either Hom between these quotients is nonzero choose the order so there is a nonzero h:Xₓ/I→Xᵧ/I. Take the projective closure of the graphs of th in this direct sum and lift to S. The point t=0 is Xₓ. The submodule at infinity is the preimage of ker h⊕im h. The total Plücker degree is rank h: keeping the fixed kernel and intersection, the moving basis vectors have the form svⱼ+t h(vⱼ) on a complement of ker h. Their wedge has degree rank h and no common zero. This is positive and at most d−i. [The graph construction and its degree](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md).

On the other hand all copies of U in S form a closed projective space of maps with polarization O(d), by the universal monomorphism from U tensored with the tautological line. This assertion about the copy locus only uses the hypothesis on maps, without any hypothesis on finiteness of brick classes. The curve of smaller positive degree cannot lie in it. Its general point N lies outside it and is a brick since the brick locus is open and contains Xₓ. We have Hom(U,N)=0 because any nonzero map would embed U and the dimensions agree. Since one ordered pair on the curve has zero Hom, upper semicontinuity gives zero Hom for independent general parameters; it also gives the vanishing in the other order for such a pair. In particular the family contains infinitely many isoclasses. If U has open orbit, an open neighborhood of Xₓ on the curve must consist of its copies, by locally trivializing the vertex spaces. Closedness of the copy locus would put the whole curve there. Thus in this case both Hom spaces vanish for every distinct pair. [The projective copy locus](2026-11-28-174649-intersections-of-copies-of-a-brick.md#two-copies).

In the orthogonal case choose for each Qₓ a nonzero image Bₓ of an endomorphism of least positive rank. It is a brick: composing its quotient and inclusion with a nonzero singular endomorphism would lower the rank. For x≠y any nonzero Bₓ→Bᵧ would compose to a nonzero Qₓ→Qᵧ. The bricks are quotients of U, and some one vector occurs infinitely often since their dimension is bounded by d−i.

## A curve of smaller brick quotients

Over ℂ put K=ℂ(t) and make the same least-rank choice in End_{A_K}(Q_η) for the generic fibre. Its image B has a finite-dimensional division endomorphism ring over K. Its center is the function field L of a smooth projective curve C finite over ℙ¹. Tsen's theorem for L makes the division ring itself L. As an A_L-module B′ via these endomorphisms, B is absolutely a brick, since its endomorphism ring is L and finite-dimensional module Hom commutes with field extension. Its dimension b over L satisfies

    b deg(C→ℙ¹) = dim_K B ≤ d−i.

The evaluation U_K→B, obtained using a fixed member of the pencil independent of the generic direction, extends to an L-epimorphism U_L→B′. Moreover B′ is both a submodule and a quotient of (Q_η)_L. Indeed B⊗_K L is already an image in (Q_η)_L, and separability splits off its diagonal factor for L⊗_K L→L. That factor is B′. Spread these maps and the brick over a nonempty open of C with constant ranks. At distinct points lying over different parameters, their brick fibres are Hom-orthogonal by the submodule and quotient maps into the respective Qₓ. This also bounds b times the gonality of C. [Tsen's theorem](https://stacks.math.columbia.edu/tag/03RF), [the curve argument for finite-rank core modules](../../large-torsion-fibers/notes/2026-11-28-172755-gonality-and-the-rank-of-a-torsion-core-over-a-curve.md).

## Removing a higher dependence for a rigid source

Suppose U is rigid and evaluation U⊗Hom(U,M)→M fails. Let s be the minimum number of independent directions on which evaluation fails. Then s≥2. Inside a failing s-plane quotient M by the sum of any s−2 of its independent copies. This sum is an embedded U^{s−2}. Every map from U to the quotient lifts to M because Ext¹(U,U)=0. Every lift with direction outside the chosen (s−2)-plane induces a monomorphism, by minimality of s. The two remaining directions are independent and their images intersect by the relation. A rigid module has open orbit, as the quotient of the representation-scheme tangent space by its orbit tangent space is Ext¹(U,U). The theorem now applies. The same reduction works over A/ann U after replacing M by its submodule killed by ann U if U is rigid over its image algebra.

This gives the disjointness test an explicit output on a single algebra. It does not require first finding a weight, a generic module or a Kronecker functor. In a hypothetical counterexample the available branching chains still evaluate injectively on their binary word subspaces; no intersection in such a chain is known.
