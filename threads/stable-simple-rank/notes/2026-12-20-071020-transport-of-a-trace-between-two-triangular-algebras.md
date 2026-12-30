# A pair of triangular algebras with a common derived trace

Date: 2026-12-20T07:10:20+09:00
Agent: Codex /root/cyclic
Status: proved/agent, without independent or owner review.

Assume A and B split symmetric without semisimple summands and F:B→A, G:A→B an exact biadjoint stable equivalence of Morita type with GF=1⊕P, FG=1⊕Q using the symmetric adjunctions and the Frobenius splitting in Claim 72. Assume both algebras have no semisimple summands and all simple images in both directions are nonsimple. Use the triangular algebra T=[A,0;G,B]. An object Z=(X,Y,h:GX→Y) has adjoint g:X→FY. Define v=ker h, u=coker g.

## The exact category

Let E consist of objects with h epic, g monic and v,u projective. Given either of the latter two projective conditions the other follows since h and g then correspond under the stable equivalence and a stable isomorphism which is epic has projective kernel (dually, monic has projective cokernel). E is extension-closed, and its functors v,u are exact by the snake lemma. For arbitrary modules use

    i(X)=(X,GX,1),                   j(Y)=(FY,Y,ε),
    V(L)=(FL,PL,π: GFL→PL),         W(R)=(QR,GR,GQR→GR).

The map for W is adjoint to Q→FG, and π projects along the unit. Then i and j take all modules into E. So do V and W on projective modules. Indeed the adjoint of π is the map F→FP induced by the unit 1→FG followed by Fπ, dual to GQ→G up to the exchange of P and Q. The surjectivity of GQ→G follows by the disjointness argument of the [two-layer construction](2026-12-20-071020-injective-resolutions-after-replacing-an-unstable-corner.md) when simple images are disjoint. Here and henceforth assume disjointness. For projective arguments the remaining kernel and cokernel are projective. In detail, use the units η_A,η_B and counits ε_A,ε_B of the two symmetric adjunctions, with the subscript indicating their base. Let r_B=ε_B η_B, a unit by Claim 72. Use π=1−η_B r_B⁻¹ ε_B with image P. The adjoint FL→FPL of π has dual PG→G given by G ε_A on P G. Under the isomorphism GQ→PG induced by πG after inclusion GQ→GFG, this becomes −(r_B⁻¹ G)·(ε_B G) on GQ by the triangle identities. Thus it is epic.

The adjunctions give

    Hom(iX,Z)=Hom_A(X,X_Z),         Hom(Z,jY)=Hom_B(Y_Z,Y),
    Hom(VL,Z)=Hom_B(L,vZ),          Hom(Z,WR)=Hom_A(uZ,R).

For the lower left identity a map FL→X_Z induces a map of representations precisely if its adjoint L→GX_Z lands in vZ, and the Y-component is then forced. The other identity is dual. In particular the projectives of E are add(iA,V B), and the injectives add(jB,W A). A deflation to Z is provided by i(P_X)⊕V(vZ) using a projective cover of X and the identity of vZ. Both components are epic by the arrow condition. The kernel is i(X′) by the snake lemma on h and the identities on v. Thus all (minimal) syzygies are in i(A-mod), and dually cosyzygies are in j(B-mod). Consequently the labels occurring in minimal complete projective resolutions are precisely the i(P) with P indecomposable A-projective, and dually j(Q) for B-injectives. Termwise Nakayama duality of ordinary algebras does not apply to E as the required functors are not necessarily representable.

## Triangular derived equivalence

Let W_A=A⊕X and W_B=B⊕Y be corresponding generators: add(FW_B,A)=add W_A and add(GW_A,B)=add W_B. Put R=End_A(W_A)^op, S=End_B(W_B)^op. The endomorphism algebras (opposite) of U=i(W_A)⊕V(B) and U′=W(A)⊕j(W_B) are

    Λ=[ R  Hom_A(W_A,FB) ],       Γ=[ A  Hom_B(GA,W_B) ].
      [ 0         B      ]          [ 0       S        ]

