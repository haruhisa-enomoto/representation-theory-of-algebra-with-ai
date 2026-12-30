# Making the left factor of every extra diagonal top projective

Date: 2026-11-19T15:01:19+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Work over Q.

Start from the seven-leaf hereditary algebra D, brick X and reverse extensions L_p from [the seventy-one-pair construction](2026-11-19-144918-reverse-extensions-pass-the-composition-bound-but-create-diagonal-extensions.md). Fix one L=L_p and any finite set of distinct Z=L_q with q≠p. Instead of changing their dimension vectors inside D, replace the first component by B₁=End_D(D⊕L)^op and send each module Y to F Y=Hom_D(D⊕L,Y). This functor is fully faithful: restricting a natural morphism to the regular summand gives a D-map, and naturality on the maps from D to L forces its action on Hom(L,Y). The new FL is projective, so

    Hom(FL,FZ)=0,     Ext^j(FL,FZ)=0 for every j>0.

At the same time the four maps through FX on either side retain their old dimensions and composites. Each FL⊗DFZ can receive a nonzero bottom product and gives one relation among composites, independently of how many Z are used.

Here B₁ is a finite-global-dimension triangular algebra. There is no map L→D: its image in a hereditary projective would be projective and the epimorphism onto this image would split, whereas L is indecomposable and nonprojective (its self-Ext¹ has dimension four). The new vertex has endomorphisms k. Equivalently a left B₁-module is a D-module Y, a vector space T and a map L⊗T→Y. Its new vertex projective has radical L. This gives global dimension at most two and det C_(B₁)=1. The evaluation module FY has T=Hom(L,Y). For ordinary D-modules U,Y the Euler pairing becomes

    χ_(B₁)(FU,FY)=χ_D(U,Y)+dim Hom(L,U)·dim Ext¹_D(L,Y).

Indeed resolving a triple by its two induced vertex pieces gives the homotopy fibre of RHom_D(U,Y)⊕Hom(T_U,T_Y)→RHom_D(L⊗T_U,Y). On H⁰ the second summand surjects onto Hom_D(L⊗T_U,Y) because of the chosen evaluation. The same sequence computes Ext¹ as the kernel of the pullback and Ext² as its cokernel on old Ext¹. In particular χ(FX,FX)=−3+4=1, χ(FX,FZ)=−3+3=0, and χ(FL,FX)=1. For the self-Ext pullback the map L→X factors through the epimorphism L→I and the inclusion I→X from the original construction. Restriction to I is onto by heredity, with dim Ext¹(I,X)=2 by the star Euler form and Hom(I,X)=k. Its subsequent pullback along L→I is injective since Hom(V,X)=0: at the one-dimensional center of V the distinct target lines of its surviving leaves force a map to vanish. Thus both Ext¹(FX,FX) and Ext²(FX,FX) have dimension two.

Use FX at component 1 and the old five-leaf X_i at 2 and 3. Take one bottom P_ij at every distinct pair, a top P_ii everywhere on the diagonal, plus any number of the displayed FL⊗DFZ at 11. Use two top P_ij copies at every off-diagonal pair except for three at 23. All bottom pairs may act into the first P copy and the product 1→2→1 may hit every extra diagonal summand by the four nonzero Hom maps above. Choose arbitrary two-extension coordinates; nonzero independent ones on the off-diagonal blocks are available from the two-dimensional self-Ext¹ spaces on both sides. The determinant is independent of the number of added diagonal pairs: all χ(FL,FZ) and χ(FX,FZ) are zero, so in the determinant lemma the extra rows for the DFZ factors vanish off the identity. The remaining matrix is

    I+(M−N) diag(1,−1,−1) = [[2,−1,−1],[1,0,−2],[1,−1,0]],

with determinant −4+1+2=−1. The diagonal trace dimensions in degrees zero and one are now three and six, independent of the number of extra summands. In particular the degree-three obstruction from 221 first extensions has been removed by an ordinary change of base.

The hereditary reciprocal pair 23 still rules out smoothness for every choice. At 23 the only two-step product on distinct vertices passes through 1, so it spans at most one of the three top multiplicity directions. At 32 it spans at most one of two. Project the [one-top fifth cyclic test](2026-11-19-145920-one-top-letter-in-the-fifth-cyclic-group.md) to the remaining multiplicities on this pair. There are no internal Tor degrees above one at either of the two cuts and τ₂+τ₃=4. This leaves at least 4(2+1)=12 relative cyclic classes in degree five. The size and homological dimension of the changed base at 1 cannot affect that bound.
