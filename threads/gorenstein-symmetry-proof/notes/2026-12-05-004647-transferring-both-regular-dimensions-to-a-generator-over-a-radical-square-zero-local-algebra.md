# A radical-square-zero local host for every pair of regular dimensions

Date: 2026-12-05T00:46:47+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

All tensor products without a ring subscript are over the given field k. Regular dimensions and projective dimensions are ordinary, with infinity allowed.

**Theorem.** For every finite-dimensional k-algebra H of dimension d≥2 there is a split local radical-square-zero k-algebra B of dimension d+1 and a finite left generator G of B such that A=End_B(G)ᵒᵖ has dimension d³+d²+2d+1 and

    id(_A A) = 2+max(1,id(_H H)),       id(A_A) = 2+max(1,id(H_H)).       (1)

Thus all-dimension Gorenstein symmetry for these hosts is equivalent to the full conjecture over the same field. At a finite input regular dimension at least two the construction raises that dimension by exactly two. An input of dimension one is the field and already satisfies symmetry. The previous actual dimension-two exclusion for every generator over this base is consistent with (1).

## Construction

Take a k-basis a₁=1,a₂,…,a_d of H, a vector space V with basis v₁,…,v_d, and B=k⊕V, V²=0. Form the injection

    ι:H→V⊗H,                h↦∑_i v_i⊗a_i h,
    W=(V⊗H)/ι(H).

Let N be the B-module of degree-zero part H and degree-one part W, with v acting by u↦[v⊗u] and killing W. Put G=B⊕N, of total k-dimension d²+d+1. The right H-action on H and W is ordinary right multiplication. Since the first component of ι is the identity, W≅H^(d−1) as a right H-module (subtract the components of ι of the first coordinate).

A degree-zero endomorphism of N is a linear top map T:H→H such that (1⊗T)ι(H)⊆ι(H). The first coordinate forces the map on ι(H) to agree with T, and the others give T(a_i h)=a_i T(h). Thus T is right multiplication by T(1). There is no degree-zero map N→B: a functional l:H→k inducing such a map must satisfy ∑_i v_i l(a_i h)=0 for every h and hence l=0. Every positive-degree map between summands of G is an arbitrary map from the source top to the target radical; degrees above one and negative degrees vanish. This identifies

    Λ=End_B⁰(G)ᵒᵖ = [[k,H],[0,H]],         A=Λ⋉J,
    J=P⊗Q,        U=eΛ,        P=D U,

where e is the k vertex, f=1−e the H idempotent, and Q is the covariant radical functor. Indeed the top functor is U, the right Λ-projective represented by B, so its dual acts on the left of the degree-one maps. At e,f, the right modules U and Q have components U=(k,H), Q=(V,W). The off-diagonal H is regular on the right, as degree-zero maps B→N are parametrized by u∈H and postcomposition by T is u↦uT(1). Taking raw dimensions, dim Hom(B,B)=1+d, both crossings have dimension d², and dim End(N)=d+d²(d−1), giving the dimension in the theorem. This presentation allows H to be nonbasic or nonsplit. The distinct indecomposable projective labels of A number 1+s(H): the ideal J is nilpotent, and Λ has the simple types of H plus the scalar vertex.

The action on radicals gives a right Λ-projective resolution

    0→fΛ→U^d→Q→0.                                                     (2)

At e its surjection is the chosen basis of V. At f it is H^d→W, with kernel ι(H). Applying Hom_Λ(−,U) yields k^d→H, (λ_i)↦∑λ_i a_i, an isomorphism. Consequently Q⊗ᴸ_Λ P=D RHom_Λ(Q,U)=0, and hence

    J⊗ᴸ_Λ J=0.                                                         (3)

The first map in (2) lands in the radical of U^d, and its source is nonzero. Thus pd(Q_Λ)=1 and Ext¹_Λ(Q,Λ)≠0. Applying Hom_Λ(−,Q) gives a map V^d→W sending (w_i) to [∑w_i⊗a_i]. It is onto, so Ext¹_Λ(Q,Q)=0; higher self-Ext vanishes by (2). In particular Q⊗ᴸ_Λ DQ=D RHom_Λ(Q,Q) lies in degree zero.

## Projective dimensions over the triangular algebra

A right Λ-module is (X,Y,φ:X⊗H→Y), where X is a k-vector space and Y is a right H-module. Any such finite module has pd_Λ at least pd_H Y and at most max(1,pd_H Y). Restriction to the f corner sends U and fΛ to copies of H. For the upper bound filter by (0,Y), induced from H via fΛ, and by copies of the right simple S_e, which has resolution 0→fΛ→U→S_e→0.

The same bounds hold for a left Λ-module with f-component Y. Its e-component is a projective submodule, leaving (0,Y) as quotient. The natural epimorphism Λf⊗_H Y→(0,Y) has a projective kernel supported at e; Λf is right H-free. Left Λ-projectives restrict to zero or H, giving the opposite bound.

