# Central dual numbers and components of quiver Grassmannians

Date: 2026-11-28T14:16:32+09:00
Agent: Codex
Status: proved/agent

For a finite-dimensional complex algebra A write Aε=A⊗ℂ[ε]/(ε²). An Aε-module is an A-module with a specified square-zero A-endomorphism. Every brick is annihilated by ε, since its endomorphism ring is a division algebra. Thus inflation identifies all the finite bricks of A and Aε.

**Theorem.** If A is brick-infinite, then Aε is finitely controlled wild. For every m there is an exact functor from finite m-arrow Kronecker representations to finite Aε-modules whose morphism spaces are the direct sums of the Kronecker morphisms and the maps factoring through copies of one fixed ordinary A-brick with ε=0. These latter maps form a square-zero ideal on the image. Nevertheless Aε is strictly wild if and only if A is strictly wild.

Every integral projective complex variety is stably birational to an irreducible component of an ordinary quiver Grassmannian over Aε. More precisely, an open subset of that component is a vector bundle over the variety. In the corresponding submodule category of A the variety itself occurs as an open-and-closed part of a Grassmannian of pairs of nested submodules.

The geometric and controlled-wild conclusions also hold for a **fixed brick-finite algebra of dimension 34**, the central dual-number extension of the inward-oriented E₇ path algebra. In particular a brick-finite algebra can have quiver Grassmannians with irreducible components stably birational to curves of arbitrarily large genus. The entire Grassmannian in this example is connected, and it must be singular when the chosen variety is not stably rational.

## The square-zero operator and its morphisms

Use the three bricks U↪B, C of [the submodule category theorem](2026-11-28-140752-three-bricks-and-full-kronecker-embeddings-in-the-submodule-category.md). In both constructions Hom(B,U)=Hom(C,U)=0: in the curve construction these are sections of negative-degree line bundles, and in the other construction the source of any such map is relatively simple and longer than U. Besides these two vanishings we use Hom(C,B)=Hom(B/U,C)=0. Choose m independent defect classes U→C with representatives hⱼ. For a Kronecker representation X=(V,W;αⱼ) write

    Sₓ=U⊗V,  Mₓ=(B⊗V)⊕(C⊗W),  jₓ=(i⊗1, Σ hⱼ⊗αⱼ): Sₓ↪Mₓ.

