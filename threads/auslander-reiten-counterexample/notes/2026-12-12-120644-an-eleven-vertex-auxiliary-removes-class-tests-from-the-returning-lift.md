# A fixed auxiliary object removes all class tests from the returning lift

Date: 2026-12-12T12:06:44+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Here is a lifting argument for the finite-field refutation that requires **no computation of either a vertex class or a torsion class on the charts**. It also requires no separate lifts of the two one-sided graphs. The cost is a fixed auxiliary category on eleven vertices. Its marked object is presilting of class zero. The useful feature is stronger than that equality. The left perpendicular of the object contains an integral basis of the whole projective lattice.

[Zero-class presilting objects](../../self-orthogonal-pathologies/notes/2026-12-03-205530-indecomposable-presilting-complexes-of-class-zero.md) were already known in the repository (self-orthogonal-pathologies, claim 76, proved/agent). We give a direct small dg construction with the perpendicular basis and use it to lift arbitrary compatible pairs. A related [two-arrow stabilization](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md) uses separate one-sided lifts. The proof by cones below explains the difference.

## A module on two graded lines

Use left modules and cohomological degrees over any field. Use a free dg algebra R with generators

    |a| = |u| = |v| = 0,       |x| = 1,        |w| = −1,
    da = dx = 0,        du = ax,       dv = x(1−a),       dw = av − u(1−a).

The two terms in d²w cancel. Give a,x weight one, u,v weight two and w weight three. On V with basis e₀,e₁ in degrees 0,1 take zero differential, a the projection onto e₀ and x the map e₀ ↦ e₁, zero on e₁. The other letters act by zero.

The derived endomorphisms of V have one copy of k in degrees 0 and 3 only. Here is the calculation in the free symbol resolution. First retain only the vertex and the a variation. This quotient is the two-column commutator complex for a. Its cohomology is the two diagonal lines in degree zero and the same two lines of a variations in degree one, since the eigenvalues 0,1 are distinct. The kernel is the complex of variations on x, then u,v, then w. On each matrix position it is the two-scalar Koszul complex for left multiplication by a and right multiplication by 1−a, up to signs. The shifts added to the degrees of the underlying matrices are 0,1,1,2. Thus only the entry e₀ ↦ e₁ survives, in degrees 1,2,2,3. The connecting map from the two degree-zero scalars is their difference on x. The two degree-one diagonal variations of a act by δa x and −x δa on u and v, an isomorphism onto the two degree-two entries. This proves the assertion. In particular the cubic is represented by the indicated single variation of w.

The following endomorphism σ fixes the module and kills its cubic.

    a ↦ a²,      x ↦ x,      u ↦ au,      v ↦ v(1+a),      w ↦ aw(1+a).

The differential commutes with σ by 1−a² = (1−a)(1+a). Its action on the cubic vanishes by the left factor a on the output e₁. This works also over 𝔽₂.

## Eleven vertices and the negative class