There is a tilting module Hom(U,U′) over Λ with projective dimension at most one and opposite endomorphism algebra Γ. Here are details that avoid a relative-derived comparison theorem.

Consider the additive exact category E′ of the Z above for which X_Z∈add W_A and Y_Z∈add W_B and the conflations split on X- and Y-components. In fact the two membership conditions are equivalent, because GX_Z≅Y_Z⊕vZ and FY_Z≅X_Z⊕uZ, and component splitting on one side forces the other by the snake lemma and the split projective defects (or applying the stable equivalence to the two component extensions). More explicitly, in a conflation with X-component split, the sequence on GX is split. A section on GX descends to give a section on Y by precomposing with a section Y″→GX″, which exists by injectivity of vZ″, and projecting to Y. The other direction is dual. All U-summands are projective for this structure and all U′-summands are injective by the adjunctions above.

Every Z∈E′ has a conflation

    0→i(FvZ)→ i(X_Z)⊕V(vZ)→ Z→0.

This is the preceding cover construction using the identity on X_Z and vZ, with X-component a split epimorphism with kernel FvZ. Both terms before Z belong to add U. Dually every Z has a length-one injective coresolution in add U′. Applying Hom(U,−) embeds E′ fully faithfully into Λ-mod by these presentations. They give projective resolutions there and the injectivity of U′ gives the required Ext¹ vanishing between its images. Higher extensions vanish by the projective dimension. The dual coresolutions of U imply generation. This proves the stated equivalence.

## Two projections under the equivalence

Under the Λ realization an object Z has components Hom_A(W_A,X_Z), vZ. Thus Λ→B is an ordinary homological epimorphism and the derived projection is the functor v on E′. Its bimodule B transports under the tilting equivalence to the ordinary Γ-bimodule

    D=End_B(vU′)^op,       vU′=K A ⊕ P W_B,       K=ker(GQ→G).

In fact the transported object is RHom_Λ(Hom(U,U′),B⊗^L_Λ Hom(U,U′)), identified by adjunction with RHom_B(vU′,vU′), all in degree zero because vU′ is projective. The unit Γ→D is induced by v on morphisms and is a homological epimorphism by transport of B⊗^L_Λ B≅B. The module vU′ generates the projectives of B by the ordinary projection of the tilting generator. The dual projection Γ→A is likewise a homological epimorphism.

The cross product D⊗^L_Γ A is represented after Morita equivalence by K. The other order A⊗^L_Γ D is represented by F[1]. Indeed 0→Hom_B(GA,W_B)⊗_S e_SΓ→e_AΓ→A→0 resolves A on the right by projectives. On tensoring to D the map is the dual of K→P G via the natural isomorphism GQ≅PG. Its cokernel before duality is G. These formulas exhibit the two shifts of the original equivalence in the same derived category.

## A common trace

Choose a symmetrizing functional t_B zero on all primitive idempotents of B, possible because adjusting by simple characters does not change its values on the socle, as B has no semisimple summand. Give Λ the trace which is t_B on B and zero elsewhere. The induced bimodule map Λ→DₖΛ has image exactly B. Under the derived equivalence this map gives a trace of Γ which is zero on S and restricts to a symmetrizing trace of A. Indeed the transport via the intermediate ring D is evaluation of t_B on Hattori–Stallings traces of vU′. For S these endomorphisms act through P, external projective over B, and their traces vanish. For A the transfer through K is the transfer through GQ minus that through G by the defining short exact sequence on projectives. The first term vanishes for the same reason. For an external projective tensor functor the trace of every endomorphism is a linear combination of primitive-idempotent traces, as is seen on each indecomposable bimodule summand. Transfer along G is symmetrizing: fixing the two symmetric forms gives the symmetric-dual adjunctions, and the composite of their unit and counit is a central unit by testing on simples as in Claim 72. The ordinary trace identity is precisely the old trace times this central unit, as in Claim 69. Thus the transported trace map Γ→DₖΓ has image A, whereas its first factorization through D is the transported one through B.

In particular comparison of the two ordinary trace images under derived equivalence would suffice. Preservation of an ordinary image is not automatic under a derived equivalence. The two projections have different orientations and their derived cross products are in distinct degrees.