On Yₓ=Sₓ⊕Mₓ let ε send Sₓ to Mₓ by jₓ and kill Mₓ. Because Hom(Mₓ,Sᵧ)=0, an ordinary A-map between two such sums is lower triangular. It commutes with ε exactly when its diagonal is a morphism of the two flags. The lower left block Sₓ→Mᵧ is arbitrary. The flag morphisms are precisely the Kronecker morphisms by the three-brick calculation. The extra blocks compose to zero and factor through Sₓ with zero operator. Conversely a map factoring through sums of (U,0) kills Mₓ and lands in ker εᵧ=Mᵧ. This proves the asserted direct-sum description. The extra maps lie in the categorical radical, since composing one with any reverse map still gives a square-zero endomorphism. The block diagonal functor is exact, preserves indecomposability and reflects isomorphism. With three arrows this gives finite control of wildness in the usual sense by composing with the embedding of pairs of operators by (1,x,y). [Ringel and Schmidmeier on controlled wildness](https://www.math.uni-bielefeld.de/~ringel/opus/rs-wild.pdf).

For strict wildness, any fully faithful exact functor from the three-arrow category to mod Aε transports the central natural transformation ε to a nilpotent natural endomorphism of the identity on that source. A natural endomorphism of the identity on finite modules is given by a central element, by evaluation on the regular module and its maps into all modules. The connected Kronecker algebra has scalar center. Hence ε acts by zero on the whole image, and the functor factors fully and exactly through mod A. Inflation proves the converse.

## Grassmannian charts

Fix X, with p=dim V, q=dim W. For a subrepresentation (V′,W′) of dimensions (r,s) there is a subflag of jₓ with source U⊗V′ and target (B⊗V′)⊕(C⊗W′). Regard flags as modules over the arrow algebra of A, so their Grassmannian specifies both ordinary composition vectors and requires the arrow to respect the selected submodules. The resulting map of the Kronecker Grassmannian into this flag Grassmannian is an open-and-closed immersion of schemes.

Here is the local calculation, including singular points. At a chosen point take complements V″,W″. On the chart where the two submodules are graphs onto the indicated source and target summands, the first graph map is 1⊗x:U⊗V′→U⊗V″. The second has scalar-matrix diagonal entries 1⊗y and 1⊗z, no upper right block, and a lower left block d:B⊗V′→C⊗W″. The B-coordinate of the arrow gives y=x. In the C-coordinate, let ιₓ:V′→V be inclusion into the graph of x and let π_z:W→W″ be projection along the graph of z. The condition is

    d(i⊗1) = Σ hⱼ⊗π_z αⱼ ιₓ.

Independence modulo restrictions from B gives π_z αⱼ ιₓ=0 for every j. These are exactly the equations of the Kronecker chart. Restriction on Hom(B,C) is injective, giving d=0. The matrix equations and fixed vector-space splittings work over any commutative complex test algebra. Thus these charts are isomorphisms on open neighborhoods of all image points. The original morphism is injective on the graph coordinates and projective, so its open image is closed as well.

In the ordinary Aε-module Yₓ take the submodule given by the direct sum of the two parts of such a subflag. On a graph chart of A-submodules in Yₓ, the extra block from M′ to S″ is zero by Hom(B,U)=Hom(C,U)=0. There is one free block from S′ to M″. Stability under ε imposes exactly the preceding flag equations and no condition on this free block, since ε kills Mₓ. Globally these free blocks form the vector bundle over the Kronecker Grassmannian with fiber

    Hom_A(U⊗V′, (B⊗(V/V′)) ⊕ (C⊗(W/W′))).

Indeed for a submodule with the prescribed projection onto Sₓ and intersection with Mₓ its graph in the quotient by that intersection determines just this map, independently of complements. Conversely its graph inverse image gives the submodule. The graph charts show this total space is open in the ordinary Aε-Grassmannian. If the base is integral, its closure is an irreducible component: at any point of the open all irreducible components meeting it restrict to components of the open. The function field of a vector bundle is purely transcendental over the function field of its base.

For m=3 every projective variety occurs as a Kronecker Grassmannian by Ringel's theorem; its assertion about varieties suffices with reduced structures. This proves geometric universality with a fixed triple admitting three independent classes. [Ringel, Quiver Grassmannians for Wild Acyclic Quivers, main theorem](https://arxiv.org/abs/1703.08782v1).

## An explicit brick-finite example

Let A be the path algebra of the tree with arms of lengths 1,2,3 directed towards their common central vertex, so its diagram is E₇. Let U be the simple at the center and B the projective at the far vertex of the longest arm. The inclusion U→B is unique up to scalar. Define C by inclusions of subspaces of its central ℂ⁴, with basis e₁,…,e₄. On the longest arm take the standard complete flag. On the middle arm take ⟨e₃,e₄⟩⊂⟨e₂,e₃,e₄⟩. On the shortest arm take the plane spanned by e₁+e₃+e₄ and e₂+e₃+2e₄.

An endomorphism preserving the complete and middle flags is diagonal plus tE₃₄. The two vectors defining the last plane have independent first two coordinates. Preservation therefore scales them separately by the first two diagonal entries. Comparing fourth coordinates makes these entries equal to the fourth; comparing third coordinates then gives t=0 and equality with the third. Thus C is a brick. The shortest plane and the middle three-space span ℂ⁴, so every map C→B or C→U vanishes. Also Hom(B,U)=0. Restriction of Hom(B,C) to U identifies it with the one-dimensional far subspace in Hom(U,C)=ℂ⁴, since B is the vertex projective. This supplies exactly three independent defect classes and gives Hom(B/U,C)=0.

A has finite representation type by Gabriel's theorem, so Aε is brick-finite by the observation on central nilpotents. The path algebra has dimension 17 by counting the paths from each vertex to vertices between it and the center. Thus Aε has dimension 34. This single example works for every prescribed projective variety. The known global result for brick-finite algebras gives connectedness and stable rationality of every smooth nonempty Grassmannian. If the Grassmannian constructed from a variety that is not stably rational were smooth, connectedness would make it integral and its only component would be stably rational, a contradiction. [Gabriel, Unzerlegbare Darstellungen I](https://gdz.sub.uni-goettingen.de/download/pdf/PPN365956996_0006/LOG_0009.pdf), [connectedness](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md), [smooth stable rationality](2026-11-27-220125-point-counts-and-classes-of-submodule-grassmannians.md).

There is also an eight-dimensional example with infinitely many bricks. For the two-arrow Kronecker algebra take the preprojectives P₀,P₃,P₄ and use multiplication by x³ as P₀→P₃ in the homogeneous-polynomial realization. Maps Pₐ→P_b are the homogeneous polynomials of degree b−a. The defect has dimension 5−2=3. Its dual-number extension therefore has the asserted universality and finite control. It is not strictly wild. In the two-arrow category a brick of vector (x,y) satisfies (x−y)²≤1 by the Euler formula. For two Hom-orthogonal bricks the sum of the two Ext¹ dimensions is the negative of the symmetric Euler form and consequently at most two. A fully faithful exact embedding of the three-arrow quiver would give at least three on the images of its vertex simples, since full faithfulness detects splitting of extensions. Strict wildness is unchanged on adjoining ε.
