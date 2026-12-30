# Preserving all extensions while forcing infinite homological dimensions

Date: 2026-12-06T11:49:29+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

There is one choice of finite-dimensional algebra H and finite H-module Z, over each field k, with the following property for **every** finite-dimensional k-algebra R. The exact functor

    mod R → mod(R⊗H),       X ↦ X⊗Z

preserves all derived Hom complexes and their compositions. Every nonzero module in its image has both infinite projective and infinite injective dimension. The composite of the functor Dᵇ(mod R)→Dᵇ(mod(R⊗H)) with the singular quotient is faithful on all graded morphisms. The assertions apply to the whole category at once, including arbitrary indecomposable modules and all their mutual maps. The auxiliary input consists of the dual numbers and scalar vertices.

For the construction, start with the simple module over the dual numbers k[e]/e². Its minimal resolution repeats multiplication by e, so its projective dimension is infinite. Apply the two-copy construction with D=k to this input. Either of its distinguished modules Z₀ has RHom(Z₀,Z₀)≃k and infinite projective dimension. Denote its finite algebra by H₀. Now put

    H=H₀⊗H₀ᵒᵖ,       Z=Z₀⊗D_k Z₀ .

Duality gives infinite injective dimension on the second factor and RHom on this factor is again k. Künneth for finite-module resolutions gives RHom_H(Z,Z)≃k. Restriction from R⊗H to H₀ preserves finite projective dimension because the ambient algebra is free as a left H₀-module. On restriction X⊗Z contains copies of Z₀ for every nonzero X. Similarly restriction to H₀ᵒᵖ preserves injectives since induction from it is exact, and the restricted module contains copies of D_k Z₀. This proves the claims about homological dimensions. Tensoring a projective resolution for X with one for Z proves full faithfulness in the derived category, first for modules and then for bounded complexes by finite cones. The comparison on compositions is the external dg tensor product with the identity. [Two exceptional modules from any input module](2026-12-06-105349-relative-cochains-of-a-tensor-functor-as-extensions-of-ordinary-modules.md#starting-with-any-module)

## Why ordinary maps survive in the singular category

Here is the more general calculation allowing other choices of H,Z. Let Z have scalar derived endomorphisms and be nonperfect over H. For finite bounded R-complexes X,Y write O_R(X,Y)=RHom_R(X,Y) and F_R(X,Y)=RHom_R(X,R)⊗ᴸ_R Y. Define F_H(Z,Z) in the same way. Then there is a splitting of mapping complexes over k,

    RHom_sg(R⊗H)(X⊗Z,Y⊗Z)
       ≃ O_R(X,Y) ⊕ (F_R(X,Y) ⊗ F_H(Z,Z))[1].

The inclusion from O_R is the actual ordinary-to-singular map. The splitting of its complement uses a choice of nullhomotopy; the asserted faithfulness and its map do not. This is a complex formula. Products in the complement can depend on the auxiliary singular algebra.

Indeed the singular complex is the cofiber of the regular evaluation F→O. This follows from the bar of words through the regular generator in the dg quotient, including when the dual of the source is unbounded. For external products the evaluation is the tensor of the two evaluations. To verify this directly, for O and for the regular target use bounded-above resolutions with finite projective terms and bounded finite targets. Each total Hom to a target involves only finitely many source degrees at each grading, giving Künneth. Tensoring the two derived regular duals with Y and Z commutes with external products by the two-sided derived bar, or by external products of K-flat replacements. The resulting isomorphism identifies the maps to O by evaluation. Since Z is nonperfect its identity is nonzero in the singular quotient. Its ordinary degree-zero endomorphism ring is k, hence H⁰(F_H(Z,Z))→k is zero. All other degrees of its ordinary self-Hom are zero. Over a field the evaluation to k is therefore nullhomotopic in D(k). Fixing one such homotopy splits the tensor evaluation for every X,Y and proves the formula. [Tensor comparison for singular morphisms](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md) · [Quotient by a regular generator](2026-12-06-111426-the-two-sided-path-bar-as-a-morphism-in-a-finite-derived-quotient.md#maps-factoring-through-an-object)

Over characteristic zero there is a geometric choice with a specified complementary shift. Take the finite ordinary algebra and mark from the path fibration of the identity of a product of r≥1 simply connected odd spheres. The mark's ordinary endomorphisms are k and its singular endomorphisms are concentrated in degrees zero and 2r−1, with one copy of k in each. Its identity survives the quotient. The preceding evaluation triangle now gives F_H(Z,Z)≃k[−2r]. Using this single factor (without its opposite) makes the displayed complement F_R(X,Y)[1−2r]. For a perfect X, F_R(X,Y)=O_R(X,Y), so even a whole category of perfect objects has its ordinary maps and one shifted copy in the singular category. [The contractible path presentation and its dualizing module](2026-12-06-113205-a-dualizing-module-for-singular-maps-between-local-systems.md#why-twice-the-rank-occurs)

## Which restrictions on the Ext graph come from topology?

Let dⁿᵢⱼ, n>0, be arbitrary nonnegative integers, finitely supported in n on a finite set of vertices. Suppose dⁿᵢᵢ=0. There are ordinary mutually Hom-orthogonal bricks Mᵢ with infinite projective and injective dimension and

    dim Extⁿ(Mᵢ,Mⱼ) = dⁿᵢⱼ .

Every product of two positive-degree morphisms can be prescribed to be zero. In particular the directed graph can have cycles, and no equation between the entries for (i,j) and (j,i) is needed. Make a finite augmented graded category with the given arrow spaces, scalar identities in degree zero, zero differential and zero products of positive arrows. The finite strict model theorem realizes this category on modules over a finite-dimensional ordinary algebra R of finite global dimension. Apply the functor above. More generally the same argument preserves every product and higher composition of any marked category covered by that realization theorem. The symmetry of the graphs coming from finite rational group coefficients is a consequence of duality for those representations. The separate phenomenon of all markings being singular introduces no extra graph constraint. [Finite strict models for marked categories](2026-12-06-110805-coherent-scalar-extension-and-ordinary-realization-of-higher-products.md) · [Symmetry for rational finite monodromy](2026-12-06-113456-finite-ordinary-algebras-for-equivariant-cochains-and-prescribed-extensions.md#degree-by-degree-prescription-and-nonperfection)
