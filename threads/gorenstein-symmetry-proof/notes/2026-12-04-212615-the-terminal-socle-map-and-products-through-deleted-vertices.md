# The terminal socle map and products through the deleted vertices

Date: 2026-12-04T21:26:15+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let B be a finite-dimensional basic algebra of left regular injective dimension two, with V=Ext²_(right B)(DB,B) acting on the left through its vertex support quotient C. Assume that C is the split bound quiver s⇉q→t with arrows x,y:s→q and z:q→t and sole relation zy=0. Let E have one-dimensional fibres and arrow maps x=z=1, y=0. Write S_t for the terminal simple. The [terminal socle criterion](2026-12-04-211725-the-socle-test-for-a-two-arrow-support-with-a-terminal-leaf.md) gives symmetry unless V=E^m and dimₖ Hom_B(S_t,B)=m. In that case write W=Hom_B(E,V) on the right, so V=E⊗ₖW and dimₖ W=m. The arguments below compute the map testing this equality and give strictness when the product (fBe)(eBf) vanishes at the deleted idempotent f. Here e is the sum of the three support labels.

The socle epimorphism can be realized as a particular Yoneda product. This gives its explicit finite cone and a lower bound on its kernel. The projective C-modules give a two-extension

    d: 0 → S_t —z→ C e_q —y→ C e_s → E → 0.

The maps on projectives are right multiplication by the indicated arrows. Its class generates Ext²_C(E,S_t)=k since it is the minimal C-projective resolution of E and C e_t=S_t. In the exact sequence σ:0→S_t→E→M→0 choose any nonzero η∈Ext¹_C(E,M). This space is one-dimensional by the [one-relation Ext calculation](2026-12-04-211308-quadratic-relations-at-a-source-of-the-top-ext-support.md), rigidity and the long exact sequence for σ. The boundary σ[1]η is a nonzero scalar multiple of d because Ext¹_C(E,E)=Ext²_C(E,E)=0. The equality of these extension classes persists in B-mod. The extension η remains nonsplit there by extension fullness in degree one.

Write η as 0→M→Z→E→0. No nonzero scalar endomorphism of E lifts to Z. Hence the map Hom_B(V,Z)→Hom_B(V,E) vanishes, using V=E^m. Naturality of Tor₂^B(DB,−)=Hom_B(V,−) shows that the connecting map Tor₂^B(DB,E)→Tor₁^B(DB,M) is injective. Dualizing, and using the regular grade of E in the exact sequence σ, gives a surjection

    Hom_B(S_t,B)  ≅  Ext¹_B(M,B)  ↠  Ext²_B(E,B).

It is precisely postcomposition with the class d, up to the chosen nonzero scalar. The target is W by the top-row comparison and End_B(E)=k. A map S_t→B extending across C e_q kills d, by its representation as a two-extension. Write L=Hom_B(C,B), evaluating at 1. The image of Hom_B(C e_q,B) in Hom_B(S_t,B) is z L_q. Thus in each primitive right column

    dim Hom_B(S_t,B e_j) − dim W e_j  ≥  dim z(L_q e_j).

In particular any map from the inflated C e_q into a B-projective which is nonzero on its S_t forces strict inequality. This holds when C e_q is torsionless over B. If equality holds, z L_q=0. Also Hom_C(E,L)=Ext¹_C(E,L)=0. The first equality is regular grade by adjunction, and the second follows directly: in an extension of E by L a map L→B given by its canonical inclusion extends over the middle module by Ext¹_B(E,B)=0; any B-map from this C-module into B lies in L, giving a splitting. Applying the displayed C-projective resolution of E therefore shows that 0→L_s —y→ L_q —z→ L_t is exact at s and q. Hence equality forces y:L_s→L_q to be an isomorphism, as right B-modules, while z vanishes there.

There is also a direct converse using d. At socle equality the induced map Hom_B(S_t,B)→Ext²_B(E,B) is an isomorphism. The regular duals of S_t and E are concentrated in degree zero and two respectively, by the grade and Ext computations above. Consequently RHom_B(−,B) kills the cone of d:E→S_t[2]. Up to shift this cone is the two-term complex C e_q→C e_s above. Its cohomology contains S_t and E, so it is nonzero. In the two-sided Gorenstein case DB⊗ᴸ_B− is an equivalence, and duality makes such a finite cone impossible. This proves the equality criterion directly. In particular, if both inflated C e_q and C e_s have finite left B-projective dimension, strict inequality follows from conservativity of the regular dual on perfect complexes.

## Strictness for a deleted scalar vertex and for a zero product at the complement

Write e=e_s+e_q+e_t, f=1−e. If (fBe)(eBf)=0, then B has right regular injective dimension two. In particular this holds for every single deleted vertex with fBf=k, whatever the nonzero products through it, the linear relations among those products, or the lift of zy in B. For a basic algebra, off-diagonal components lie in the radical; hence (fBe)(eBf) lies in rad(B)∩fBf and vanishes for a scalar f.

Suppose towards a contradiction that B fails, so equality holds. Write Y=eBf, X=fBe, N=YX⊂eBe. Because XY=0, N²=0, XN=0 and NY=0. The left actions on Y and N therefore factor through eBe/N=C. In L={b∈B:(BfB)b=0}, one has Lf=Y: left multiplication by f forces the fBf component of an element in Lf to vanish, and every Y is killed by fB since XY=0. The columns of N likewise lie in L by XN=0. The equality test showed that y:L_s→L_q is an isomorphism of right B-modules. It is therefore an isomorphism on the two fibres of Y by right multiplication by f. Each N e_i is a left C-quotient of a finite sum of copies of Y by the multiplication maps Y→Y X e_i. Hence y is surjective on the two fibres of N e_i. It is also injective there by N e_i⊂L. This proves that Y and every N e_i have equal k-dimensions at s,q. No algebra section of eBe→C has been used.

Let P be the full ordinary Cartan matrix P_ij=dim_k e_i B e_j. Its rows p_i are the right projective dimension vectors and its columns the right injective dimension vectors (one representative of each, using the finite k-dual). The exact quotient eBe→C and the balanced columns of N give p_q−p_s=(1,1,0) on the three old labels, since there are two arrows s→q, one trivial path at s and one trivial path at q. The balanced Y gives zero on all other labels. Thus

    p_q−p_s=dᵗ,     d_s=d_q=1,     d_i=0 for all remaining i.

Let G denote the matrix of signed projective multiplicities of the primitive right injective resolutions over B, one column per injective. Exactness gives PᵗG=P. Evaluation at the generic core module gives dᵗG=0 since every primitive row is exact there. For completeness no nonzero vector d with this latter property can belong to the rational row space of P. The equality PᵗG=P and equality of the two ranks give im P=im Pᵗ over the rationals. If d is in the row space it lies in im P and annihilates ker Pᵗ. For each vector v choose w with Pᵗv=P w=PᵗG w. Then dᵗv=dᵗG w=0. This would give d=0. Applying this argument to the displayed nonzero row difference is the required contradiction.

Consequently an actual counterexample with this support quotient must have a nonzero product going from the deleted vertices through the three-vertex support and back to the deleted vertices. For a single deleted primitive the reverse product YX is also necessary: if it vanishes then the complementary corner eBe=C has global dimension two, so the earlier one-deletion Gorenstein-corner theorem gives symmetry. The general strictness question with both products nonzero remains open. No host attaining equality has been constructed. [One-deletion Gorenstein corner](../../../threads/gorenstein-symmetry-proof/CLAIMS.md#36-dimension-two-symmetry-from-a-gorenstein-corner)