For n ≥ 3 use the interval Bₙ of R. Its vertices are 0 through n, with maps i → j given by words of weight at most j−i, composition by multiplication. The empty word gives the link between adjacent vertices. This is finite directed with scalar diagonal. By the [weighted window theorem](2026-12-08-093449-independent-proof-of-the-finite-window-step-for-the-arc-counterexample.md#a-the-window-theorem), including for generators of either sign, folding the links is a homological localization to R. Thus V on every layer with identity links, denoted Vₙ, has the calculated endomorphisms. Since the weight of each σ-image is at most twice the weight, the identity and σ give dg functors B₃ → B₆ sending layer i to 2i. Let r,s denote the two restrictions to B₃-modules. Both take V₆ to V₃. Their actions on the cubic are respectively identity and zero by the commutative squares with folding.

For X over B₃ and Y over B₆, and j = r,s, use the test

    Lⱼ = fib( RHom(X,jY) ⊕ Homₖ(X₁,Y₀) → Homₖ(X₀,Y₀) ),

where the arrow is evaluation at zero minus precomposition by the link X₀ → X₁. Write lⱼ for the projection onto Homₖ(X₁,Y₀). At the marked X this fiber projects by a quasi-isomorphism to the first summand. Take the mixed complex to be the fiber of

    Lᵣ ⊕ Lₛ → D RHom(rY,X),        D = Homₖ(−,k).

Postcompose lᵣ − lₛ with the word a : Y₀ → Y₂, then use the transpose of evaluation at layer one of B₃, with (rY)₁ = Y₂. The transpose uses the graded trace pairing. **The projection a is essential.** The supertrace of the identity on V is zero, whereas the supertrace of a is one.

As in the [mixed coefficient construction](2026-12-12-114851-a-leaf-and-a-square-give-the-signed-orbit-on-42-vertices.md#the-one-mixed-coefficient), these tests are represented by finite perfect bimodules. Root tests use vertex pairs. Ordinary Hom tests use the first diagonal extended on its target along the indicated dg functor, reversed duals the exchanged perfect dual before extension. The fiber of tests comes from a cofiber of coefficients. Finite directed bars give finite models. Form the triangular dg category W with blocks B₃,B₆ and this crossing. Its marked object Z has components V₃,V₆ and the two identities with the shared identification X₁ = Y₀ and zero homotopies. Their difference is zero, so this is a lift to the mixed fiber.

Maps of the marked diagram are the fiber of the two endpoint endomorphism complexes mapping to the mixed test. In degree three the maps to the two ordinary tests have matrix (b−a₀,−a₀) on the two cubic coefficients a₀,b, hence are invertible. In degree zero the three columns are

    k² → k² → k,        (a₀,b) ↦ (b−a₀,b−a₀),       (c,d) ↦ c−d.

The last arrow has coefficient one by the supertrace above. The reversed dual has one further term in degree −3 which contributes in degree −1 to the final fiber. These are all the groups. In particular the projection of the identity to the two vertices is the common identity. Thus

    H* RHom_W(Z,Z) = k in degrees 0 and −1 only.

This calculation can equally be made in two steps by taking the mixed fiber first. There is no possible higher differential from the remaining degree −1 term in the last column.

## A basis of the left perpendicular

Let pᵢ be the vertex projective on one of the two intervals. The cones of the consecutive links on projectives have zero maps to Z in all degrees and generate all differences of consecutive projective classes. We give one more test per interval. On a module M use the total of the three complexes M₀, M₁ and M₂[−1] with differential

    ( d₀,   0,    0  )
    ( x,    d₁,   0  )
    ( c,    a,   −d₂ ),        c = 1−a+u : M₀ → M₂.

All entries use their indicated layer endpoints, with empty words padding the degree-zero terms. This squares to zero by dc = ax. It is represented contravariantly by a finite complex of the three vertex projectives with class [p₀]+[p₁]−[p₂]. Indeed it is an iterated cone of the three evaluation functors with the displayed nullhomotopy, or one can take the Yoneda transpose of the triangular differential.

On Vₙ the three pairs are e₀ in layer zero to e₁ in layer one, e₁ in layer zero to e₁ in the shifted last layer, and e₀ in layer one to e₀ in the shifted last layer. All three coefficients are one. This test is therefore acyclic. Its class modulo link differences is one generator.

Use these projective complexes in each block of W, inducing the vertex projectives to W. Mapping them to Z is the same as testing the appropriate component. This gives eleven objects Tᵢ with

    RHom_W(Tᵢ,Z) = 0,     [Tᵢ] an integral basis of K₀(perf W).

In particular [Z] = 0, also seen directly from its two opposite grades at each vertex. Here the projectives are a basis by directedness. This is the additional information that will let us cancel arbitrary classes on **both** sides of a bimodule.

## A finite bimodule of class zero that fixes the mark

Use the perfect right dual Tᵛ = RHom_W(T,W) of a left projective complex. The external projectives Tᵢ ⊠ Tⱼᵛ have classes forming an integral basis of K₀(perf Wᵉ), by the vertex-pair basis and the two unimodular changes above. Write the class of the diagonal Δ_W in this basis. Adjoin to Δ_W the opposite signed sum of those exterior products, realizing negative multiplicities by a shift by one. Call the resulting finite perfect bimodule J. This recipe uses only the ordinary finite diagonal and integer matrices of size eleven in each variable. Then

    [J] = 0,         J ⊗ᴸ_W Z ≃ Z,          RHom_W(J,Z) ≃ Z.

Indeed each added term applied to Z vanishes by the test for Tⱼ. Its right adjoint applied to Z vanishes by the test for Tᵢ. The diagonal acts by identity. These assertions include the genuine counit.

## Lifting arbitrary compatible pairs after this single stabilization

Let B₀,B₁ be finite directed dg windows, and q₀,q₁ homological localizations at finitely many perfect tests, with targets S₀,S₁. Morita identifications of the targets are allowed. In the bimodule category write L,R for extension in the first and second variable. A compatible pair consists of perfect objects P_L over S₀ ⊗ B₁ᵒᵖ and P_R over B₀ ⊗ S₁ᵒᵖ, with a specified equivalence RP_L ≃ LP_R. Denote the entire datum by P.

**Lifting theorem.** Replace each window and each chart by its product with W, with the identity in the W direction. There is a finite perfect bimodule whose two restrictions, with their identification, are P ⊠ J.

Here is a cone proof. We include the compactness arguments to avoid hypotheses about the individual images in Grothendieck groups. Work with derived modules and homotopy pullbacks. The functor j from the global bimodule category to compatible pairs has a fully faithful right adjoint. Restrict the two objects and their overlap back to the global category and take the homotopy pullback over the overlap. Adjunction in each variable gives the mapping formula. Applying either extension recovers its prescribed side, since restriction is fully faithful there and extension in the other variable commutes with it.

A pair with perfect sides is compact. Mapping out of it is a finite homotopy limit of the two side map complexes and the overlap map complex, all commuting with filtered homotopy colimits. The overlap is perfect by extension. Resolve the right adjoint image by a semifree resolution built in successive integer stages. It is the filtered union of finite cell submodules because each cell differential has finite support in earlier stages. Applying j and factoring the identity shows that the pair is a retract of j of a finite object. This argument also applies to the stabilized windows.

The image of finite objects is closed under cones of arbitrary maps between their images. Here are details of the finite denominators in this statement. The joint kernel is generated by the exterior products of the two sets of killed perfect tests, with duals for an opposite variable. To see this, write Γᵢ for the fiber of the unit of the localization in variable i, with restriction back understood. The two operations commute. The joint kernel consists of objects fixed by Γ₀Γ₁. The operation is exact and preserves sums. On vertex pairs its values are exterior products of the one-variable fibers, each generated under cones and sums by its own tests. This proves the kernel assertion, since the vertex pairs generate. In the stabilized case include the W vertices in the one-sided tests.

For a finite target Y repeatedly take the cone of evaluation from each joint test tensored with its Hom complex into the current object. The colimit is right orthogonal to the joint tests since all maps from shifts of any test die at the next stage. Each step is unchanged by j, so the colimit computes the right adjoint applied to jY. Each finite stage is perfect because the window is proper and the tests are finite in number. A map jX → jY with X finite therefore comes from a map X → Y′ into one finite stage. Its cone lifts the required cone. This proves the closure assertion.

In particular for each perfect pair A, the pair A ⊕ A[1] lifts. In an image A ⊕ A′ as above, take the cone of the endomorphism zero on A and identity on A′. Two shifts of A of opposite parity also lift together. Starting with j = i+1, take the map

    A[j] ⊕ A[j+1] → A[i] ⊕ A[j]

equal to that identity and zero on the other blocks. Its cone is A[i] ⊕ A[j+2]. Iteration with i the smaller index proves the assertion.

A finite filtered pair lifts whenever the direct sum of its graded pieces lifts. For a triangle U → V → T → U[1], suppose U ⊕ T lifts. Map it to U[1] ⊕ U by the connecting morphism on T and the identity on U. The cone is V[1], so V lifts. To assemble a filtration, include the as yet unassembled factors as unchanged direct summands of T and V, with zero connecting maps on those terms.

Apply this to a projective cell filtration of J. A finite such model exists by directedness of Wᵉ. Each factor is a shift of a vertex pair. Vanishing of [J] means precisely equal numbers of even and odd occurrences of each vertex pair. After exterior product with P the graded sum lifts by pairing the opposite parities just proved. The filtration then lifts P ⊠ J, as claimed. No basis of a chart projective and no calculation on a double chart entered this proof.

## Consequence for the refutation

Take a finite directed window B with two such localizations to the same smooth chart S. Write u,v for their fully faithful restrictions on left modules and suppose vMᵢ ≃ uMᵢ₊₁. Use the first localization on the left and the opposite of the second on the right. The two sides of P are the diagonal of S restricted in the other variable, with the usual overlap identification. They are perfect on their respective sides. Indeed using the window diagonal on the window side gives a finite resolution with the other factor an extended vertex, hence perfect. The overlap is the diagonal by homologicality. This includes vertices going to sums or more general perfect objects.

Let K lift P ⊠ J and take G = K ⊗ᴸ − with right adjoint F. The two restrictions give

    G(vM ⊠ Z) ≃ uM ⊠ Z,           F(uM ⊠ Z) ≃ vM ⊠ Z.

The identities are natural, using the diagonal summand of J and the vanishing of both extra actions. The counit on uM ⊠ Z is an isomorphism. Both it and its source lie in the family u(−) ⊠ Z. The functor F is fully faithful on that family. To see this on all graded maps, the left restriction gives F on every uM ⊠ N as vM ⊠ RHom_W(J,N), and on maps between copies of Z the latter functor acts by the identity after projection to the diagonal summand. Use the exterior Hom formula, with the W inputs perfect. Testing the counit against this family now proves the assertion by adjunction.

In particular, if the marks were orthogonal and presilting, their products with Z have the same two properties. Apply this to [the leaf and its square](2026-12-12-114851-a-leaf-and-a-square-give-the-signed-orbit-on-42-vertices.md). For this route one needs the mixed-map calculation and compatibility of localizations in that proof. **Its final based comparison and the separate root and bulk lifts can be omitted.** The [one-line construction](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) gives an ordinary finite-dimensional ARC algebra and witness over each finite field. The auxiliary mark contributes a further degree −1 class, which causes no positive self-map. The dg window here has 42·11 vertices. This is an alternative to the unstabilized 42-vertex result when simplicity of the lifting argument matters. It does not bound the size of the finite stage lifting the pair.
