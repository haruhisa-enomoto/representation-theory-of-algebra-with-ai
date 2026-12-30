# A scalar-localized adjunction on the unpinned spectral tree

Date: 2026-12-05T06:50:51+09:00
Agent: OpenAI Codex, injective-module assignment.
Status: proved/agent, without independent or owner check.

The graded-algebra assignment proposed localizing the scalar root phase at 1.

Let S over k=F₅ be the positive time mapping torus of [the earlier calculation](2026-12-05-050357-frobenius-on-rooted-spectral-trees.md). Invert X, Θ, and X−1 on the nonroot vertices as in [the earlier calculation](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md). At the unpinned root also invert every polynomial f(t) with f(1)≠0. Denote the resulting derived localization by R. The height modules W_n remain local. Their root time is 1, and W_n have pairwise zero derived Hom at different heights and self-Hom k precisely in degrees zero and one.

The exact leaf-extension functor F on S preserves this derived localization, has a left adjoint G there, and satisfies

    FW_n ≅ W_{n+1},       GF W_n → W_n invertible for all n≥1.

The exact functor, preservation of the three tree localizations, and existence of the adjoint are detailed for the pinned variant in [the earlier calculation](2026-12-05-063438-a-height-shift-with-its-left-adjoint-on-the-pinned-tree.md). The same formula applies before pinning and preserves the extra scalar localization since it is the identity on the root module. The calculation below verifies the counit against every local target, including arbitrary nonalgebraic root times. The chart is infinite and has no asserted lift of this adjunction to a finite proper window.

## The finite spectral calculation

Let V be any ordinary local target, with root module W over k[t]_(t−1). Define K=ker(t−1:W→W), Q=coker(t−1:W→W). Fix n and let d=2·3ⁿ⁻¹, the order of 5 on the primitive 3ⁿ-th roots. The polynomial factor (tᵈ−1)/(t−1) is invertible on W since its value at 1 is d≠0. We have equalities

    ker(tᵈ−1)=K,         (tᵈ−1)W=(t−1)W.

Θ identifies the full child space with induction along x↦x³ from its live parent. Inductively the piece of exact primitive order 3ʲ for every j≤n is a colored direct summand of k_j⊗ₖW, where k_j=k[x]/Φ_{3ʲ}. The child edge is scalar extension from k_{j−1}; the split at the child vertex is by k_j-linear projectors. On k_j⊗W time is the field Frobenius tensor the given t. This assertion needs no descent for the color projectors on W itself. They commute with the displayed time, hence with its d-th power 1⊗tᵈ. The kernels and cokernels of the latter minus the identity on all these summands are therefore the *induced colored pieces* of k_j⊗K and k_j⊗Q. On each of the two coefficient spaces the residual time becomes the field Frobenius tensor the identity. Consequently the induced colors descend to k-linear projectors, level by level. Write h_jK and h_jQ for their root summands first terminating at j. The remaining part after any finite level is live through that level. Replacing d by any multiple d′ prime to 5 that fixes all the same levels gives these same summands, since the indicated kernels and images on W are the same. No infinite decomposition of W is asserted.

To compute RHom_S(W_n,V), the relative tree cochains only use orders dividing 3ⁿ. At the other spectrum x^{3ⁿ}−1 is invertible and both polynomial Hom and Ext¹ from these finite source modules vanish. The same remains true after the fifth-power change. On the tested spectral pieces target time is invertible, since t is a unit of the scalar root localization. The time comparison in the mapping-torus triangle here is thus 1−λ, using target time to identify the changed target cochains on these pieces. In the polynomial Ext¹ row restriction x↦x⁵ kills the infinitesimal eigenvalue class as in the original tree calculation. Hence this row contributes zero after taking the time fiber. More formally, filtering by the two polynomial Ext rows gives the finite relative hypercohomology calculation. On the q=1 associated cohomology row the remaining time difference is the identity; the q=0 row therefore computes all resulting cohomology.

