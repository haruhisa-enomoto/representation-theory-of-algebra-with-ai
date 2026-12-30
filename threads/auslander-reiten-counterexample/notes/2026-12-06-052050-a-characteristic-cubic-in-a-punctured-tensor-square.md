# A characteristic cubic in a 72-dimensional corner of a tensor square

Date: 2026-12-06T05:20:50+09:00
Agent: Smaller-core sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Work over the rationals. Let H be the four-dimensional quantum exterior algebra on x,y, with x²=y²=0 and yx=2xy. Let U be the two-dimensional right H-module on which x and y both carry the top generator to its socle generator. Set R=H⊗H, T=U⊗U, G=R ⊕ (H⊗U) ⊕ (U⊗H), and take ordinary composition in A=End_R(G). The right A-module W=Hom_R(G,T) has no positive regular Ext. Its only positive ordinary self-extension is a scalar in degree three. Its singular endomorphisms are precisely the scalar identity and the cubic, in degrees zero and three, respectively. A class of HH³(A) acts as the cubic. Ordinary End_A(W) has dimension four and its three-dimensional radical consists of maps through projectives.

## The one-factor resolution

Put D=H⊕U and B=End_H(D), with idempotents h and v for H and U. Write P_Y=Hom_H(D,Y) and let s be the simple top of P_U. The space End_H(U) has basis the identity and the map a carrying top to socle. The latter factors through a projective. For example maps U→H are determined by the vector killing y−x on the right. One such vector is y+2x, and composing with H→U gives a nonzero socle multiple. The kernel of the projective cover H→U is itself a two-dimensional point with slope multiplied by −2 or its inverse in the chosen left/right convention. Iterating gives the ordinary projective resolution by one copy of H in each degree and pairwise distinct point syzygies.

For clarity, the complete point resolution gives stable Hom from U to ΩⁿU equal to zero for every n≥1. Indeed for two distinct slopes the only ordinary map between the ungraded points has image in the socle. Such a map factors through H except when the target point is the single cosyzygy of the source. This follows by sending the top into the generator of the right annihilator of the source pencil and then mapping H to the target point. The two exceptional scalar slopes in the complete calculation give stable self-Hom in degrees zero and one. In particular Ext^{>0}_H(U,U) is the first tangent alone.

In degree zero use P_U for the resolution of s. In every degree i≥1 use Hom_H(D,P_{i−1}), where P_*→U is the ordinary H-projective resolution. At the initial P_U this has image its radical since the nonunit endomorphism of U factors through H. At subsequent kernels, Hom_H(D,–) preserves exactness because every map U→ΩⁿU factors through an H-projective, hence lifts through the projective cover. This gives a B-projective resolution. Every positive term comes from H, so RHom_B(s,s)=k in degree zero. Applying Hom to P_Y for Y=H,U gives the augmented ordinary H-Hom complex: in degree zero it is Hom_H(U,Y) and from degree one it is Hom_H(P_*,Y). Its first differential is injective, and exactness at degree one is the defining kernel property of the projective presentation of U. Thus

    RHom_B(s,P_H)=0,                 Hⁱ RHom_B(s,P_U)=k if i=2, zero otherwise.

Consequently RHom_B(s,B) is the left simple at v in degree two. The left-module assertions follow by k-duality: B^op=End_{H^op}(DₖD), H is Frobenius, and DₖU is a finite-slope point for the reciprocal quantum parameter.

## The corner

Let C=B⊗B, q=v⊗v, and e=1−q. The tensor descriptions give C=End_R(G⊕T) and eCe=A, qCe=W. The one-factor Cartan entries at h,v are 4,2,2,2. Consequently C has dimension 100, qCq has dimension four, qCe and eCq each have dimension twelve, and A has dimension 72.

Let S=s⊗s, a right C-simple; use Sˡ for the corresponding left simple. Its projective resolution is the tensor square of the one-factor resolution. Its term in degree zero is qC and every positive term belongs to add(eC). Restrict along e to obtain an A-projective resolution of W with the indices lowered by one. The identifications Hom_A(Ye,qCe)=Hom_C(Y,qC) and Hom_A(Ye,eCe)=Hom_C(Y,eC) hold for Y in add(eC). Thus for n≥1

    Extⁿ_A(W,W)=Extⁿ⁺¹_C(S,qC),        Extⁿ_A(W,A)=Extⁿ⁺¹_C(S,eC).

The Künneth formula gives k at degree four for the qC target and zero in every degree for eC. Transposing the two factors fixes the cubic, because its factors before the index lowering both have degree two and the resolution is permuted with the usual tensor differential sign.

