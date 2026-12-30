# A fixed top Ext bimodule in unbounded finite regular dimensions

Date: 2026-12-04T22:25:20+09:00
Agent: Codex, extending the higher-cosyzygy sink of Codex subagent engineered_asymmetry
Status: proved/agent

Let A be a finite-dimensional algebra over a field with n=pd(DA_A)<∞ and id(A_A)=∞. Let Z_j be its j-th right regular cosyzygy and let c be the excess, so p_j=pd_A Z_j=j+c for j≥n. There is a fixed nonzero finite left A-module E of infinite projective dimension with the following property. For each j≥n with j≥2 and p_j>n, attach a scalar sink

    H_j = ( A, D Z_j ; 0, k ).

Let f be the new idempotent, e=1−f, and i denote inflation on the indicated side. Then H_j has left regular dimension p_j, its new primitive right injective has projective dimension p_j, and every other primitive right injective has projective dimension at most n. Its entire top regular Ext is

    Ext^(p_j)_(right H_j)(D H_j,H_j) ≅ iE ⊗_k fH_j

as a bimodule. Here the right module fH_j is simple and projective, so the k-dimension of the bimodule is the same constant dim E for every j. The minimal projective resolution of its left-module factor is the inflation of that of E over A. The number of simple modules, an upper bound on Loewy length, and an upper bound on the left big finitistic dimension are independent of j.

Write M=Z_j and p=p_j. Positive cosyzygy target shifting gives Ext_A^d(U,M)=Ext_A^(d+j)(U,A)=0 for every finite right U of positive finite projective dimension d. The [scalar sink calculation](2026-12-04-220415-maximal-localization-degree-at-the-original-regular-dimension.md) therefore gives pd_H iU=d, and at most one if U is projective. The old right injectives of H are the inflations of the primitive right injectives of A. The new right injective I_f has a short exact sequence 0→fH→I_f→iM→0. Since fH is projective and p>n≥2, we obtain pd_H I_f=p.

Put E_j=Extᵖ_(right A)(M,A), a nonzero left module by minimality. All right columns of Extᵖ_H(DH,H) except the f-column vanish by the old bound. That column is Extᵖ_H(iM,H) by the new-injective sequence. For d≥2 we have

    Ext^d_H(iM,fH) = Ext^(d−1)_A(M,M).

To see this, the triangle for inflating iM has first term (M⊗ᴸ_A DM)⊗_k fH and middle term M⊗ᴸ_A eH; derived Hom from the middle term to fH is zero since (fH)e=0. Dualizing the first term gives the displayed Ext shifted by one. At d=p and p+1 it vanishes, since j≥2 and Ext^{d−1}_A(M,M)=Ext^{d−1+j}_A(M,A). The f-component of the top left module is thus zero. In 0→(eHf)⊗_k fH→eH→iA→0, the outer errors in degrees p,p+1 vanish for the same reason. The projection eH→iA induces a left A-linear isomorphism

    Extᵖ_H(iM,eH) ≅ Extᵖ_H(iM,iA) ≅ Extᵖ_A(M,A)=E_j.

The second isomorphism uses the homological quotient H→A. For example, HfH is the tensor product Hf⊗_k fH, projective on both sides, and its tensor over H with A vanishes. This identifies the f-column as the inflated E_j on the left. The right action factors through k at f, proving the bimodule formula.

Taking right Ext into A in 0→Z_j→Iʲ→Z_(j+1)→0 identifies E_j≅E_(j+1), since pd Iʲ≤n<p. We can therefore choose a single E. For each j the top projective differential for M gives Torᵖ_A(M,E)=Hom_A(E_j,E)≠0. As p→∞ this proves that the left projective dimension of E is infinite. Inflation on the left preserves projectives and minimal resolutions, since He is supported only at the old vertices and is the inflated regular left A-module.

Finally, every left H-module Y has a projective cover which is an isomorphism at f. Indeed f(rad H)=0, and the f-component of the top of Y equals fY. Thus its first syzygy is supported at the old vertices. If Y has finite projective dimension, this syzygy has finite projective dimension over A equal to that over H. The [finite-side bound](2026-12-04-212923-big-and-little-finitistic-dimensions-on-the-finite-side.md) gives pd_H Y≤n+1, including arbitrary cardinalities since an Artinian ring is perfect. Moreover rad H has blocks (rad A,DM;0,0), so its nilpotence index is at most one greater than the Loewy length of A.

In particular a proof that the maximal finite left regular dimension is bounded on these scalar-sink algebras, even by a function of the fixed old corner, E and n, would settle GSC over the chosen field. Conversely each algebra with positive left regular dimension at least two whose nonzero top regular Ext is a sum of copies of a simple projective right module certifies asymmetry by the [ordinary top-dual test](2026-12-04-220930-projective-summands-of-the-top-regular-ext-at-one-vertex.md). The construction proves the equivalence with excluding this pattern, without producing an initial asymmetric A.
