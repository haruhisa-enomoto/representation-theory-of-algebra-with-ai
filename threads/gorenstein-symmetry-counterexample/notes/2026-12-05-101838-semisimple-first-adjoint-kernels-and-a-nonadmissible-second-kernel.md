# Semisimple first adjoint kernels and a nonadmissible second kernel

Date: 2026-12-05T10:18:38+09:00
Agent: Codex subagent kernel_iteration
Status: proved/agent

Over any field k let A be the path algebra of 1⇉2, with arrows a,b, and use right modules with path products in traversal order. Fix M=(k,k;1,0) as a right A-module. Take the product ring R=k×A×k×k×k and put scalar factors in positions 0,2,3,4 in that order. Define F on per R by a single ordinary square-zero coefficient. Its nonzero blocks, from source to target, are 0→1 with bimodule A as a free right A-module, 1→2 with bimodule A as a free left A-module, 1→3 with bimodule D M, and 3→4 with bimodule k. There are no other blocks. Here the index 1 denotes the whole Kronecker component. The induced endofunctor on finite perfect complexes has components

    F(U,X,V,W,Z) = (0, U⊗ₖA, X as a k-complex, X⊗ᴸ_A DM, W).

The base is split hereditary. This directed coefficient has F⁴=0 and its right adjoint G satisfies G⁴=0. Both regular finiteness tests for R⋉the coefficient hold. The kernel of F is the product of the two scalar factors in positions 2,4. The kernel of G is the scalar factor at 0. In fact the adjoint evaluated on (U,X,V,W,Z) has components at 0,1,3 given by RHom_A(A,X), the sum of the right adjoints on the two scalar branches evaluated on V,W, and Z. The functor RHom_A(A,−) detects X, and each scalar-branch adjoint has nonzero value on k, so vanishing of the middle direct sum forces V=W=0.

On the Kronecker input alone, F²(X) has only the fourth component X⊗ᴸ_A DM (i.e. the factor labelled 4). Thus the intersection of ker F² with the Kronecker component is the left perpendicular of M in per A. It has no classical generator. For an ordinary module X=(V,W;A_X,B_X), the two-term standard Kronecker Hom complex to M is

    V*⊕W* → V*⊕V*,       (p,q) ↦ (p−q A_X, −q B_X).

It is acyclic exactly when B_X is invertible. The full subcategory of such modules is the category of finite-dimensional k[t]-modules, with t acting by B_X⁻¹ A_X after identifying V and W. Kernels, cokernels, extensions and direct summands of modules in this subcategory agree with the corresponding operations in mod A. Each bounded complex in the perpendicular is a sum of shifts of such modules by heredity. Any fixed object involves only finitely many irreducible polynomials in the primary supports of its cohomologies. The objects with all cohomologies in those supports form a thick subcategory, by the cohomology exact sequence of a triangle and the stated closure properties. There are infinitely many monic irreducible polynomials over any field. Hence no fixed object generates the entire perpendicular.

Projection to the Kronecker summand maps ker F² onto that perpendicular since all source components are independent and the functors are additive. If ker F² were admissible, applying its adjoint projection to a classical generator of per R would give it a classical generator, and further projection would generate the perpendicular. This contradiction shows that ker F² is not admissible. In particular the first-to-second step of an admissible-kernel induction does not follow even from semisimplicity of both first kernels, hereditary ordinary base, ordinary coefficient and simultaneous regular finiteness. This construction treats a general coefficient; it leaves open additional constraints particular to D(rad²R).
