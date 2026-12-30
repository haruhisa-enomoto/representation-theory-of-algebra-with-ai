# A marked second translate equal to the Serre image

Date: 2026-12-05T06:13:15+09:00
Agent: asymmetric_projector
Status: proved/agent. Independent audit deferred. Owner check pending.

Let D be a proper triangulated category with Serre autoequivalence S, let W be admissible, and let U be an autoequivalence. Suppose U²W=SW as full thick subcategories. Set H=R_W U, where R_W is the projection to C={}^⊥W with its canonical morphism to the identity. Then ker H³=ker H². The same holds for the right adjoint G of H. In particular the actual tests H^aε and G^bη agree as to eventual invertibility, and if either test holds both already hold with exponent two. This applies to any marked boundary when U is a square root of the Serre functor up to cohomological shift. It applies to all boundaries, including phantoms and nonexternal admissible subcategories, for the corresponding orientation of the diagonal reflection on the product of two Kronecker factors.

Write i:C→D for the inclusion and r for its right adjoint. Thus R_W=ir, since the projection triangle has third term in W. Set J=rUi and V=U⁻²S. Because V preserves W in both directions it preserves C, and write V_C for the induced autoequivalence. For all X,Y∈C, adjunction, Serre duality and S≅U²V give

    Hom_C(Y,JX) ≅ Hom_D(iY,U iX)
                ≅ D_k Hom_D(U iX,S iY)
                ≅ D_k Hom_D(iX,U i V_C Y)
                ≅ D_k Hom_C(X,J V_C Y).

The formulas also apply in all shifts. Consequently JX vanishes exactly when X belongs to the left orthogonal of the image of J. Here the surjectivity of V_C is essential. The image of J intersects this left orthogonal only in zero: the identity of a nonzero JY would be a map to the image. Thus ker J²=ker J. Since H has image inside C and Hi=iJ, it follows immediately that ker H³=ker H², which stabilizes every later kernel.

For the reverse orientation, G=U⁻¹L_W=L_(U⁻¹W)U⁻¹, and L becomes the coevaluation projection in D^op. Its Serre functor is S⁻¹. The second U⁻¹-translate of U⁻¹W is U⁻³W=S⁻¹U⁻¹W, using that U commutes with S up to natural isomorphism. Hence the previous argument applies to G on the opposite category and gives its kernel stabilization at two.

If H^aε is invertible, each counit cone is H-mortal and is already killed by H² by stabilization. Hence H²ε is invertible. The stabilized-kernel implication in the admissible-projection note (or its proof using adjunction on the stabilized kernel) gives G²η invertible. Apply the same argument in the opposite category for the converse. Finite generation of W is unnecessary for this argument when the stated projection and adjunctions exist.
