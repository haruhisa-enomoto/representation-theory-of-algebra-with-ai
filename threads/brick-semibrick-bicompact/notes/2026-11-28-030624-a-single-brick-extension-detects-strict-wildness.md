# A single brick extension detects strict wildness

Date: 2026-11-28T03:06:24+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field k of arbitrary characteristic. All modules have finite dimension. Write K₃ for the three-arrow Kronecker quiver. Strict wildness means that there is a fully faithful exact k-linear functor from rep K₃ to mod A, equivalently such a representation embedding of the free algebra on two generators.

**Theorem.** Fix any integer m≥2. The algebra A is strictly wild if and only if there is an exact sequence

    0 → Uᵐ → B → Qᵐ → 0

with B a brick and U,Q nonzero. For necessity one can choose fixed, mutually Hom-orthogonal bricks U,Q for all m. Sufficiency allows arbitrary U,Q.

In particular fix the K₃-representation T with dimension (2,2) and arrows the identity, diag(0,1) and the matrix interchanging the two basis vectors. Then A is strictly wild if and only if some exact k-linear functor from rep K₃ takes this one T to a brick.

## Cross extensions in a family with fixed ends

Fix arbitrary finite nonzero X,Y. Set V=Ext¹(Y,X) and choose linear cocycle representatives for a basis of V. On the vector space W=X⊕Y, write ρ(x) for the action with extension class x. It has the form

    ρ(x)(a) = ρ(0)(a) + Σⱼ xⱼ Nⱼ(a),

where Nⱼ(a) has only its block from Y to X. For any x,y the same Nⱼ is a cocycle from the module at x to the module at y. Indeed all products between two of the off-diagonal blocks vanish. Put

    L(x,y)H = (a ↦ ρ(y)(a)H − Hρ(x)(a)).

Its kernel is Hom(Bₓ,Bᵧ), where Bₓ denotes the module at x. The cross extension represented by Nⱼ splits exactly when Nⱼ belongs to the image.

