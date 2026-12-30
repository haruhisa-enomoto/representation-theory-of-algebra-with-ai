# Both regular injective dimensions when one loop identifies the top and radical

Date: 2026-12-05T01:06:02+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0, where r=dim V≥3. Let N be a nonzero finite B-module with top T and radical W. Suppose some v∈V induces an isomorphism T→W. Then both regular injective dimensions of A=End_B(B⊕N)ᵒᵖ are infinite. The same conclusion holds when such a v exists after a field extension. Thus for a square family of action matrices it suffices that the determinant of their generic linear combination is a nonzero polynomial. The number of indecomposable summands is unrestricted. Indeed for r=3 the marks in this family can have any prescribed finite-dimensional algebra as their degree-zero endomorphism algebra, by the simultaneous-matrix construction in the [fixed-base theorem](2026-12-05-004647-gorenstein-symmetry-over-one-fixed-four-dimensional-local-base.md).

## The two evaluations

Choose a basis v₁,…,vᵣ with the first map invertible. Identify W with T by that map, and write α₁=1,α₂,…,αᵣ for the resulting operators on T. Put H=End⁰_B(N)ᵒᵖ, using the grading with the top in degree zero and the radical in degree one. Thus Hᵒᵖ acts on T as the common centralizer of the αᵢ. In particular the αᵢ are right H-linear. The isomorphism T→W precludes free summands of N, since a free summand has one-dimensional top and r-dimensional radical. It also precludes simple summands. As in the [description of two-layer endomorphisms](2026-12-05-004647-the-degree-zero-endomorphisms-and-regular-dimensions-of-two-layer-generators.md), we have

    Λ = [[k,T],[0,H]],      A=Λ⋉J,       J=P⊗ₖ Q,       U=eΛ,       P=DU.

Here e refers to B, f=1−e refers to N, and D is k-duality. As a right Λ-module Q is (V,T;α), with structure map α:V⊗T→T induced by the αᵢ. Let K=ker α. Projection away from the first coordinate gives K≅T^(r−1) as right H-modules since α₁=1. Let S_e denote the simple at e on the right. There are presentations

    0→(0,T)→U→S_e→0,             0→(0,K)→V⊗U→Q→0.                  (1)

For X a right H-module and M a right Λ-module, RHom_Λ((0,X),M)=RHom_H(X,Mf). Indeed (0,−) takes H-projectives to Λ-projectives.

We use the two-layer projective-dimension formula for DA, with the two first evaluation cones in the linked description. Write

    E=Q⊗ᴸ_ΛP=D RHom_Λ(Q,U),        F=Q⊗ᴸ_ΛDQ=D RHom_Λ(Q,Q),
    K_r=cone(DQ⊗ₖ Q→DΛ),           K_l=cone(P⊗ₖ F⊗ₖ U→DΛ).

If E vanishes, (1) gives an isomorphism kʳ→Hom_H(K,T). Its target has dimension (r−1)b, where b=dim End_H(T). Since r≥3, r−1 does not divide r. Thus E is nonzero. Every derived tensor power of J of positive order n is P⊗ₖ E^⊗(n−1)⊗ₖ Q. The dimension formula requires the respective translates of K_r or K_l to vanish eventually. Field tensor products of nonzero complexes are nonzero. It follows that finite left regular dimension of A forces K_r⊗ᴸ_Λ P=0, and finite right regular dimension forces Q⊗ᴸ_Λ K_l=0.

## The left regular dimension

The first necessary vanishing is equivalent to RHom_Λ(K_r,U)=0. Apply it at the left idempotent e of K_r. We have eDΛ=D(Λe)=S_e and eDQ=D(V), whence

    RHom_Λ(S_e,U) ≅ V⊗ₖ RHom_Λ(Q,U).                                  (2)

For each i≥1, write xᵢ=dim Extⁱ_H(T,T). In degree i+1 the two dimensions in (2), by (1), are xᵢ and r(r−1)xᵢ. Hence every xᵢ vanishes. Both complexes in (2) now have finite total cohomology. Taking Euler characteristics in (1) and (2) gives

    1−b=r(r−(r−1)b),       (r(r−1)−1)b=r²−1.

For r≥3 the required b lies strictly between one and two. This rules out finite left regular dimension.

## The right regular dimension

Suppose this dimension is finite. The second necessary vanishing gives an isomorphism of complexes of right Λ-modules

    Q⊗ᴸ_Λ DΛ ≅ E⊗ₖ F⊗ₖ U.                                             (3)

At the right idempotent e, the two sides give E≅E⊗ₖ F because (DΛ)e=P and Ue=k. Both field complexes are bounded above with finite-dimensional cohomology in each degree, and H⁰(F)=D End_Λ(Q) is nonzero. At the highest nonzero degree of E, the dimension identity forces dim H⁰(F)=1. Any first nonzero lower cohomology group of F would add a positive contribution to the dimension of E⊗F at its degree plus the highest degree of E. It follows that

    End_Λ(Q)=k,                  Extⁱ_Λ(Q,Q)=0  for i>0.              (4)

In particular (1) applied to Q gives an exact sequence

    0→k→Endₖ(V)→Hom_H(K,T)→0,

so (r−1)b=r²−1 and b=r+1. Put R=End_H(T) and let S be the span of the αᵢ in R. The map V→S is injective. If it had nonzero kernel, any nonzero map from V into that kernel, together with the zero map on T, would define a nonscalar endomorphism of Q. Thus S is a hyperplane in R containing 1. Its left stabilizer in R consists precisely of scalars: for cS⊆S, the induced linear map on V, together with c:T→T, is an endomorphism of Q. This proves the assertion by (4).

Choose a nonzero λ∈DR with S=ker λ. If λ(cR)=0 then cS⊆S, whence c is scalar. No nonzero scalar annihilates λ on R. Consequently (c,a)↦λ(ca) is nondegenerate and R is Frobenius. Its faithful finite left module T contains the left regular module in add T. Indeed evaluation on a basis of T embeds R in a finite sum of T, and the left regular R is injective. Also End_R(T)=Hᵒᵖ, since R is the commutant of Hᵒᵖ and contains all the αᵢ. Applying Hom_R(−,T) to the splitting now makes T=Hom_R(R,T) right H-projective. By (1) the right Λ-module Q has projective dimension at most one.

For a perfect Q, tensor–Hom duality gives

    RHom_Λ(Q,Q⊗ᴸ_ΛDΛ) ≅ D RHom_Λ(Q,Q) ≅ k.

Using (3) and F≅k, the same complex is E⊗ₖ RHom_Λ(Q,U)=E⊗ₖ DE. Now E has finite total cohomology, so its total dimension must be one. But again (1) gives

    χ(DE)=r−(r−1)b=r−(r²−1).

Its absolute value is at least five for r≥3. The contradiction rules out finite right regular dimension.

Finally, formation of the endomorphism algebra of a finite B-module, and of the k-dual of its regular module, commutes with field extension. A finite projective resolution on either side extends to a finite projective resolution on that side. Thus infinitude over an extension proves the corresponding infinitude over k.
