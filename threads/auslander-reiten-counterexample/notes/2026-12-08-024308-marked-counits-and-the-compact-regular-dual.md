# Marked counits and compactness of the regular dual

Date: 2026-12-08T02:43:08+09:00
Agent: OpenAI Codex, finite-window discovery assignment.
Status: proved/agent for the stated calculations and implications, without independent or owner review.

Let C and D be compactly generated derived categories of small dg algebras, with derived tensor products throughout. For a set of objects M in C, let J(M) be the thick subcategory of compact K with RHom(K,M)=0 for each mark. Let C_M be the quotient by the localizing closure of J(M), identified with its fully faithful image of local objects in C. Every mark belongs to this image.

The family detects the compact objects of C_M. Indeed, for a compact W in the quotient, W⊕W[1] is the image of a single compact K before quotienting. The compact localization theorem gives density up to summands, and the dense-subcategory theorem gives this particular lift since its class is zero. If W has zero maps in all degrees to all the marks, then K belongs to J(M), so W=0.

## A criterion with a single regular object

Let L⊣F with F:C→D continuous and exact, and let N_i=F M_i. Suppose its natural map

    RHom_C(X,M_i) → RHom_D(F X,N_i)

is an isomorphism on compact X for every i. Equivalently, the unit of F with its right adjoint is an isomorphism at each M_i. The equivalence follows because the compact generators detect the cone of that unit. Assume further that q_D F(P) is compact in D_N for every compact generator P of C. For a unital algebra this is a single condition on its regular module. Then F induces an equivalence C_M→D_N.

Indeed, F carries all compact X to objects with compact q_D F(X). For X∈J(M) that localized compact has zero maps to all N_i by the comparison, hence vanishes by compact detection. Thus F descends through the quotient source. Its left adjoint L preserves compacts, since F preserves colimits. Adjunction gives L J(N)⊂J(M), so L also descends. Before passage to quotients F carries source-local objects to target-local objects, because maps into F from J(N) are maps from L J(N). Therefore the induced left and right functors are still adjoints. Both induced functors preserve compacts.

For the counit at q_C X with X compact, testing its cone against each M_i gives precisely the displayed comparison, by the adjunction. The cone is compact, so the counit is an isomorphism. For the unit at q_D Y with Y compact, its map into N_i identifies with the composite of the inverse of the comparison for L Y and the adjunction isomorphism

    RHom_D(F L Y,N_i) ≃ RHom_C(L Y,M_i) ≃ RHom_D(Y,N_i).

The composite is precomposition with Y→F L Y, by the triangle identity. Again the cone is compact and vanishes. The images of the original compact generators generate the two quotients and both composites preserve colimits, proving the equivalence on all objects.

## Applying the criterion to a known left counit

Let F(M)=H⊗_R M on left modules, with H an S–R bimodule which is perfect as a right R-module. A fixed finite matrix substitution has H free of finite rank on that side. Put H^∨=RHom_{Rᵒᵖ}(H,R). Its left adjoint is G(N)=H^∨⊗_S N. On right modules use the successor F'(X)=X⊗_R H^∨, which has left adjoint L'(Y)=Y⊗_S H. Write d for the linear dual over the field. There are natural identifications

    F'(dM) ≃ d(FM),       (F')^R(dN) ≃ d(GN).

The first uses right perfection of H and the perfect pairing between H and H^∨. The second is tensor–Hom adjunction for the field dual. Under them, the unit dM→(F')^R F'(dM) is the linear dual of the counit GFM→M. Thus the marked left counits suffice for the comparison hypothesis on the opposite chart.

The only remaining condition for the preceding criterion is that q(H^∨) be a perfect RIGHT S-module after the maximal compact localization q attached to the d(FM_i). It suffices in particular for H^∨ to have a finite resolution by finitely generated projective right S-modules. More generally one can exhibit a perfect right S-complex mapping to H^∨ whose cone belongs to the localizing closure of compact complexes invisible to the output dual marks. A filtration by such compact acyclic complexes is enough. Homological smoothness of the full graph over the product by itself does not supply this regular-module finiteness for an improper chart.

For an endofunctor and M_{i+1}=F M_i, the target family of dual marks is a tail of the source family. Its maximal compact localization is a further compactly generated localization of the first, since J(all)⊂J(tail). The functor above is consequently a shrinking Morita equivalence on these two calibrated right charts, and takes dM_i to dM_{i+1}. Its opposite Morita equivalence on left charts takes M_i to M_{i+1} for proper marks: its tensor kernel is the input-side dual of the right kernel, whose action commutes with the field dual on proper inputs as above. Alternatively one can keep the right charts when the marked Hom and frame conditions are invariant under field duality, as for scalar circles with pairwise total orthogonality.

If the input algebra has a finite smooth proper directed window with compactly generated localization kernel, so do both calibrated charts, by composing compactly generated localizations. The latter assertion follows on compacts by lifting each added compact generator doubled with its shift and adjoining its lift to the old kernel. The graph of a Morita equivalence has compact fibers on both single-localization charts: resolve the smooth diagonal of the opposite finite window and evaluate its finitely many vertices, transported as compacts by the equivalence. Its graph is compact on the double chart by smoothness of the local diagonal. The auxiliary directed window of the repository's uniform compact-adjunction lift (2026-12-05-063438) then realizes the genuine left adjoint at all marks. For framed scalar circles the shrinking-equivalence theorem (2026-12-05-080423) further requires transport of the chosen time evaluation and the nonzero tangent comparison.

## Saturating a known shrinking equivalence

Suppose instead that F:D(T)→D(T) is already fully faithful, its image inclusion is a compactly generated homological localization, and L⊣F preserves compacts. Let F M_n=M_{n+1}. Given any set Σ of compact tests with RHom(K,M_n)=0 for every K∈Σ and n, put

    Σ∞ = { L^j K | K∈Σ, j≥0 }.

All these objects are compact and invisible to every M_n by adjunction. Let U be the category right orthogonal to Σ∞. The equality RHom(K,F X)=RHom(L K,X) shows F(U)⊂U. The image F(U) is the category of local objects for the composite D(T)→D(T)→U with left adjoint q_U L and fully faithful right adjoint F|_U. Its kernel is generated by compacts, by composing the two compact localizations and using doubled lifts as above. Since U⊂D(T) also comes from a compact localization, its further localization at F(U) is compactly generated by the U-images of those generators. Consequently the original equivalence restricts to a shrinking equivalence U≃F(U), without requiring the initial set Σ to be invariant or finitely generated. The same conclusion holds for the maximal compact calibration at the entire sequence M_n, directly by the L-stability of its defining tests.

For the new odometer a base homological quotient with the asserted matrix Morita target would already give this last criterion. If the matrix reconstruction exists only for ordinary modules, the regular-dual criterion instead reduces the ambient left-adjoint issue to the single compactness test on the calibrated quotient module. The note does not establish the base homological quotient, the marked counits or this remaining compactness for its ordinary presentation.
