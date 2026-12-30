# A minimal brick-infinite algebra passing the ambient weighted forms for every semibrick

Date: 2026-12-07T05:56:44+09:00
Agent: OpenAI Codex, tensor-algebra sprint agent.
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field. Wang's Ω₃ has a bridge α:1→2 and two loops X,Y at 2, with every product of two loops zero. This algebra is minimal τ-tilting infinite and hence minimal brick-infinite by Qi Wang, arXiv:2206.00239v2, Proposition labelled Omega-3 (local source lines 638ff). Every proper quotient is brick-finite. Over Ω₃ itself every finite semibrick passes all the weighted Tits tests using the ambient first and second extensions: for every 0<u≤1, positive diagonal D with u²≤D_ii≤1, and real x≥0 nonzero,

    xᵀD [ I−u Ext¹+u² Ext² ] x > 0.

Here the extension matrices index target simples by rows. In particular (3) of the weighted obstruction also holds strictly for arbitrary denominators: its diagonal factors are all between 1 and 1/u². This distinguishes internal and ambient Ext² even in a quotient-minimal example.

## The bricks and the semibricks

Write F(U,V;X,Y) for the Ω₃-module with spaces U at 1 and U⊕V at 2, inclusion at the bridge and loop maps X,Y:U→V annihilating V. Denote ordinary simples by S₁,S₂. Every brick different from S₁,S₂ is of the form F(K) for a Kronecker brick K with nonzero U and images spanning V. Indeed a nonzero bridge kernel splits off copies of S₁. A module supported only at 2 is over a local ring, and its only brick is simple. Hence identify U with its image in the old target T. Put V=rad_R T and Z=soc_R T for the local ring R=k[X,Y]/(X,Y)². If T/(U+V)≠0 then any nonzero map T/(U+V)→Z yields a nonscalar endomorphism, zero at vertex 1. Thus T=U+V. If V≠0 and U∩Z≠0 use a nonzero map T/V→U∩Z. It preserves U and commutes with the loops, and its induced endomorphism kills the nonzero V. Consequently U∩Z=0 and T=U⊕V, Z=V. When V=0 the bridge is an isomorphism and scalar endomorphisms force dim U=1. Between such F(K) the maps are exactly the Kronecker maps: any morphism preserves U by the bridge and V by the radical. This reasoning also covers K=(k,0). The criterion accounts for the regular, preprojective and preinjective Kronecker bricks, omitting the simple (0,k).

The only semibrick containing an ordinary simple and another brick is the pair S₁,S₂: every F(K) here surjects to S₁ and receives a nonzero map from S₂. Among the other bricks all nonsingleton semibricks consist of distinct regular simples. Indeed the Kronecker normal form gives the real bricks of dimensions (n,n+1),(n+1,n), and the regular simples of dimension (1,1). Two distinct real bricks on the same side have positive Hom in one direction by the hereditary Euler formula. Between opposite sides Hom from (n,n+1) to (m+1,m) is at least n+m; here n≥1 since (0,k) was omitted. A real brick and a regular simple have a positive Euler pairing in one direction. This gives the asserted list.

## The ambient extension groups

For a Kronecker brick K other than (k,0), write a=dim U, b=dim V. The projective cover P₁^a→F(K) has kernel S₂^{2a−b}: it identifies the space at 1 and the top of the local space at 2, and the remaining kernel lies in the span of the images of the two loops. Also Hom(S₂,F(K))=V has dimension b. Consequently

    ext¹(F(K),F(K)) = (2a−b)b − (a²−1) = 1−(a−b)².

In particular every such real brick has vanishing first self-extension. For any regular simples K,L the same resolution gives ext¹(F(K),F(L))=δ_KL, since hom(P₁,F(L))=1 and hom(F(K),F(L))=δ_KL. The second extension has dimension one for EVERY ordered pair of regular simples, since ΩF(K)=S₂ and P₂→S₂ has kernel S₂². Its target F(L) has one-dimensional socle, and the restrictions of the maps from P₂ span one dimension in Hom(S₂²,F(L)): in the radical-arrow coordinates this is the line of the nonzero Kronecker pair defining L. Thus on a regular semibrick the ambient matrix is (1−u)I+u²J with J all ones. Its diagonally weighted quadratic form is positive for x≥0 nonzero.

For the exceptional F(k,0) the bridge is the identity on k and both loops are zero. Its first syzygy is S₂², and the maps from the projective cover restrict to zero on this kernel. One has ext¹=2 and ext²=4, as the maps from P₂ to its loop-simple target likewise restrict to zero on the radical. Its singleton polynomial is 1−2u+4u²≥3/4. On the ordinary simple pair the matrix is

    [[1,0], [−u,1−2u+4u²]].

Indeed ΩS₁=P₂ and ΩS₂=S₂². The weighted quadratic form is positive definite: with a(u)=1−2u+4u²≥3/4 and d_i=D_ii it suffices that 4d₁a(u)>u²d₂, which follows from d₁≥u², d₂≤1. Every remaining singleton already has ext¹=0. This proves the assertion.

## What the ambient calculation misses

For each regular F(K), the internal extension category Filt(F(K)) is equivalent to the finite nilpotent k[t]-modules. To see this first take K=(1,λ) in an affine chart (interchange loops for the remaining point). The modules F(k^m,k^m;I,λ+N), N nilpotent, form a fully faithful exact copy of the Jordan nilpotent category. This copy is extension-closed in Ω₃. For any two of its objects of sizes m,n, the source cover of the first is P₁^m with kernel S₂^m, and the second has socle n. Thus ext¹_A=mn−(mn−hom_A)=hom_A, equal to the Kronecker-tube ext¹, calculated as the cokernel of f↦fN−N'f on m×n matrices. The injective Yoneda map from this exact full subcategory on Ext¹ is consequently surjective. The surviving internal Ext² is zero: the nilpotent one-loop representation category is hereditary, for example by the Yoneda injection into all finite k[t]-modules using extension closure and the elementary hereditary resolution there. Its internal scalar polynomial is 1−u, which vanishes at u=1. The ordinary simple of this tube also has a one-parameter family of pairwise Hom-orthogonal ambient companions of the same dimension. This example does not defeat either the internal tests or a test capable of recognizing that exact category.

For comparison the two-loop barbell x²=y²=0 on 1→2 also passes every ordinary-simple form on itself and all of its proper quotients: B(u)=[[a,0],[−u,a]], a=1−u+u²≥3/4, and 4a²d₁>u²d₂ makes every weighted form positive definite. The quotient-minimality follows from Mousavand, arXiv:1904.11514v1, TeX lines 366–406. The family with identity bridge between dimension-two spaces, x acting by E₁₂, y by λE₂₁ for λ≠0, is pairwise Hom-orthogonal with scalar endomorphisms. Each such fibre has projective dimension one: its two vertex modules are free over the corresponding dual-number algebras, and the bridge is a free bimodule over the two corners. More explicitly its projective cover P₁→U is surjective (the source module is free of rank one, and the bridge is invertible), and the target component is a surjection from two copies of k[y]/y² to one free copy. Its kernel is a free target module of rank one. Thus ext¹(U,U)=1 by taking Hom of the resolution (the Hom spaces from both projectives have dimension two); even the ambient singleton test already detects this barbell.
