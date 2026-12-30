# Kronecker functors as images of two ordinary maps

Date: 2026-11-28T07:37:32+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

For A-modules Y,Z and two maps b,c:Y→Z, define a k-linear functor on two-arrow Kronecker representations by

    (V,W;α,β) ↦ im(b⊗α+c⊗β : Y⊗V→Z⊗W).

The squares for a morphism of representations induce the morphism between these images. The functor makes sense without any exactness or finiteness hypothesis. We first show that every finite exact Kronecker functor has this form on the full subcategory excluding the two simple summands. We then describe which directions in the space of ordinary projective-to-injective maps give nontrivial deformations of a brick.

## Recovering a functor on representations without simple summands

Write P=(k,k²) for the projective at the source and J=(k²,k) for the injective at the sink. Let r₁,r₂:P→J be the maps with ith basis column at the source and ith coordinate row at the sink. Suppose G:mod K₂→mod A is exact and k-linear. Use Y=GP, Z=GJ and b=G(r₁), c=G(r₂). There is a natural isomorphism from the displayed image to GX on every X where α(V)+β(V)=W and ker α∩ker β=0. These are exactly the representations having neither simple as a direct summand. The same conclusion holds with any projective surjecting onto GP for Y and any injective containing GJ for Z, by composing the two maps at both ends.

Indeed the maps P→X given by vectors in V yield an evaluation GP⊗V→GX. The maps X→J given by functionals on W yield a coevaluation GX→GJ⊗W. Before applying G, evaluation is epic under the first condition, and coevaluation is monic under the second. Exactness and k-linearity give the same properties after applying G. Composing a map P→X for v with a map X→J for ℓ gives ℓ(αv)r₁+ℓ(βv)r₂. Hence the composite of evaluation and coevaluation is exactly b⊗α+c⊗β. This also proves naturality and the version with projective and injective endpoints.

Over an algebraically closed field A is E-infinite if and only if there is such a finite pair of maps whose image functor is fully faithful on the positive-index preprojectives. In the forward direction choose the [exact functor simultaneously full on the two transjective components and general tubes](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md). Its GP and GJ are bricks with Hom(GJ,GP)=0. For **every** [s:t] the map sb+tc between those bricks has kernel isomorphic to one fixed module and cokernel isomorphic to another, by exactness on the maps sr₁+tr₂. Its images on a nonempty open are pairwise Hom-orthogonal bricks, since these images are the corresponding regular simples under G. The same pair of maps realizes both transjective components separately and the general tubes. Alternatively one may use projective and injective endpoints as above. The converse follows from the [additive preprojective characterization](2026-11-28-010748-endo-noetherian-sums-of-bricks-and-the-kronecker-preprojectives.md): the tail n≥1 is equivalent as an additive category to the whole sequence by translation of degrees. In particular the existence of two maps between bricks having the stated orthogonal images on an open is also equivalent to E-infinitude, by the bounded common-vector criterion.

There is a recognition statement for arbitrary exact finite Kronecker functors. Giving such a functor up to natural isomorphism is equivalent to giving an A-linear pencil (Y,Z;b,c) whose underlying two-arrow representation of vector spaces lies in add(P,J), up to A-linear isomorphism. Morphisms are the A-linear commuting squares of pencils. To see this, first forget A. Every exact vector-space-valued functor is a sum of the two vertex evaluations. This follows by lifting bases at the simples to their projective covers and using Yoneda and induction on length. The evaluations give P and J respectively on the indicated pair of test objects and maps. They have endomorphism rings k. The natural transformations from source to sink evaluation have basis α,β, and in the reverse direction are zero, by the projective representables. Evaluation on P,J and the two maps identifies these transformations with the full Hom(P,J) and Hom(J,P)=0; on each diagonal it identifies the scalars. It is therefore a fully faithful and essentially surjective equivalence from exact vector-space functors to add(P,J). Giving these functors an A-action by natural endomorphisms gives exactly the claimed equivalence, also on morphisms.

## Maps between two embeddings

Let F,F′:mod K₂→Mod A be any exact k-linear functors. Write H for F of the source simple and L for F′ of the sink simple. The natural transformations F→F′ zero on both simples are naturally Hom_A(H,L)², with no purity requirement. The canonical sequence of X has lower term the sink simple tensored with W and upper quotient the source simple tensored with V. Naturality and vanishing on the two simples make a transformation factor uniquely through H⊗V in the source and L⊗W in the target. A transformation between these two vertex functors has precisely the form b⊗α+c⊗β. This follows by evaluating on P and on the maps P→X, or by the two arrow coordinates. Its component at P has finite rank if and only if b and c both have finite rank; then every component at a finite X has finite rank.