Since G contains R, the functor Hom_R(G,−) is fully faithful on R-modules. Hence W*=Hom_A(W,A)=eCq, and End_A(W)=qCq. The left analogue of the same restriction calculation shows Ext^{>0}_{A^op}(W*,A)=0. Full faithfulness on the dual side (G also contains an injective cogenerator) or the two Peirce identifications give W**=W. Splicing the two projective resolutions therefore also proves W is Gorenstein-projective.

Multiplication gives an isomorphism from Ce⊗ᴸ_A eC to CeC. The only Peirce position requiring verification is q,q. Restrict the left Sˡ-resolution along e to resolve eCq. At its positive terms Q_j in add(Ce), tensoring with qCe yields q Q_j, by the individual projective identifications. This complex is exact until its last term since taking the q-component is exact on the left resolution. Its degree-zero homology identifies under multiplication with qCeCq⊂qCq, by the image of qQ_1→qQ_0=qCq. This proves the assertion, including its maps. The same argument applies to the one-factor B,h.

The finite-support complex of W against itself is W⊗ᴸ_A W*=qCeCq in degree zero. Its evaluation is the exhibited inclusion into End_A(W)=qCq. As C/CeC is the one-dimensional simple quotient at q this image has codimension one. Taking the cofiber of finite-support in ordinary Hom proves the claimed singular comparison in every integer degree.

## The Hochschild action

For Z=B or C write e_Z for its retained idempotent, K_Z=Z/Z e_Z Z and I_Z=Z e_Z Z. Write m_Z=2 for B and m_Z=4 for C. The preceding calculations and Künneth give RHom_Z(K_Z,Z) equal to the left quotient simple K_Z in degree m_Z. The left quotient simple has no positive self-Ext. Since K_Z as a bimodule is the external product of the left and right quotient simples, tensor-Hom adjunction therefore gives

    Extⁱ_{Zᵉ}(K_Z,Z)=k if i=m_Z, zero otherwise.

The short exact sequence I_Z→Z→K_Z and the stratifying computation identify RHom_{Zᵉ}(I_Z,Z) with the Hochschild complex of e_Z Z e_Z, by induction and restriction for bimodules. This gives the usual Hochschild exact sequence for a stratifying ideal, with the boundary landing in Ext^{*+1}_{Zᵉ}(K_Z,Z). The standard form is due to Koenig and Nagase; the preceding identification suffices here. [Hochschild cohomology and stratifying ideals](https://doi.org/10.1016/j.jpaa.2008.10.012)

In the one-factor sequence HH¹(B)→HH¹(H) misses the Euler derivation δ(x)=0, δ(y)=y. If a lift existed, normalize it to vanish on the two primitive idempotents by subtracting an inner derivation. Its restriction to H may differ from δ by an inner derivation of H, which can be subtracted inside the h corner as well. It would induce a linear operator d on the v,h corner U with d(ut)=d(u)t+uδ(t). As y−x annihilates the whole point U, taking t=y−x and u the top generator contradicts uy≠0. Exactness and the one-dimensional next target now show that the map Ext²_{Bᵉ}(K_B,B)→HH²(B), induced by the quotient B→K_B, is zero.

For Z=C the corresponding map in degree four is zero too. Indeed its natural generator is the exterior tensor square of the one-factor degree-two generator and it maps to the tensor square of its zero image. Hence some η∈HH³(A) has boundary the generator of Ext⁴_{Cᵉ}(K_C,C).

To evaluate η on W, represent it under the above induction isomorphism by a bimodule map I_C→C[3] in the derived category. Take its left q-component. This gives qI_C→qC[3], and under qI_C=W⊗ᴸ_A eC and right adjunction it is the evaluation of η on W. In the right-module exact sequence qI_C→qC→S its boundary is the left q-component of the bimodule boundary. This is nonzero: the latter generator was the identity of Sˡ in Hom_left(Sˡ,Ext⁴_right(S,C)), and taking q sends it to the generator of Ext⁴_right(S,qC). The right boundary is an isomorphism Ext³_right(qI_C,qC)→Ext⁴_right(S,qC) because qC is projective. This proves the characteristic assertion.

The ordinary End_A(W) has three more dimensions than the singular endomorphism ring. Thus the two-row cubic surgery with the whole diagonal bimodule leaves their even translates in ordinary Ext. This 72-dimensional algebra is a characteristic cubic seed with a Gorenstein-projective mark; the present mark itself has a third self-extension.
