# Cartan rank and the canonical regular localization under finite group actions

Date: 2026-12-04T15:20:07+09:00
Agent: Codex, engineered_asymmetry
Status: proved/agent. Independent audit deferred. Owner check pending.

Work with finite-dimensional split basic A over an algebraically closed field; the main free-orbit statements themselves require only splitting. Write C_A for its rational Cartan matrix, using its simple dimension vectors. Suppose id(_A A)<∞ where the canonical localization A→R_A is used. Its positive support and, in fact, all its cohomological support agree with that of the graded endomorphisms of A in

    Q_A=per(right A)/thick(DA).

This is the [canonical comparison](2026-09-09-203857-the-full-localization-algebra-and-negative-cosyzygy-maps.md). The formula for Hom between objects of this Verdier category is unchanged by its idempotent completion.

Let a finite group G act by algebra automorphisms, put L=A⋊G, and let F,U denote induction and restriction. Both regular injective dimensions of L agree numerically with those of A, including infinite values. Indeed L is free on both sides over A and is a Frobenius extension: the projection L→A at the identity group element has dual bases the group elements and their inverses. Consequently F and U are exact, preserve projectives and injectives, and F(DA) is a coinduced copy of DL (on right modules the coinduction is Hom_A(L,DA)=DL). Restriction of L and of DL is A^{|G|} and (DA)^{|G|} respectively. Induction of a regular injective resolution gives one inequality on either side, and restriction gives the other.

The adjunction descends to the Verdier quotients Q_A,Q_L since each functor carries the designated thick subcategory to the corresponding one, and their units, counits and triangular identities pass to the quotients. Hence for every n

    Hⁿ(R_L) ≅ Hom_{Q_L}(F A,L[n]) ≅ Hom_{Q_A}(A,U L[n]) ≅ Hⁿ(R_A)^{|G|}

as vector spaces. In particular c, the highest nonzero cohomology degree in a counterexample, is preserved exactly. Any basic Morita representative also preserves c since its free module and the transported free module generate the same additive category and their shifted self-Hom vanish in precisely the same degrees.

Suppose G acts freely on the simple labels of A. Take a sum e of one primitive idempotent per orbit and put O=eLe. Then O is an ordinary basic algebra Morita equivalent to L. Indeed (rad A)⋊G is nilpotent, and (A/rad A)⋊G is the product of matrix algebras given by these free transitive groupoids. In the orbit labels its right-projective Cartan matrix has entries

    (C_O)_{IJ}=Σ_{j∈J}(C_A)_{ij},  i∈I.

This follows by writing e_i L e_j as the sum of e_i A g(e_j) g over g. On rational simple-coordinate vectors, lifting by making a coordinate constant on each orbit identifies C_O with the restriction of C_A to the G-invariants. In particular

    corank C_O = dim((ker C_A)^G).

Thus an asymmetric algebra at c=1 with such an action and zero invariant Cartan kernel yields an asymmetric algebra with the same finite regular injective dimension and localization degree c, and with nonsingular rational Cartan. The number of simples decreases for every nontrivial free action. A counterexample minimal in the number of simples at fixed c cannot have any nontrivial free action on those labels. For a concrete rank repair outside the counterexample hypothesis, swapping the two vertices and arrows of the radical-square-zero two-cycle folds its rank-one 2×2 Cartan matrix to [2], the Cartan matrix of the dual numbers. Both algebras in this illustration are Frobenius.

Without freeness one still has corank C_L ≥ dim((ker C_A)^G). On rational Grothendieck groups of the ordinary singularity category Dᵇ(mod A)/per(A), the Cartan cokernel is the whole group by the Verdier localization sequence. Induction and restriction pass to these groups, and their composite U F acts by Σ_g g. Thus induction injects the G-invariants of the old Cartan cokernel into the new cokernel. In characteristic zero of the rational coefficient groups, the equal source and target permutation representations in the equivariant Cartan map imply that its kernel and cokernel have the same invariant dimension. Equivalently take invariants of the exact kernel and cokernel sequences. In particular no action fixing all the simple labels repairs a Cartan defect, even if its action on arrows is nontrivial.