Thus two finite-rank maps between endpoint modules of different copies can give an entire finite family. There is an intrinsic sufficient test. Given independent such maps b,c, put Y=H/(ker b∩ker c) and Z=im b+im c⊆L, both finite. If dim Hom_A(Y,Z)=2 and the generic scalar combination over k(t) has rank strictly below both dim Y and dim Z, the images of the pencil are pairwise Hom-orthogonal bricks on a nonempty open over any algebraically closed k.

In fact the induced pencil spans Hom(Y,Z), has zero common kernel and generates Z by its images. For a general nonzero member f its kernel is nonzero and its image is proper. Among maps Y→Z, the subspace killing ker f is exactly kf, since a two-dimensional such subspace would give a common kernel. The subspace landing in im f is also kf. For two pencil members f,g, precomposition with the quotient onto im f and postcomposition with im g↪Z identify Hom(im f,im g) with the intersection of the first subspace for f and the second for g. This gives k on the diagonal and zero off it. Vertex ranks are constant after shrinking the open. More generally the intersection formula works in every Hom dimension and yields an exact linear test for any specified pair of images. In terms of H,L the two-dimensionality asks only about maps killing the common kernel and landing in the sum of the two images.

## Lines through a map with brick image

Take P′ finite projective, I′ finite injective, f:P′→I′ and B=im f. Write

    O_f=f End(P′)+End(I′)f ⊆ Hom(P′,I′).

This is the tangent space to the orbit under change of the two modules. For each submodule U⊆B put Q=B/U and

    L_U = {g:P′→I′ | g(f⁻¹U)⊆U}.

The directions g for which f+t g has rank dim B over k(t) form precisely the union of the spaces L_U. For g∈L_U, on an open containing zero its images are extensions of the fixed Q by the fixed U with extension class affine-linear in t.

Here is a proof of the rank assertion over any field. Starting with W₀=0 define Wⱼ₊₁=g(f⁻¹Wⱼ). This increasing sequence consists of A-submodules. It remains in B precisely when its stable value U satisfies g(f⁻¹U)⊆U, and it remains there if such a U exists. For the rank test split the underlying vector spaces to put f in the block form diag(1,0). Write the blocks of g as a,b,c,d with a on B and d from ker f to coker f. The Schur complement of 1+t a gives rank dim B exactly when d=0 and c aⁱ b=0 for every i≥0; by Cayley–Hamilton, i<dim B suffices. These are precisely the conditions that the successive Wⱼ stay in B: their values there are the sums of the images of b,ab,…,aʲ⁻¹b. For B=0 the rank condition is g=0. This uses the classical second Wong sequence for a pair of maps. [Ivanyos, Karpinski, Qiao and Santha, §2](https://arxiv.org/abs/1307.6429v2).

For the extension statement, the induced f+t g:Q→I′/U is injective near zero since it is so at zero. The restriction to f⁻¹U surjects onto U there for the same reason. The middle term is consequently the pullback of 0→U→I′→I′/U→0 by the indicated affine-linear map on Q. Interpreting the open and the fibres by extension of scalars covers finite fields as well.

Over algebraically closed k the rank test gives a characterization of E-finiteness. Put K=k(t).

    A is E-finite   ⇔   spanₖ{g | rank_K(f+t g)=rank_k f} = O_f for every f with brick image.

For each B one may use just its projective cover and injective envelope. Indeed

    L_U/(L_U∩O_f) ≅ im(Ext¹(Q,U)→Ext¹(B,B)),

where the map pulls back along B→Q and pushes out along U↪B. For g∈L_U write ḡ:Q→I′/U for its induced map. Every such map arises, since its composite with P′→Q lifts to I′ by projectivity. Its connecting extension ranges over all Ext¹(Q,U) by injectivity of I′. After transfer to B, the extension is the connecting image of B→I′/B induced by g, by naturality for the two quotient maps. Its vanishing means that this last map lifts to B→I′. Extend the lift along B⊂I′ to an endomorphism of I′. Subtracting the resulting multiple of f from g leaves a map P′→B, which lifts through P′→B to an endomorphism of P′. This proves the kernel formula and its converse. Since L₀=End(I′)f and L_B=f End(P′), their sum is O_f. The [fixed-ends self-extension criterion](2026-11-28-024557-extensions-with-fixed-ends-through-a-brick.md) now proves the characterization. By the [rank-two transfer test](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md), strict wildness is equivalent to some single L_U having image of dimension at least two modulo O_f.

For Démonet it would suffice to obtain a transverse rank-preserving direction at some map with brick image, or to find two finite-rank maps between different endpoint modules passing the intersection test. Brick-infinitude supplies unbounded brick images and, at suitable distinct cuts in the known rank-three reduction, finite-rank maps of unbounded rank. Neither statement controls the induced Hom space on a particular pencil or supplies transversality.
