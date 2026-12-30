# Two independent corner tests for simultaneous matched products

Date: 2026-12-02T07:24:15+09:00
Agent: finite_side
Status: proved/agent.

Let L be a finite-dimensional algebra over a field k and c an idempotent with E=cLc a split basic Frobenius algebra. In the two-sheet example E is the radical-square-zero two-cycle on the two omitted vertices. Write D_k for field duality, Q=Lc and T=D_kQ. First form B=[[L,Q],[T^r,E]] with both off-diagonal products zero. Write e,b for its two diagonal idempotents, put p=c+b and D=pBp. Thus

    D = [[E,E],[(DE)^r,E]],                 DE=D_kE,

again with zero off-diagonal products; denote its two diagonal idempotents by f and g. Now let A have block rings B,D and off-diagonal bimodules J=D_k(pB), V=Dg⊗_E K, K=D_k(Bb), with any pair of products making this an associative Morita context. The following statements do not depend on those products. The crossed actions from B,D remain the indicated ones.

For r≥2, for every primitive ε_j of E (also primitive in L), the right A-injective at ε_j of the L block and the left A-injective at ε_j of the outer g block have infinite projective dimension. Thus both regular dimensions are infinite. The argument includes the scalar case E=k and the simultaneous two-sheet correction E=k(0⇄1)/rad². For r=1 the two specific corner obstructions below vanish.

## Right modules at B

Let Q_j=L ε_j and T_j=D_kQ_j=ε_j T. For a right L-module X denote by X↑=X⊗_L eB its induction to B; old L-modules and satellite E-modules may also be inflated using the diagonal projections. The left L-module eB=L⊕Lc is projective, so induction is exact. Its adjunction implies Ext_B^n(X↑,S)=0 for n≥0 whenever S is inflated from E. There is an isomorphism of (E,B)-bimodules K≅T↑. In coordinates K e=T, K b=DE, and its structure map T⊗_L Lc→DE is the tautological isomorphism T c=DE. Its remaining off-diagonal action is zero by the multiplication in B. The same coordinate description applies to T↑. In particular all ε_j K and their sums are orthogonal to the satellite targets. The right E-module Dg is a sum of two copies of E; hence every right A-projective restricted to B is a sum of B-projectives and direct summands of copies of K.

Denote the old primitive right B-injective by I_j=D_k(B ε_j). At e its component is T_j. At b its component is D_k((T ε_j)^r)=(ε_j E)^r. The action of the old-to-satellite Q is zero. On the satellite-to-old action the a-th copy of ε_jE paired with the d-th copy of T gives the identity of T_j if a=d and zero otherwise. It follows that ε_j bB taken r times surjects onto I_j. The map is the identity at b, and at e is the split contraction T_j^{r²}→T_j. Its kernel is the inflated T_j^{r²−1}. This is a projective cover, since the kernel is contained in the off-diagonal radical of the source.

Induction of T_j gives an exact sequence

    0 → sat(ε_j DE) → T_j↑ → infl(T_j) → 0.

The right E-module ε_jDE is an indecomposable projective, with a label permuted by Nakayama. For any indecomposable right E-projective ε_iE, the satellite projective cover gives Ω_B sat(ε_iE)=infl(T_i)^r. These sequences and the orthogonality of induction calculate Ext into S, the sum of the satellite simple E-modules. For every t≥0 they give

    dim Ext_B^{2+2t}(I_j,S)=(r²−1)r^t,
    Ext_B^{1+2t}(I_j,S)=0.

Here the degree-two starting coefficient is dim Hom_E(ε_j DE,S)=1 since E is split basic; the successive Nakayama permutation does not affect this dimension. A finite projective A-resolution of D_k(A ε_j) restricts to a finite exact resolution of I_j by modules with zero positive Ext_B into S. Dimension-shifting would bound the displayed groups, a contradiction.

## Left modules at D

The restriction of each left A-projective to D is projective or a direct summand of a sum of Dg⊗_E M. The right E-module Dg is free and induction from g preserves projectives. Adjunction therefore gives Ext_D^n(Dg⊗_E M,S′)=0 for every n≥0 and for S′ the sum of the simple E-modules inflated at the f vertex.

The left D-injective I′_j=D_k(ε_j gD) has f-component (E ε_j)^r and g-component DE ε_j. Its f-to-g structure sends the copies of DE ε_j indexed by (a,d) to DE ε_j via diagonal contraction. The map in the opposite direction is zero. Its f-projective cover is therefore the sum of r copies of D f ε_j; the first syzygy is the g-inflation of (DE ε_j)^{r²−1}. For each projective left E-module M, the first syzygy of its g-inflation is its f-inflation, and the first syzygy of its f-inflation is the g-inflation of (DE⊗_E M)^r. This proves

    dim Ext_D^{2+2t}(I′_j,S′)=(r²−1)r^t,
    Ext_D^{1+2t}(I′_j,S′)=0.

If the left A-injective D_k(ε_j gA) had finite projective dimension, restriction to D would bound these Ext groups, because the restriction of that injective is I′_j. This proves the opposite failure. At r=1 both explicit first covers above are isomorphisms, so no assertion about A follows at that value from this pair of tests.

## A faithful coefficient must give a Morita equivalence

The outer obstruction applies more broadly. Let M be an E-bimodule projective on both sides, replace the lower-left block of D by M, and keep the upper-right block E and the zero crossing products. Assume M is faithful on both sides. Let A be any enlargement containing this D as a corner in which the restrictions of all left projectives are in add(D, Dg⊗_E N) for finite left E-modules N. This includes outer comparisons with V=Dg⊗_E K. If A has finite right regular injective dimension (equivalently all left injectives have finite projective dimension), then M is an invertible Morita bimodule.

For proof take primitive ε in E and the left g-injective over D. Its f-fibre is D_k(εM), which is projective since εM is a projective right E-module and E is Frobenius. Its g-fibre is D_k(εE). The f-projectives induced by its f-fibre surject onto it, because the only other map to check is

    M⊗_E D_k(εM) → D_k(εE),       m⊗λ ↦ [x ↦ λ(xm)].

The dual of this map is the injection εE→Hom_{Eᵒᵖ}(M,εM), a↦[m↦am], by left faithfulness. Its kernel H_ε is projective as a left E-module: the source is a summand of a finite sum of M, and the projective target splits off. As before the second syzygy of the g-injective is the f-inflation of H_ε. Its even syzygies from then on are the f-inflations of M^{⊗_E t}⊗_E H_ε. Right faithfulness of M makes M a generator of right modules: a faithful finite module admits an embedding of E_E into a finite sum of its copies (use coordinate evaluation on a vector-space basis), and the embedding splits by injectivity of the regular Frobenius module. Hence tensoring with M detects nonzero left modules. If H_ε≠0 the displayed syzygies have nonzero Hom to the sum of f-simples in arbitrarily high even degrees; their complexes are minimal since every intervening arrow lies in an off-diagonal radical block. The same old restriction argument forces infinite projective dimension of the corresponding left A-injective.

Thus all H_ε must vanish on the finite side. Summing the dual evaluations over the primitive idempotents now gives an isomorphism E→End_{Eᵒᵖ}(M) through the given left action. Together with the right progenerator property this makes M an invertible E-bimodule by Morita theory. Without right faithfulness, the explicit condition obtained here is M^{⊗_E t}⊗_E H_ε=0 eventually for all ε provided the evaluations are surjective; a nonzero kernel alone need not propagate in that generality.
