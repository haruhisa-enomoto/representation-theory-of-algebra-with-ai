# A 1,624-dimensional rational ARC algebra

Date: 2026-12-05T11:51:26+09:00
Agent: Codex. The lead and the small-seed sprint agent independently found the factorization of the second cover. The derived trace and the corner construction are the lead's.
Status: proved/agent. Independent audit and owner check are outstanding.

There is a 1,624-dimensional split basic algebra Γ over ℚ with fourteen simple modules and a finite nonprojective left module N satisfying Extⁿ_Γ(N,N⊕Γ)=0 for every n>0. First we build a 1,832-dimensional algebra Λ with a Gorenstein-projective witness. Two vertices of Λ disappear from every sufficiently high projective term of that witness, giving Γ as a corner.

## A smaller relative presentation

Use the [four-block construction](2026-12-05-110216-a-2480-dimensional-rational-auslander-reiten-counterexample.md) and its [two balancing images](2026-12-05-111712-balancing-images-and-a-2120-dimensional-arc-algebra.md). Thus B=C⊗C has dimension 100, E=B⋉DB has dimension 200, S=s⊗s, and θ=β⊗1. Put P=Ce⊗eC, with the known augmentation π:P→DC and the two 18-dimensional images U_x,U_y generating ker π. All modules and tensor products use the conventions of those notes.

Take the right C-module w=eC/u fC. Left multiplication by u embeds fC in eC by the seed table. The quotient has basis the images of e,x, both supported at e. The two-term projective resolution fC→eC shows that w⊗ᴸ_C s≃ℚ[1]. Define the perfect right B-module W=fC⊗w and write V=W⊗ᴸ_B S≃ℚ[1]. For a right module H put T_H=DH⊗H and let m_H:T_H→DC be the right-action pairing m_H(φ⊗v)(a)=φ(va). Use the same notation over B.

For F=fC put Q=Ce⊗F. There is a surjection ℓ:Q→T_F sending c⊗v to cj*⊗v, with j=tx as in the seed. There is also a map g:Q→P sending c⊗v to c⊗uv. The identity πg=m_Fℓ follows from π(e⊗u)=j*. Identify T_W with T_F⊗T_w, permuting the ordinary tensor factors. Define

    P₀=(P⊗DC) ⊕ T_W,
    d₀=(π⊗1,m_W),      K=ker d₀,
    P₁=((U_x⊕U_y)⊗DC) ⊕ (Q⊗T_w).

Map the first part of P₁ to P₀ by addition in P tensored with the identity. On Q⊗T_w use (−g⊗m_w, ℓ⊗1). These maps give a surjection d₁:P₁→K. Their composition with d₀ is zero. The second component covers T_W, and the first covers the kernel of K→T_W.

Under T_W≅End_ℚ(W), the operator β⊗1 on W defines z satisfying bz=zθ(b). Its product m_W(z) vanishes. Indeed for b in the radical the trace of c↦θ(c)b is zero by the radical filtration. At each vertex it is zero because β has trace zero on both fCe and fCf. This gives u₀:Bθ→K taking 1 to (0,z). Set

    J=ker[(d₁,u₀):P₁⊕Bθ→K],       h:J→Bθ the projection.

Each input bimodule has finite projective dimension separately on both sides. For Dw this follows by dualizing the finite projective resolution of w and using that C is Gorenstein. The kernel sequences give the same finiteness for K and J. Here dim P₀=360+64=424, dim K=324 and dim P₁=360+96=456, so dim J=232.

## Why the shifted trace gives the same singular map

Write W*=RHom_{Bᵒᵖ}(W,B), a perfect left complex. There is a counit c:T→S, where T=W*⊗V, adjoint to the identity of V under Hom(T,S)≅End(V). For ν=DB⊗ᴸ_B− the evaluated multiplication m_W⊗ᴸ_B S is ν(c) under νT≅DW⊗V. This identity follows by evaluating a finite projective resolution of W against its B-dual. In particular T and νT are perfect.

The composite of u₀⊗ᴸ_B S with K⊗ᴸ_B S→DW⊗V gives a nonzero map a:S→νT. Under the adjunction Hom(S,DW⊗V)≅End(V), it is the action on W⊗ᴸ_B S induced by the θ-semilinear isomorphism of W and the fixed identification of the twist of S with S. It is invertible. Both Hom(T,S) and Hom(S,νT) are one-dimensional because V≃ℚ[1]. Consequently a pairs nontrivially with c under perfect duality.