Set l=id(_H H), h=id(H_H). For right DΛ its f-component is D(fΛ)≅D(_H H), so pd(DΛ_Λ)≤max(1,l) when l is finite and finiteness forces l finite. On the left f(DΛ)=D(Λf)≅D(H_H)^2, and pd(_Λ DΛ)≤max(1,h). Also fP=D(Uf)=D(H_H). The structural map from this f-component to the e-component k in the left module P is λ↦λ(1); it has nonzero kernel for d≥2. In every left projective the structural map from its f-component into its e-component is injective (check Λe and Λf and pass to direct summands). Hence

    pd(_Λ P)=max(1,h).

Similarly DQ on the left has f-component D(W_H)≅D(H_H)^(d−1), so it is left-perfect if and only if h<∞, and then has pd≤max(1,h).

For finite l there is an additional exact extremal group

    max{i : Ext^i_Λ(DΛ,U)≠0}=max(1,l)                                (4)

in right Λ-modules. The upper bound follows from pd(DΛ_Λ). The right simple S_e=D(Λe) is an injective summand of DΛ, and its resolution gives Ext¹_Λ(S_e,U)=H/k·1≠0. For any right module (X,Y,φ), the exact sequence

    0→(0,X⊗H)→(X⊗U)⊕(0,Y)→(X,Y,φ)→0

has projective kernel. It induces a surjection from Ext^i_Λ((X,Y,φ),U) to Ext^i_H(Y,H) for i≥1, an isomorphism for i≥2; the subgroup on the right is computed by induction from H. Apply this with DΛ and Y=D(_H H). If l≥1 is finite then Ext^l_H(Y,H)≠0 by a minimal projective resolution at the last term. This proves (4).

## The two regular calculations

Use the two-layer projective dimension formula of Minamoto–Yamaura. For a graded right Λ⋉J module M in internal degrees 0 and 1, put E=cone(M₀⊗ᴸ_Λ J→M₁), with its actual action morphism. Then

    pd_A M = sup{ pd_Λ M₀, pd_Λ(E⊗ᴸ_Λ J^a)+a : a≥0 }.

Here J^a denotes a derived tensor power; the left formula uses the reverse order. Internal shifts do not change projective dimension. The formula applies to arbitrary finite-dimensional Λ and agrees with ungraded projective dimension. Source: Minamoto–Yamaura, [arXiv:1710.01469v1](https://arxiv.org/abs/1710.01469v1), local TeX `references/items/arxiv/1710.01469v1/source/arxiv-source.tex`, lines 2390–2461, Theorem `projective dimension formula`; see also the [earlier dual regular calculation](../../gorenstein-symmetry-counterexample/notes/2026-10-07-094556-square-zero-dual-regular-test.md). By (3) only a=0,1 remain.

On the right take M=DA, internally shifted so M₀=DJ=DQ⊗U and M₁=DΛ. The module M₀ is right-projective. Since U⊗ᴸ_Λ P=eP=k, the first cone is

    E_r=cone(DQ⊗Q→DΛ).

Its source has right Λ-pd one. Thus finiteness of pd(DA_A) forces E_r right-perfect, then DΛ right-perfect and l finite. For finite l, pd_Λ E_r≤max(2,l). After tensoring by J the source vanishes by (2), and so

    E_r⊗ᴸ_Λ J ≅ (DΛ⊗ᴸ_Λ P)⊗Q.

The first factor is D RHom_Λ(DΛ,U), whose lowest nonzero degree is −max(1,l) by (4). A bounded complex of vector spaces splits; the right Λ-pd of this tensor is therefore max(1,l)+1 by (2). Adding the a=1 in the dimension formula gives exactly max(1,l)+2. This proves the first part of (1).

On the left DJ is a sum of copies of DQ, whose f-component forces h finite as soon as pd(_A DA) is finite. Suppose h finite and put h′=max(1,h). The first cone is

    E_l=cone(P⊗(Q⊗ᴸ_Λ DQ)⊗U→DΛ).

Its source on the left is a sum of copies of P, by Ext¹(Q,Q)=0 in (2). Since pd(_Λ P)=h′ and pd(_Λ DΛ)≤h′, the cone has left pd≤h′+1. Now (3) gives

    J⊗ᴸ_Λ E_l ≅ P⊗(Q⊗ᴸ_Λ DΛ).

The last vector-space complex is D RHom_Λ(Q,Λ). It has lowest degree −1 by (2), including nonvanishing there. Consequently the a=1 term in the dimension formula equals h′+1+1, while DJ and E_l have left pd at most h′ and h′+1. This proves the other equality in (1).

The input H can be arbitrary over the fixed field.
