# An explicit idealizer in the ordinary path context

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Use [An algebraic path context and its section filtration](2026-12-20-103152-a-morita-context-over-ordinary-path-algebras.md) and enlarge the free external slots as needed so that both ordinary path representatives have a loop at every vertex. This is possible by the coordinate description in [The section algebras are ordinary path algebras up to Morita equivalence](2026-12-20-103152-ordinary-quivers-for-section-algebras.md). Put D=End_R(N_R) and write N* for the right R-dual of N. The action embeds S in D since N is a left S-progenerator. The ideal J=N T is a left D-ideal under this identification: the context map T N→R embeds T in N* by passing to N⊗_R− and using the context identities, and N N*=D. Thus D J=J and D/S is a right D_B=S/J module.

There is an explicit isomorphism of S–D_B bimodules

    D/S ≅ S⊗_B P^∨,

where P^∨ is the left-adjoint bimodule to P viewed as D_B–B. Indeed for an arbitrary left S-module Y,

    Hom_S(D/S,Y)
       = ker( Hom_S(D,Y) → Y )
       ≅ ker( N⊗_R Hom_S(N,Y) → Y )
       ≅ P⊗_B Y.

The middle identification sends n⊗φ to d↦φ(d n). It is bijective by finite right R-projectivity of N. Its map to Y is evaluation at 1, and the last displayed isomorphism is therefore the lifted counit sequence. Right multiplication on D acts on the Hom space by precomposition, giving the usual S-action of ĜF̂, and on the kernel this is the D_B-action on P. The claim follows by adjunction and Yoneda. Here P^∨=Hom_{Bᵒᵖ}(P_B,B_B) is the inverse to P under Morita equivalence. Indeed Hom_B(P^∨,Y)=P⊗_B Y by finite projective duality.

It follows that D/S is projective over S⊗D_Bᵒᵖ. To check this tensor on the right with the Morita bimodule P, obtaining S regarded as an S–B bimodule. This is externally projective: in the presentation S=T_B H/(ι(1)−1) from [An algebraic path context and its section filtration](2026-12-20-103152-a-morita-context-over-ordinary-path-algebras.md), the map S→S⊗_B H given by s↦s⊗ι(1) is S–B linear and splits by multiplication. The middle term is externally projective since H is.

Consequently

    S={ d∈D : J d⊂J }.

In fact if J d⊂J then the image of d in D/S is killed on the left by J. Since this module is S-projective it has no nonzero finite-dimensional S-submodules. This follows after Morita transfer to an ordinary path algebra with a loop at each vertex, where successive left multiples by powers of a loop at the current vertex give independent vectors from any nonzero element supported at that vertex. Thus d∈S. The reverse containment holds because J is an ideal of S.

These formulas also give the uncompleted finite-to-infinite embedding in the ordinary path context, as in the earlier construction for completions. Put X=N*/T. Then N⊗_R X=D/J, and for any finite D_B-module V there is a natural sequence

    0→V→N⊗_R X⊗_{D_B} V→S⊗_B P^∨⊗_{D_B} V→0.

It is split over S, since the final term is S-projective, and exact by the external projectivity above. Therefore V↦X⊗_{D_B}V is exact by faithful exactness of N, and its values are finitely presented over R since X has the presentation T→N* and V is finitely presented over D_B. It is fully faithful: X⊗_{D_B}V=N*⊗_S V by N*J=T, and adjunction gives

    Hom_R(X⊗V,X⊗W)=Hom_S(V,N⊗X⊗W)=Hom_{D_B}(V,W).

The final equality again uses the absence of finite-dimensional S-submodules in S-projectives. In particular S is an idealizer inside a ring D Morita equivalent to an ordinary path algebra, the quotient by its left ideal embeds this finite module category, and all actions are algebraic. This does not imply equality of the projective ranks of D and S.
