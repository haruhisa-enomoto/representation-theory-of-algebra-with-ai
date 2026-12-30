# Divisors on the line in submodule Grassmannians

Date: 2026-11-28T10:42:41+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field of any characteristic. The following are equivalent.

1. A is E-infinite.
2. Some finite M has submodules B⊂H with B a brick and H a nonsplit extension of B by B with the given bottom copy, and the incidence scheme Gr_[B](M) is reduced locally at B.

In the second condition one can take M and M/B to be bricks and the Grassmannian to be smooth of dimension one at B. The repeated brick occurs as the collision of two distinct members of a family. There is a common construction for all higher collisions.

**Theorem.** For E-infinite A there are bricks Y₀,Y₁,… and a nonempty open O⊂P¹ parametrizing pairwise Hom-orthogonal bricks B_x of a single class b. For n≥r≥1 the Grassmannian Gr_{rb}(Yₙ) has a closed irreducible component isomorphic, with its reduced structure, to Symʳ(P¹)=Pʳ. Its points parametrize kernels with fixed quotient Yₙ₋ᵣ. The ambient Grassmannian is smooth of dimension r at every divisor supported in O, including all its multiplicity diagonals there. A divisor with distinct support there has kernel the direct sum of the corresponding bricks. A multiplicity s at x instead contributes the image of the length-s Jordan block from the tube at x. The Plücker line bundle on this component is O(dim Yₙ₋ᵣ), using the total Plücker polarization after passing to a basic algebra.

## The quotient associated to a binary form

Use the existing exact k-linear functor F from the finite two-arrow Kronecker category to mod A. It is fully faithful on the additive category of all preinjectives and the tubes with parameters in O. Put S_j=k[X,Y]_j, S₋₁=0. Use I_j=(S_j*,S_{j−1}*) with arrows dual to multiplication by X and Y. Write Y_j=FI_j, and B_x=FR_x for the regular simple at x. [The simultaneous Kronecker functor](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md).

For any nonzero form g of degree r the duals of multiplication by g give an epimorphism Iₙ→Iₙ₋ᵣ. These maps are exactly the linear space of Kronecker morphisms between the two objects. One can see this by dualizing to the preprojectives: commuting with multiplication by X and Y forces the shifted map of homogeneous pieces to be multiplication by a single form. This includes n=r where Hom(Iₙ,I₀)=Sₙ. The kernel K_g has spaces of dimension r at both vertices. For the divisor D of g these are dual to the restrictions of O(n) and O(n−1) to D, by the elementary exact sequences for multiplication by g on P¹. On a chart containing D, trivialize by a linear form nonvanishing there. One arrow is then the identity and the other is multiplication by the affine coordinate on the dual of the coordinate ring of D. Its Jordan blocks have lengths equal to the multiplicities at each point. In particular all these statements also hold at repeated roots in positive characteristic.

Full faithfulness gives Hom_A(Yₙ,Yₙ₋ᵣ)=S_r and End_A(Yₙ₋ᵣ)=k. Every nonzero map is epic by exactness. The universal epimorphism on P(S_r) has target Yₙ₋ᵣ⊗O(1); its kernel defines the asserted morphism to the Grassmannian. This morphism is a closed immersion. In fact the fixed-quotient map from the projective space of epimorphisms is a monomorphism of schemes: locally on any test scheme, two maps to the same constant quotient with the same kernel differ by an automorphism of that quotient. The endomorphism equations are constant linear equations over k and their solution space after any base change consists of scalars. Thus the maps define the same projective line. Properness upgrades the monomorphism to a closed immersion. Taking determinants of the universal quotient gives the Plücker formula.

If D is supported in O the tangent space at FK_g is Hom_A(FK_g,Yₙ₋ᵣ)=Hom(K_g,Iₙ₋ᵣ). It has dimension r. Indeed on the affine chart just used a map from a regular length-s block to I_m is determined by one row functional on its s-dimensional space: the two truncation arrows successively determine the remaining rows as its products by the block matrix. For m=0 there is just the original functional. Sum over the support of D. The embedded Pʳ already has local dimension r at this point, so the local ring of the ambient scheme is regular of dimension r. The closed Pʳ is the unique component through the point and agrees with the ambient scheme locally there.

## A smooth point detecting a nonsplit self-extension

At n=2 choose x∈O. The kernel for the divisor x embeds in the kernel for 2x, since the epimorphism for the quadratic factors through that for the linear form. Thus B_x⊂F K_{2x}⊂Y₂. The middle submodule is the nonsplit length-two self-extension of B_x coming from its tube, by full faithfulness there. The r=1 assertion gives a smooth curve germ at B_x with brick quotient Y₁.

Conversely, in E-finite type every brick has injective first-order character. The flag 0⊂B⊂H in the second condition supplies a tangent to Gr_[B](M) on which some tautological radical trace has nonzero derivative. The trace is a nilpotent regular function, contradicting local reducedness. [The trace calculation for a repeated brick factor](2026-11-28-104138-tautological-traces-and-reduced-submodule-grassmannians.md).

One may allow I⊂U⊂H⊂M with U/I≅H/U≅B in the same criterion, testing local reducedness in Gr_[U](M) at U. The same trace argument proves sufficiency, and the construction supplies necessity with I=0. This gives a geometric distinction between a moving regular brick and the double of the simple of k[x]/(x²), whose unique submodule point in the regular module is nonreduced.

## Canonical implications

The existence of one nonsplit doubled brick at a reduced submodule point characterizes E-infinitude. Starting with an arbitrary infinite set of bricks still does not produce this flag. Higher multiplicities describe symmetric-power components on the E-infinite side of the criterion.