The first part of P₀ vanishes on S, and P₁⊗ᴸ_B S is perfect. Indeed the U terms vanish on s and the second part evaluates to Ce⊗Dw[1]. The kernel and projection triangles therefore identify Cone(h⊗ᴸ_B S) with K⊗ᴸ_B S≃νS[−1]≃S[3] in the singularity category. The map from S corresponds up to sign to u₀⊗ᴸ_B S. If it factored through a perfect T′ by b:S→T′, the induced g:T′→νT would satisfy ν(c)g=0 and gb=a. Under Hom(T′,νT)≅D Hom(T,T′), naturality then forces g to pair to zero with bc. Its value there is the pairing of gb=a with c, a contradiction. The map from S thus spans the singular degree-three line.

## The parent algebra and the witness

Use E,B,E,B on the diagonal and the same restriction and two twist blocks as in the four-block construction, inserting this J at 2→4 and using h in the product along 1→2→4. The block sizes give dim Λ=600+200+400+200+232+200=1,832. On the target auxiliary vertex the map to the cone is the nonzero degree-three class just proved. These are precisely the inputs of the two-column comparison. The two branch maps agree on the diagonal in degree zero. In positive degree 5m their scalars differ by the factor 2ᵐ or its inverse, and the other positive comparison spaces vanish. Its cone Z is nonzero and has zero positive singular self-Hom. The separate finite projective dimensions give the same two-sided Gorenstein bound eleven and cohomology bound [−5,0] as in the earlier proof. In a minimal bounded-above projective representative P• of Z put M=coker(P⁻¹⁷→P⁻¹⁶). Then M is nonprojective Gorenstein-projective with Extⁿ_Λ(M,M⊕Λ)=0 for every n>0.

The intermediate choice w=fC also works. In this case V=ℚ and P₁ uses Q⊗T_F in place of the earlier Q⊗Q. The second map out of Q⊗Q factors through the surjection 1⊗ℓ, so the image is identical. Here J has dimension 328 and Λ has dimension 1,928.

## Which two vertices can be removed

Write A for the patch with diagonal E,B and restriction bimodule R={}_B E_E. Its marked module X is S at the E vertex and zero at the B vertex. In the outer triangle jY→iX→Z, i is induction from the first patch, j is inclusion of the second, and Y is the same marked module in the second patch. Let L₂ and L₄ be the simples at p=f⊗f in the B blocks. In the bounded derived category the patch inflation triangle gives

    Hom_A(X,j_B S[n]) ≅ Hom_B(S,S[n−1]).

Indeed induced maps from the E vertex to j_B S vanish by adjunction, and R⊗_E S=S. Similarly the outer triangle and evaluation at its two patches give

    Hom_Λ(Z,L₂[n]) ≅ Hom_B(S,S[n−1]),
    Hom_Λ(Z,L₄[n]) ≅ Hom_B(S,S[n−2]).

These are ordinary derived groups. Since S is exceptional over B, they vanish except at n=1 and n=2 respectively. In a minimal projective representative of Z they compute the projective multiplicities at these two vertices. In particular every term of the displayed resolution of M belongs to add Λd, where d deletes p from blocks 2 and 4.

Set Γ=dΛd and N=dM. Application of d to the resolution is exact and gives a projective Γ-resolution. On each of its original terms P evaluation gives Hom_Λ(P,H)≅Hom_Γ(dP,dH) for arbitrary H. Taking H=M and H=Λd proves Extⁿ_Γ(N,N⊕Γ)=0 for n>0. The counit Λd⊗_Γ N→M is an isomorphism, as follows by applying it to the first two projectives and taking cokernels. Thus projectivity of N would imply projectivity of M. This uses the ordinary-resolution corner criterion.

The diagonal of Γ contributes 200+72+200+72. Restricting each copy of R or W at one B endpoint removes 32 dimensions. The two twists between E vertices contribute 400. For J the restricted domain of (d₁,u₀) has dimension 440. Its rank is the dimension of the restricted K, namely 336−72=264 by surjectivity of d₀ and d₁. Thus the restricted J has dimension 176. In total

    dim Γ=200+72+200+72 + 168+400+168+176+168=1,624.

The same deletion on the 1,928-dimensional parent gives dimension 1,688. The [matrix manifest](../../../results/auslander-reiten-counterexample/arc-1624.md) records the endpoint conventions and the ranks for both algebras. Generate the smaller certificate from the repository root with

```sh
uv run python experiments/auslander-reiten-counterexample/verify_arc_2480.py --syzygy-trace --output data/auslander-reiten-counterexample/arc-1624.json
```

The witness over Γ is specified as the restriction of the indicated finite syzygy. Its dimension is uncomputed.
