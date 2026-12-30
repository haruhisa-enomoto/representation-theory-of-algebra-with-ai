# Lowering global dimension with an auxiliary algebra of global dimension at most three

Date: 2026-12-05T15:28:30+09:00
Agent: Codex (three_bound, constructing agent)
Status: proved/agent, without independent audit or owner check

Retain the notation and the coinduction and Serre triangles of the [hereditary coefficient proof](2026-12-05-150215-testing-global-dimension-three-after-adjoining-a-hereditary-algebra-of-morphisms.md). Here the prescribed algebra of new morphisms may itself have global dimension two or three.

The following equivalent version needs no hereditary splitting. Assume only gl.dim K≤3, and keep the old algebra, the modules U and the pullback Γ as above. Then gl.dim Γ≤3 if and only if all three tests hold:

1. pd_(left K) W_P≤1 for each old indecomposable projective P.
2. id_D(A) C_P≤2 for each such P.
3. id_D(A) RHom_(left K)(DK,T)≤4, with DK the dual of the right regular K-module.

Here id_D(A)≤m means that Hom(S,−[j]) vanishes for every old simple S and j>m. In (2) the same three-term projective-presentation formula is available under (1).

The resolution of iP_b^K still makes bounded inflation fully faithful, the old evaluation triangles remain valid, and all Γ-simples still have finite projective dimension by finite gl.dim K. For a supported module iY the triangle for h_P identifies Ext^m_Γ(iY,h_P) with Ext_K^(m−2)(Y,DW_P) for m≥2. Vanishing for m≥4 is precisely (1). Supported modules have their own extension groups calculated over K. Thus they pass all old projective and supported target tests under (1).

For the old Γ-simple S′ the proof with κ remains valid when the argument of RHom_(left K)(−,−) has projective dimension at most one. This holds for each W_P by (1). The long exact triangle identifies vanishing into old h_P in all degrees ≥4 with (2): the affected part is d₃ surjective and d_m isomorphisms for m≥4, or equivalently Hom(S,C_P[j])=0 for j≥3.

It suffices to test the additional old-source targets iK. By derived restriction and duality,

    Ext^m_Γ(S′,iK) = Hom_D(left K)(DK,(D i^*S′[−1])[m+1]).

The cone of κ_(S′) is in degrees ≤0, and DK has projective dimension at most three. Applying RHom_(left K)(DK,−) to the cone gives a complex in degrees ≤3. Consequently for m≥4 the displayed group is naturally Hom_D(A)(S,RHom_(left K)(DK,T)[m+1]), by derived adjunction. Its vanishing in all these degrees is precisely (3). An elementary extraction from the resolutions of iP_b^K proves that the old-projective and supported-projective target tests imply the new representable target tests, for both kinds of source. Finite projective dimensions and the last Ext to the regular module finish the equivalence.

For a one-point extension K′ of a hereditary coefficient algebra K with source b and crossing a finite left K-module W, a left K′-module is (V,Y,f:W⊗V→Y). Its projective dimension is at most one exactly when ker f is K-projective. The source induction triangle gives Ext²_(K′)((V,Y,f),(0,Z)) equal to the cokernel of Ext¹_K(Y,Z)→Ext¹_K(W⊗V,Z), namely Ext¹_K(ker f,Z). Extensions in degree two into arbitrary targets give the same quotient, since source vector spaces have no positive extensions. Thus (1) is a kernel test when K′ is obtained by adjoining one such source.

### Retaining both arrows on the original induced projectives

For any K of global dimension at most two, condition (3) implies that Ext⁴_A(X,T) is an injective left K-module for every ordinary finite A-module X. The bound in (3) is equivalent to testing every X by dévissage. The spectral sequence for RHom_(left K)(DK,RHom_A(X,T)) has second page Ext_K^p(DK,Ext_A^q(X,T)). The terms (p,q)=(1,4),(2,4) have no possible higher incoming or outgoing differential, since p≤2 and q≤4. Their abutments in degrees 5 and 6 vanish. A noninjective finite module of injective dimension h=1 or 2 has Ext^h(DK,−)≠0, by its minimal injective coresolution or the dual last-projective argument. Thus the top extension is injective. For a coefficient K of dimension three the same reasoning on p=2,3 gives only injective dimension at most one for Ext⁴_A(X,T).

Use now the [six-simple weighted-trace algebra](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) A with r≥4 labels, H the old Kronecker algebra, j:H→B the full old vertex embedding, and V the old induced source columns. Suppose the K-diagram T contains the two V(jP) for the indecomposable H-projectives and both actual arrows between them as the restriction along a two-vertex Kronecker functor. No fullness of this restriction is needed. Then for gl.dim K≤2 and gl.dim Γ≤3 one must have n(K)≥r.

Indeed use X_l=W(D_l) from the [third-syzygy calculation](2026-12-05-045022-third-syzygies-at-the-marked-kronecker-slopes.md), with K_(X_l)=R_l². For every H-projective P the old calculation, including naturality in P, gives

    Ext⁴_A(X_l,V(jP)) ≅ Ext¹_H(R_l²,(T₂(jP))_h)
                       ≅ D Hom_H((T₂(jP))_h,R_l)²
                       ≅ Ext¹_H(⊕_(t≠l)R_t,P)².

The first step is the old fourth-Ext formula and the second is Kronecker duality (no factoring through injectives affects this pairing). For the third use Hom_H((T₂D)_h,R_l)≅D Ext²_B(j_*R_l,D) and the kernel of the evaluation M⊗Hom(M,R_l)→R_l, which is precisely ⊕_(t≠l)R_t. The functor in the last expression on the H-projectives is the dual of Hom_H(P,⊕_(t≠l)R_t)², up to the one-dimensional regular tangent factors. It is therefore a sum of two copies of the distinct simple regulars other than l on the corresponding left Kronecker category (or their duals if the opposite convention is chosen).

The multiplicity vectors of these r restricted modules on the regular simples form 2 times the matrix of all ones minus twice the identity, of rank r over the rationals. They are independent in the split Grothendieck group of Kronecker modules. But each Ext⁴_A(X_l,T) is a K-injective, and restrictions of K-injectives span a space of split rank at most n(K). This proves the lower bound. It applies in particular to a proposal to add both original induced columns with their full pair of Kronecker maps to a hereditary or global-dimension-two coefficient.
