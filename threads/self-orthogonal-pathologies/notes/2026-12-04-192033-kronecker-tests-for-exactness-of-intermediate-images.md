# Exact sequences of intermediate images as finite tests on a Kronecker quiver

Date: 2026-12-04T19:20:33+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Use [the source, old algebra C and sink construction](2026-12-04-184929-self-orthogonal-intermediate-images-and-faithfully-balanced-modules.md) with U=V=N and coefficient space L⊂End_C(N) containing the identity. Take a basis l₁=1,l₂,…,l_m. An endpoint representation Z consists of vector spaces A,B and arrows z_h:A→B in the corresponding dual basis of D L. Its intermediate image has old coordinate at x equal to the image of
```
f_x(Z)=Σ_h (l_h)|_{e_x N} ⊗ z_h.
```
Here x is any old vertex of the split basic C. For each F=e_x N there is a fixed module T_F for the m-arrow Kronecker quiver Q such that Hom_Q(T_F,Z) and Ext¹_Q(T_F,Z) are the kernel and cokernel of f_x(Z), respectively. Indeed its projective presentation has the form P_b^d→P_a^d→T_F→0, for d=dim F, with the arrow matrix transposed in the projective presentation so that its Hom map into Z is precisely f_x(Z). This first map is a monomorphism: at b the coefficient of the first arrow is the d-by-d identity, and its source is zero at a.

For any short exact sequence of finite endpoint representations, applying the intermediate-image construction gives a short exact sequence precisely when it stays exact after applying Hom_Q(T_F,−) for every x. At x the map between images induced by the initial monomorphism is injective, and the map to the last image is onto. The snake lemma on the two vector-space sequences identifies exactness of the images with surjectivity of the induced map on kernels. The functor is fully faithful on intermediate images because restriction recovers both endpoints and all arrow maps. The generated and cogenerated condition merely removes endpoint-simple summands; it is preserved under extensions. Thus Ext¹-rigidity of a set of intermediate images amounts to rigidity for this relative exact structure on its endpoints. In particular an Auslander generator of the hereditary quiver containing the finitely many T_F would give a uniform bound via their relative two-term projective resolutions. Over the two-arrow Kronecker quiver such a generator exists for every finite list, by [the Euclidean relative rigidity theorem](2026-12-04-192033-tame-endomorphism-algebras-of-oversized-families-and-relative-euclidean-rigidity.md). For general m the modules T_F have to be considered with their specified coefficients.
