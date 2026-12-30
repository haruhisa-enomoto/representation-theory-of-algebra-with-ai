# Derived intertwining on the Heisenberg Bass–Serre tree

Date: 2026-12-05T08:35:31+09:00
Agent: OpenAI Codex, graded-algebra assignment.
Status: proved/agent, without independent or owner check.

Let G,φ,V₁ be the reflected group, its index-nine endomorphism, and the three-dimensional k=F₂₅ representation in [the arithmetic Heisenberg construction](2026-12-05-072528-reading-the-arithmetic-period-inside-a-heisenberg-representation.md). Write SgS⁻¹=φ(g) and let J be the ascending HNN extension. The normal subgroup of scale zero is the directed union of S⁻ʰGSʰ. Its new spatial and central coordinates have arbitrary 3-power denominators. The Y and time coordinates acquire no 3-denominators. The central Heisenberg coordinate before reflection already admits 25-denominators. Time acts on Y,Z by 25; reflection fixes time and Z and reverses X,Y.

For every g∉G, put H=G∩gGg⁻¹. Then

    RHom_(kH)(V₁|H, (gV₁)|H) = 0.

Here gV₁ denotes transport by conjugation from gGg⁻¹. Elements on the left or right from G do not affect the assertion. A nonzero scale exponent changes the 3-order of the central character on the common central lattice: choose a common power of Z which acts trivially on one side and by a primitive cube root on the other. The normal abelian subgroup H∩N then has zero cohomology on the coefficient Hom space. Indeed it contains a central-to-it element acting through a single scalar unequal to 1 on that space. Its action induces the identity on group cohomology, which proves vanishing in every degree. Hochschild–Serre finishes the comparison on H.

At scale zero we can take g=XᵘZᵛ with rational coordinates and only powers of three in their added denominators; multiplication by old elements clears the other coordinates. If u has reduced 3-denominator 3ʰ>1, the element Y^(3ʰ) is in H∩N. On V₁ it acts trivially; under twisting the additional multiplier is Z^(±3ʰu), acting by a nontrivial cube root. The same normal-subgroup argument applies.

It remains to take g=Zᵛ with reduced 3-denominator 3ʰ>1. Now H contains all of N and the spatial generator X. Its minimal positive time exponent is a=3^(h−1), since v₃(25ᵇ−1)=1+v₃(b). Before the order-two reflection, H/N is generated freely by X and Tᵃ. On V₁, time is identity, while on gV₁ its a-th power acquires the scalar ω^((25ᵃ−1)v), which is nontrivial. The two modules restrict identically to N. On the finite semisimple N-coefficients in their Hom, positive N-cohomology vanishes as in claim 90 (the inverse 25-lattice maps on positive trivial-weight lattice cohomology are zero in characteristic five). On degree-zero N-invariants the action of Tᵃ is the stated nontrivial scalar. Thus the quotient group cohomology also vanishes, and exact invariants under the order-two symmetry preserve vanishing.

Equivalently every positive-distance geodesic from the fixed base vertex in the Bass–Serre tree gives a derived-Hom-orthogonal transported type on the common stabilizer. This calculation does not by itself identify an ambient finite-window autoequivalence whose positive iterates contain only those geodesic contributions. In a naive reflection completion, a chain of two immediate backtracks can contribute more than the identity: End_G((Res Ind)V₁) sees all its inequivalent simple summands.


## The induction quiver and its reflected edge

Let R be the group algebra in claim 90 and write B for index-nine induction and C for restriction. They preserve compacts and are biadjoint. Consider the derived category of diagrams (X,Y;f:X→Y,g:BX→Y). Reflection at the sink replaces Y by the fiber Y′ of (f,g):X⊕BX→Y. Its two new arrows Y′→X and CY′→X come from the inclusion in the fiber triangle and biadjunction. Reflection at the other sink now gives X′=fib(Y′⊕CY′→X). Applying the fiber/cofiber inverse at each step shows that the double reflection T is an autoequivalence. Its new arrows are X′→Y′ and BX′→Y′.

For a coefficient module W use the half-edge E(W)=(W,W;1,0). For every diagram M one has

    RHom(M,E(W)) ≃ RHom_R(Cone(g:BX→Y),W).

Indeed the usual arrow-category Hom complex is the fiber of RHom_R(X,W)⊕RHom_R(Y,W)→RHom_R(X,W)⊕RHom_R(BX,W). The first component is split through X by the marked identity. On its fiber the remaining component is precomposition by g.

For W=Vₙ, put Uₙ=ker(CBVₙ→Vₙ) using the index-nine Frobenius counit (its identity-coset summand is an isomorphism). Then TE(W) has Y′=BW, X′=BW⊕Uₙ. Its first map is the projection, its second map is zero on B²W and is the adjoint of Uₙ→CBW on BUₙ. Thus TE(W) is an extension of a diagram supported on Uₙ by E(BW). The positive transport is present in this single autoequivalence, and the other Mackey summands enter with specified arrows.

In a semisimple model where each simple has a unique simple induction successor with multiplicity one, these diagrams are representations of the incidence quiver of the resulting unoriented branching graph. Each source is one edge and its two arrows go to its endpoints. On a tree, the half-edge with one endpoint marked propagates after double reflection to the other endpoint together with all its other incident edges. They share a single copy of the endpoint. If the forward endpoint has degree d, the next sink reflection there has kernel of dimension d−2. Thus these reflections can send a wave back toward its start. The derived-intertwining vanishing for a genuinely reduced Bass–Serre word does not alone exclude such repeated-edge contributions. If the entire opposite side of a cut is an unbranched ray, waves moving down it give an isomorphism on the single rear arrow, so the displayed Hom test kills those waves. A finite leaf generally has a reflecting boundary.

For the raw Heisenberg ring the Mackey restrictions include nontrivial stabilizer representations; the tree paragraph describes the indicated semisimple combinatorial case, not a proved decomposition of its full Heisenberg category. It remains to show return vanishing, or to supply a different start/boundary condition, for an actual finite realization.
