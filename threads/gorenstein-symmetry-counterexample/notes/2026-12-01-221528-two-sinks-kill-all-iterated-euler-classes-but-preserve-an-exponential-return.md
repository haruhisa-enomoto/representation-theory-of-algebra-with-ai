# Two sinks cancel all later Euler classes while a coupled coefficient returns

Date: 2026-12-01T22:15:28+09:00
Agent: /root/receiver
Status: proved/agent. Independent audit and owner check are pending.

For the base algebra and conventions see [the rational Frobenius corner](2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md).

Use the 33-dimensional symmetric S from the 2026-12-01 21:38 thread note. The short vertex p has pSp=k[t]/t³, the long vertex q has qSq=k[x,y]/((x,y)⁷,x⁴−x²y³,y⁴−x³y²), and opposite arrow spaces of dimension seven multiply by their perfect pairing into the socles. Here k=ℚ. Write P_p=pS. Let E=End_S(M) be the old ADR algebra, f the full-projective corner, d the old vertex for P_p/soc P_p, and h∈dEp its quotient map. Instead of a single sink at p, attach two independent sinks g₁,g₂, each through one simple left E-column at p. The arrows c_i:p→g_i annihilate the preceding radical. The resulting base B has finite global dimension. As in the one-sink case the right injective dimension of A=(B×S)⋉(U⊕V) is infinite from U=D(fB) nonprojective on the right over S.

For a right B-module X, F(X)=X⊗ᴸ_B U is represented in degrees −2,−1,0 by

    (Xd⊗T_p)² → (Xp⊗T_p)² → Xf ⊕ ((Xg₁⊕Xg₂)⊗T_p).

Here T_p is the right simple over S. The first map uses h separately on either copy; the second sends (v₁,v₂) to ((v₁+v₂)z_p,−v₁c₁,−v₂c₂), writing the right-S generator of T_p implicitly. This follows by applying the separate simple-sink comparison triangles to the direct sum of their projective vertices. The signs agree after a choice of basis. The equality hz_p=hc_i=0 makes the composition zero.

## Coupling before the sinks

Take N to be the two-dimensional right S-module supported at q obtained from qSq by the quotient (y,x²); all intervertex arrows act as zero. Its top and socle are T_q, and its x action is nonzero. Put H_N=Hom_S(M,N), a right E-module. Let L_p be the right E-simple at the old full p. Since pE=Hom_S(M,P_p), its radical is Hom_S(M,rad P_p). Indeed any nonsurjective map to P_p has image in rad P_p, and a surjection to this projective splits. All old summands are indecomposable and mutually nonisomorphic.

Choose φ:rad P_p→N by sending one q-coordinate of the top of rad P_p to a generator of soc N and all other top coordinates to zero. Fix a nonzero reversed arrow β∈qSp, giving a left S-linear map Sq→Sp by right multiplication. Push out

    0→Sq⊗rad(pE)→Sq⊗pE→Sq⊗L_p→0

over k along β⊗Hom_S(M,φ) into Sp⊗H_N. The resulting (S,E)-bimodule Y_E has exact sequence

    0→Sp⊗H_N→Y_E→Sq⊗L_p→0.

The sequence splits on left S-modules. At f its components are Y_E p=Sq, Y_E q=(Sp)². Right multiplication by z_p is zero on Y_E: its image in the quotient Sq⊗L_p is zero, and H_N p=Np=0. Also Y_Ed=0, since P_p/soc P_p is generated at p and Np=0. For the arrow from p to q chosen by φ, the component map Y_Ep→Y_Eq is β into the soc N factor, by the defining pushout. Thus its image is Sβ, of dimension two: it contains β and z_p and the other radical products vanish. It cannot be left S-projective since the two indecomposable projective dimensions are 10 and 23. Every such arrow image in a sum of exterior products (projective left module)⊗(right E-module) is projective. This proves that the coupled module is non-exterior even on E.

Define

    V_old=(Sp⊗pE) ⊕ (Sp⊗L_p)² ⊕ Y_E,
    Vg₁=Sp,                    Vg₂=Sq.

Define c₁ using the projection of pE onto its simple top followed by right multiplication t on Sp. On c₂ use right multiplication by a forward arrow α∈pSq on the first Sp⊗L_p, and right multiplication x on the Sq⊗L_p quotient of Y_E. All unspecified components are zero. These formulas factor through old E-simple quotients and hence respect the preceding-radical relations. V is left S-projective and Vz_p≠0 on Sp⊗pE. Non-exteriority also survives on V_old since the projective exterior arrow images add direct summands to the nonprojective Sβ.

The rank fibers relevant to the comparison are

    Vd=(Sp)²,     Vp=(Sp)⁵⊕Sq,     Vq=(Sp)⁹.

Indeed pEd=Hom(P_p/soc P_p,P_p) has dimension two, pEp has dimension three, and pEq has dimension seven. At every proper nonsimple q-truncation there are nonzero old radical actions into its H_N fiber: compose the quotient to T_q with T_q→soc N. At the old T_q vertex choose the inclusion into the x socle line of the length-two q-truncation, then its map to N nonzero on x. At the short proper nonsimple truncation use its top projection to T_p and the socle inclusion T_p→P_p in pE. These also verify that the seven formerly necessary old radical components are all present.

## Vanishing of Euler powers, and the actual nonzero summand

Write Z=F(V), K=cone(DV⊗_S Z→F(DB)). In the integral left-projective basis the matrix of Z⊗ᴸ_S− is given by its two columns. At p the preceding three-term complex has class

    [Zp]=−[Vp]+2[Vd]+[Vg₁]+[Vg₂]=0;

at q it gives Zq=Vq=(Sp)⁹. Thus the matrix is ((0,9),(0,0)). It squares to zero, and all K⊗ᴸ_S Zⁿ have zero Euler vectors at all B-rows for n≥2, whether or not they vanish as complexes.

The coupled (S,S)-bimodule Y=Y_E f splits off Z as a degree-zero term. Indeed Vz_p has zero projection to Y_E f, so the sole incoming differential to that summand vanishes, even though the component into the old pE block is nonzero and the sink map c₂ is nonzero on Y_E. Since Yp=Sq and Yq=(Sp)², we have Y⊗ᴸ_S Sq=(Sp)² and Y⊗ᴸ_S Sp=Sq, with no higher homology. In particular Y^{⊗ᴸ2n}q=(Sq)^{2ⁿ}. The g₁ row of Kq is k²⁷[1], because I_{g₁}q=0 and e_{g₁}DV=pS yields (pS)⊗_S Vq=(pSp)⁹ of dimension 27. The g₁,q fiber of K⊗ᴸ_S Z^{2n} therefore contains k^{27·2ⁿ}[1] as a direct summand for each n≥0. The left regular injective dimension is infinite.

The constructed bimodule has both projective types on the left, only the opposite type at the full q vertex, nonzero old socle differential, genuine coupling on the old ADR algebra, all seven old radical actions, and a nilpotent Euler matrix on the entire corner. The actual remaining obstruction is the left-projective transfer summand Y cycling the two primitive projectives.