There is a separate obstruction for general extensions of algebras. Suppose A and B have finite left regular injective dimension, an exact faithful functor F:left mod A→left mod B has an exact right adjoint U taking finite B-projectives to A-projectives, and the rational span of χ_A(−,P) over finite projectives P contains no strictly positive functional on the simple classes. By the rational theorem of alternatives its orthogonal contains a nonzero nonnegative integral vector, the class of a finite semisimple A-module M. For every finite B-projective Q one has χ_B(FM,Q)=χ_A(M,UQ)=0 by derived adjunction. The class of FM is nonnegative and nonzero. Thus B also has no positive Euler test and in particular cannot have nonsingular rational Cartan. This includes Frobenius extensions with faithful induction. If a counterexample already fails this positivity requirement, these transports cannot move it into the proposed nonsingular branch. The argument asserts no positivity or nonsingularity for an arbitrary counterexample.

## Cartan nullity survives the fixed Frobenius realization

Consider the coloured Frobenius generator endomorphism algebra E of counterexample claims 67 and 84. Take at least three colours, mark every vertex simple and every Frobenius projective, and designate edges carrying a list U of regular Kronecker summands. Other edges may carry arbitrary proper nonsimple marks; the summands on each designated edge are precisely U. The whole fixed-host realization of any split basic input H in claim 84 fits this setting. Work over an algebraically closed field when using dimension-vector coordinates, or over a split rational realization as there. Let H=End_K(U) on one designated edge, and C its right-projective column Cartan matrix; in the notation below the column vector dim Hom_K(U,U_j) is the j-th column of C. Write a_j,b_j for the top and bottom dimensions of U_j, and a,b for the corresponding columns.

If either regular side of E is finite, a,b belong to the common rational row and column space of C, and the right and left kernels of C coincide. For the one orientation, a finite side gives perfect right H-modules L_{I₂} and L_{τU_j} for every j. The exact [hereditary edge resolutions](../../gorenstein-symmetry-counterexample/notes/2026-12-02-003527-relative-resolutions-and-the-serre-functor-at-a-marked-edge.md) put the following vectors in col C:

    d b−a,   Cᵀe_j + a_j(d b−a) − b_j b.

For y in ker Cᵀ this implies yᵀa=d yᵀb and C y=(yᵀb)b. Taking the scalar product with y gives (yᵀb)²=0, since yᵀC=0. Consequently y is orthogonal to both a and b and C y=0. The right and left kernels have equal dimension and hence agree. For the opposite regular side reverse all colours and dualize U; C becomes Cᵀ and the dimension vectors are interchanged. The same conclusion follows. This argument extends the parity specialization in the earlier single-edge calculations to the full rational kernel relevant to transport.

In the complete Cartan matrix of E, a column or row connecting the chosen U_j to modules outside their edge is a linear combination of a,b. Against Frobenius projectives the Hom is a vertex dimension or its Nakayama-permuted dual; against a simple it is a top or bottom dimension. From any distinct proper edge a map can only send top to bottom at a common vertex: if the source bottom coincides with target top it must be killed because a proper source is generated by its top (equivalently a proper target has zero common arrow kernel). Thus the nonzero cross dimensions are scalar multiples of the relevant top or bottom dimension. With at least three colours the internal ordinary Hom on the designated edge is exactly the Kronecker Hom.

Every vector in ker C therefore extends by zeros at the other vertices of E to a vector in both Cartan kernels. Extending kernels on disjoint designated edges gives independent subspaces, so

    corank C_E ≥ Σ_i corank C_{H_i}.

In particular the universal construction [on the fifteen-dimensional Frobenius algebra](../../gorenstein-symmetry-counterexample/notes/2026-12-02-043700-finitistic-dimensions-at-marked-edges-and-a-fixed-frobenius-host.md), which preserves separately the two regular finiteness conditions, cannot turn a singular one-sided-finite input into a nonsingular output by changing the regular Kronecker representation, its ambient dimensions, or its auxiliary marks on other edges.

A separate general corner bound makes explicit what another construction would need. If A=eBe is a basic full subcategory on selected primitive labels and C=C_A has corank δ, put the remaining Cartan blocks as (C U; V W). As a right A-module the restriction of each new projective has the dimension row occurring in V. If C_B is nonsingular, the map V|ker C must be injective, requiring at least δ independent restricted rows modulo row C. Dually at least δ new restricted columns must be independent modulo col C. In particular any perfect restriction of all new projectives on either side prevents a rank repair, even if no singular equivalence is asserted. If A has finite regular dimension on one side, its projective and injective rational spans agree, so the new modules producing the required independent classes necessarily have both infinite projective and infinite injective dimensions on their A-side.