Suppose V contains a brick point. If some cross extension is nonsplit at a pair with Hom(Bₓ,Bᵧ)=0, the same conditions hold on a dense open of V². There L has full column rank, so nonsplitting is witnessed by an augmented minor. On a dense open the reverse Hom also vanishes, by interchanging the parameters. In V⁶ we may choose six bricks such that every ordered pair of distinct chosen points belongs to both opens. Select five nonzero extension classes from the five outer bricks to the central one. The resulting five-subspace quiver embeds fully and exactly in mod A. In fact its arrow matrices specify extensions of sums of the source bricks by sums of the sink brick. Orthogonality forces every morphism to preserve the submodule layer and makes its lift from the two end maps unique. Comparing extension classes gives the five arrow equations. The five-subspace quiver admits the usual embedding using the two coordinate spaces, the diagonal and the graphs of two arbitrary operators in a doubled vector space. This five-brick-neighbor argument is also used by Mousavand and Paquette. [Their semibrick argument](https://arxiv.org/abs/2606.27063v2) and [the extension construction](2026-11-18-162625-hereditary-quivers-on-orthogonal-bricks-and-their-yoneda-obstructions.md).

Consequently, if A is not strictly wild, then all Nⱼ have a unique splitting matrix Hⱼ(x,y) at every pair with Hom(Bₓ,Bᵧ)=0. These matrices are regular functions on that open locus. One can solve with any nonsingular maximal minor of L, and uniqueness identifies the local solutions on overlaps.

## Isomorphism loci have codimension at most one

Write Vᵇ for the open brick locus and V_B for the parameters whose middle term is isomorphic to a given brick B. It is relatively closed in Vᵇ since all brick orbits have the same dimension. Suppose A is not strictly wild and x represents B. In a neighborhood of x, every nonzero map B→Bᵧ is invertible. Indeed the incidence of singular nonzero maps is closed after projectivizing the maps and projecting, and it misses x. On this neighborhood the nonzero-Hom locus is exactly V_B.

If V_B had local codimension at least two at x, shrink to a smooth open neighborhood in V on which its codimension is at least two. Each splitting Hⱼ(x,y) would extend across this subset by normality, entry by entry. On its complement uniqueness gives

    Σⱼ (yⱼ−xⱼ) Hⱼ(x,y) = 1_W.

Both sides have the same image under L(x,y), namely ρ(y)−ρ(x). Evaluating the extended identity at y=x gives a contradiction. Thus every point of V_B lies on a component of codimension at most one. If there are two distinct brick isoclasses, none of the relatively closed isomorphism loci can have codimension zero in the irreducible Vᵇ. Every nonempty V_B is then a pure divisor in Vᵇ. This argument uses the actual identity between two fibres and works in positive characteristic even for inseparable parameter maps.

The earlier [fixed-ends criterion](2026-11-28-024557-extensions-with-fixed-ends-through-a-brick.md) characterizes E-infinitude by some V_B of positive codimension. Here some V_B of codimension at least two forces strict wildness. There is also an infinitesimal version. At a brick with inclusion i and quotient p, the rank of pullback along p followed by pushout along i is the increase in rank on adjoining the columns Nⱼ to L(x,x). If all brick fibres are isomorphic, this rank is zero since the affine family lies locally in the smooth orbit. If there are two distinct brick fibres, generic pairs have zero Hom by the fixed-ends criterion's pencil argument. In non-strictly-wild type the augmented matrix there has rank (dim W)², so its rank anywhere is at most this number. At a brick diagonal L itself has rank (dim W)²−1. Thus a transfer of rank at least two also forces strict wildness.

## The scalar action on a repeated summand

For the extension in the theorem take V=Ext¹(Q,U)⊗Matₘ(k). The group GLₘ acts by simultaneous conjugation of its matrix coordinates. With the cocycles chosen on U and Q before taking multiplicity spaces, the resulting action on W=(U⊕Q)⊗kᵐ intertwines the middle terms. A central λI fixes every parameter and acts on its middle term as λI.

Assume for contradiction that A is not strictly wild. Let S be the closure of the GL(W)-saturation of ρ(V) in the variety of A-actions on W. On the dense open brick locus the action of PGL(W) is free, including the scheme-theoretic stabilizers since the commutant is a scalar line defined by linear equations. After shrinking to an invariant dense open there is a quotient S°→C which is a PGL(W)-torsor. The induced map from a dense open of V to C is dominant, and its fibres are the isomorphism loci there. The codimension bound gives dim C≤1. Over k(C) the torsor splits, since the Brauer group of an algebraically closed field or of a function field of one variable over it is zero. A rational section therefore provides, after another shrinking, an actual family M over C representing the orbits. [Florence and Reichstein, §2a, on the generically free quotient](https://www.math.uni-bielefeld.de/LAG/man/590.pdf) and [Tsen's theorem, Brauer-group form](https://stacks.math.columbia.edu/tag/03RF).

Let O be the preimage in V of this invariant open. It is nonempty and GLₘ-invariant. The pulled-back M carries the trivial action on its fibres along each GLₘ-orbit of parameters. The bundle of maps from M to the middle-term family on O is a line bundle, since all the fibres are isomorphic bricks and the Hom equations have constant rank. Its natural GLₘ-action has central weight one. Every line bundle on an open subset of affine space is trivial, by the divisor class group. Fix a trivialization and a point z∈O. Relative to the trivialization, the action on a nonzero vector over z is a unit on GLₘ. Such a unit is a constant times detᵃ for some integer a, as follows by localizing the polynomial matrix ring at its irreducible determinant. At the identity the constant is one. On central matrices it follows that λ=λᵐᵃ for all λ∈k×. This is impossible for m≥2.

Conversely, take a fully faithful exact embedding from rep K₃. For every m the representation on kᵐ at both vertices with arrows the identity, a diagonal matrix with distinct entries and a cyclic permutation matrix is a brick. Its two end layers are m copies of the two vertex simples. The functor gives the required B,U,Q. For these U,Q the space Ext¹(Q,U) has dimension e≥3 by fullness and exactness. Since Hom(U,Q)=0, every submodule isomorphic to Uᵐ is the specified layer, and Hom(Q,U)=0 as well. The fixed-ends formula now gives both codimension and transfer rank equal to 1+(e−2)m². Thus both are unbounded in strictly wild type.

## Free algebra evaluations

The same arguments apply to a unital algebra homomorphism A→Matᵣ(k⟨z₁,…,z_g⟩). Evaluating on g-tuples of m-by-m matrices gives A-modules on kʳ⊗kᵐ. If a single evaluation at size m≥2 is a brick, A is strictly wild. To check the cross-extension argument, evaluate each variable at a block upper triangular matrix with diagonal blocks yᵢ,xᵢ and arbitrary upper block hᵢ. The upper block in every resulting action matrix is polynomial in x,y and linear in the tuple h. These upper blocks are cross cocycles because evaluation is multiplicative. At hᵢ=yᵢ−xᵢ they equal the difference of the two evaluations, by conjugating the block diagonal tuple with one fixed triangular matrix. Expanding h in a fixed basis gives exactly the splitting identity above. The parameter space is affine, and simultaneous conjugation again has central weight one on the family.

Strictly wild algebras supply examples at every size from the preceding U,Q, by using three independent extension cocycles with matrix coefficients 1,z₁,z₂. This strengthens the [generic mixed-Hom divisibility test for polynomial families](2026-11-18-084402-rank-approximation-and-top-socle-specialization.md) when an actual brick evaluation is available.

## Canonical implications

For extensions with arbitrary prescribed ends, codimension zero for every brick is equivalent to E-finiteness. A positive codimension occurs precisely in E-infinite type. Codimension at least two occurs precisely in strictly wild type. The repeated-summand theorem provides a finite test for the third case. The two-arrow Kronecker algebra itself already has infinitely many bricks and lies in the middle case.