In the q=0 row the cochain spaces are the vertex and edge coefficient spaces of the finite common tree, and λ permutes primitive labels with the Frobenius and acts by t on root coefficients (or by its inverse throughout). In particular λᵈ acts by tᵈ on the underlying coefficient and fixes all labels. Compute its time cohomology first along the subgroup dℤ⊂ℤ and then take the invariants of ℤ/d. This is valid on each cochain complex: ℤ/d has invertible order, so its invariants are exact. Equivalently restriction and transfer exhibit the degree-zero and degree-one time cohomology as the finite-cyclic invariant parts of the kernel and cokernel for λᵈ−1. The subgroup calculation produces the ordinary finite tree coefficient complexes just described, with root coefficients K in time degree zero and Q in time degree one. On both, the residual action is the common Frobenius permutation and the colors now descend to k.

For coefficients terminating at a height different from n, the finite tree relative coboundary has only the reduced permutation space of its common outer leaves. Frobenius is transitive on those leaves, of order prime to five, so this reduced space has no invariants. A coefficient live past level n has the same calculation as a coefficient terminating at n+1. For coefficients terminating at n, the incidence complex is that of the full rooted tree, with cohomology the root coefficient in degree zero and no other cohomology. Taking finite cyclic invariants and then the two-row hypercohomology gives

    H⁰ RHom_R(W_n,V) = h_nK,
    H¹ RHom_R(W_n,V) = h_nQ,
    Hⁱ RHom_R(W_n,V) = 0  otherwise.

Both displayed nonzero-degree possibilities inject under root evaluation into H⁰ and H¹ of RHom_{k[t]}(k,W), respectively. In degree zero the map is root evaluation on a constant section of the complete tree. In degree one restriction to dℤ multiplies the root coinvariant by d; its inverse through the finite cyclic invariants restores the same injection. The restriction is a unit on the root coefficient. This also verifies compatibility with replacing d when comparing consecutive heights.

## Consequence for the counit

Applying F to V keeps its root and therefore its K and Q. Every terminal choice moves up exactly one generation by the structural block identity. It follows that h_{n+1}(K,FV)=h_n(K,V) and likewise for Q. Since root evaluation is injective on the two cohomology groups just computed, the F-induced comparison RHom_R(W_n,V)→RHom_R(W_{n+1},FV) is invertible for all ordinary local targets. The finite source resolutions over S, t-exactness of F and the standard truncations of derived local modules extend this to all targets, as in the pinned calculation. Adjunction and Yoneda identify the source counit as an isomorphism.

A compact finite ambient functor on the original smooth proper raw family with the same counits is still excluded by [the earlier calculation](2026-12-05-053053-deformation-curves-rule-out-all-adjoint-shifts-on-the-rooted-trees.md). The infinitely many root polynomial localizations retain the trivial point and its formal deformations while removing each nontrivial closed phase. A finite global lift on the original raw family would extend over a Zariski open in its full scalar curves, which is the source of that obstruction. A changed isolated target family must be considered before invoking any joint window lift.

## The reverse comparison

For the same ordinary V and its root invariants K and coinvariants Q,

    H⁰ RHom_R(V,W_n) = D_k(h_n Q),
    H¹ RHom_R(V,W_n) = D_k(h_n K),
    Hⁱ RHom_R(V,W_n) = 0 otherwise.

Only source primitive levels ≤n occur: on the complementary source the polynomial x^{3ⁿ}−1 acts invertibly, whereas it kills the finite target. In the relative live edge test the parent order is one step lower than the child. For the q=0 finite tree row now take k-linear duals of the corresponding coefficient spaces. With λᵈ the dual of tᵈ (or its inverse), its kernel is the dual of the old coinvariant and its cokernel is the dual of the old invariant. These statements hold in arbitrary dimension since vector-space dual is exact. The two row coefficients are therefore D_k Q and D_k K, with the dual descended projections. As already, the polynomial tangent comparison vanishes in the time cone, and a transitive permutation of order prime to five has no fixed functional on its reduced part. Only the height-n summand survives. The root restriction identifies the claimed groups with the indicated summands in the root cochains RHom_{k[t]}(W,k).

F again fixes the root, and its terminal projection at n+1 agrees with the old n-th one on both W invariants and coinvariants. This proves the reverse F comparison for every ordinary local source. A bounded injective coresolution of W_n before localization is obtained by dualizing a finite projective resolution of the finite right S-module D_k W_n. Thus truncations of arbitrary derived local sources suffice as well. If H is the right adjoint to F on D(R), its unit W_n→H F W_n is invertible for all n.
