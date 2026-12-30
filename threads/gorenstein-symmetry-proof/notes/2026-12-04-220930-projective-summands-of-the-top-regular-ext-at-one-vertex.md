# Projective summands of the top regular Ext at one vertex

Date: 2026-12-04T22:09:30+09:00
Agent: Codex subagent engineered_asymmetry (fixed-dimension summand and attaching module) and Codex (cosyzygy formula and projective top bimodule)
Status: proved/agent

Let A be a finite-dimensional algebra over a field k, with n=pd(DA_A) finite and at least two. For a failure of symmetry let c be the highest cohomological degree of the canonical localization by right injectives, let G be the image of the right regular module there and let Z_j be its j-th ordinary right regular cosyzygy. The [scalar-sink theorem](2026-12-04-220415-maximal-localization-degree-at-the-original-regular-dimension.md) constructs a failure H=(A,D Z_j;0,k) at the same n, with j=n−c. Its canonical generator corresponds to G⊕(G[j−1])^(dim Z_j+1), and the new localized right projective fH corresponds to G[j−1]. Write V_H=Extⁿ_(right H)(DH,H). The top-degree identity is D H^(n−1)(R_H)=Hom_(right H)(V_H,H). These descriptions also hold with the indicated localization summands for indecomposable summands of Z_j.

## A simple projective summand at fixed dimension

For the normalized sink j=n−c write f for the added primitive idempotent. Its image G[j−1] in the scalar-sink formula maps nontrivially to the unshifted G in degree n−1, by any nonzero class of Hᶜ(R_A). Under the usual identification e_a H*(R_H)e_b=Hom(L(e_bH),L(e_aH)[*]), this proves H^(n−1)(R_H)f≠0. Dualizing the top-degree identity interchanges components and gives

    Hom_(right H)(V_H,fH) = f Hom_(right H)(V_H,H) ≠ 0.

Since fH is simple and projective, any nonzero map onto it splits. Hence every failure at dimension n produces at precisely the same n a new algebra in which V_H has a simple projective right direct summand at a scalar sink. Conversely the existence of such a summand certifies failure, since it makes the top-degree group nonzero. The ordinary condition for the class at n can therefore be narrowed to the absence of these scalar-sink simple projective summands.

If c<n−1 then j>1 and the degree-(n−1) maps from G[j−1] have only the unshifted G as target, while none goes into the sink summand. Hence f H^(n−1)(R_H)=0, and the multiplicity of fH in the right module V_H is dim Hᶜ(R_A). If c=n−1 then j=1 and the new generator is dim Z₁+2 copies of G. Now the same multiplicity is (dim Z₁+2)dim Hᶜ(R_A). Indeed Hom(V_H,fH) counts the multiplicity since a nonzero map from an indecomposable right module to the simple projective splits.

For the sink construction the attaching module can be indecomposable. Decompose Z_(n−c) into indecomposables. The splitting of L_A Z_(n−c)=G[n−c] shows that, for at least one summand N, there is a nonzero map (L_A N)[−1]→G[n−1]. This N has pd≤n, and all maps from ordinary projectives into N factor through the injective just preceding Z_(n−c). It remains a summand of a positive cosyzygy, so inflation of every module of finite pd≥1 preserves that pd by the same Tor argument. The sink on N thus has left dimension n and generator G⊕(L_A N)[−1]^{dim N+1}, with Hom(V_H,fH)≠0. In fact pd_A N=n: the simple projective summand gives V_H f≠0, that is Ext_H^n(I_f,H)≠0. If pd_A N<n, then pd_H iN≤max(1,pd_A N)<n, and the new-injective sequence would give pd_H I_f<n.

## The class at the sink from the next cosyzygy

More generally let H=(A,DN;0,k) have a scalar sink f and n=pd(DH_H) finite with n≥2. Denote inflation of right A-modules by i, and put V=Extⁿ_(right H)(DH,H). If N→I is its injective envelope over A, put Z=I/N. The left H-module of multiplicities at f in the semisimple right top of V is

    (V/V rad H)f ≅ Ext^(n+1)_(right H)(iZ,H).

Consequently V has the simple projective fH as a right summand exactly when pd_H(iZ)=n+1. This applies to any attaching N under the stated finite bound.

Indeed the new right injective I_f has an exact sequence 0→fH→I_f→iN→0. All other right injectives are iI_j, with I_j the primitive right A-injectives. Since fH is projective and n≥2, the maps from iN and I_f into the right regular module give identical n-th Ext groups. Every map I_f→iI_j factors uniquely through iN. Applying n-th Ext by precomposition with all such maps gives precisely (V rad H)f inside V f: the off-diagonal right corner eHf is the space of these maps under duality of the primitive injectives, and f(rad H)f=0. Every map N→I_j factors through N→I; conversely I is a sum of the primitive old injectives. The quotient is therefore the cokernel of Extⁿ_H(iI,H)→Extⁿ_H(iN,H). Since iI is a sum of right H-injectives, its (n+1)-st Ext vanishes and the short exact sequence with quotient iZ gives the assertion. Both iN and iI have projective dimension ≤n: for iN use the new-injective sequence and n≥2. Thus pd_H(iZ)≤n+1 and the last Ext is nonzero precisely at equality, by minimality. Any map onto the right simple fH splits by projectivity.

## The whole top Ext as a right projective at a source

From a failure over A of finite left regular dimension n one can also construct failures with arbitrarily large left regular dimension n′ such that the entire top regular Ext is projective on the right. Indeed its bimodule structure and all its left-module constituents can be held fixed up to multiplicity and inflation from A.

Use right A-modules and let M=Z_j(A) be a positive right regular cosyzygy of projective dimension p=j+c>n, where c is the highest degree of the nonzero canonical localization. Take j≥n sufficiently large to ensure p>n. Form the scalar source T=(k,M;0,A), with f the scalar idempotent, and put E=Extᵖ_(right A)(M,A) as a left A-module. With i denoting inflation on either side,

    n′=pd(DT_T)=p+1,
    Ext^(p+1)_(right T)(DT,T) ≅ iE ⊗_k fT                 as T-bimodules.

The first assertion is the [scalar source formula](2026-12-04-220415-maximal-localization-degree-at-the-original-regular-dimension.md). For the second, the old right components of DT give an exact sequence of bimodules

    0 → i(DA) → DT → D(fT) ⊗_k S_f → 0,

where S_f is the new right simple. The old projectives are right T-projectives on inflation, so pd_T(iDA)=n. Precomposition gives an isomorphism on Ext in degree p+1 because p>n. Thus, as a bimodule, the top Ext is Ext^(p+1)_T(S_f,T)⊗ fT. The right projective cover of S_f has kernel iM. The old components of Extᵖ_T(iM,T) are Extᵖ_A(M,A); its new component is Extᵖ_A(M,M), computed by an inflated projective resolution. This last group is zero since M=Z_j and Extᵖ_A(M,Z_j)≅Ext^(p+j)_A(M,A)=0 by target dimension shifting. The remaining left module is iE, which proves the formula. The same calculation holds if M is any indecomposable summand of Z_j having projective dimension p, since Extᵖ(M,M) is still zero. For the whole Z_j the left module E is independent, up to isomorphism, of all sufficiently large j: the source long exact sequence for 0→Z_j→Iʲ→Z_(j+1)→0 shifts the degree by one, as pd Iʲ≤n.

In these algebras every left module of finite projective dimension has projective dimension at most n+1, including modules of arbitrary cardinality. Indeed the exact restriction to the old left fibres sends a projective to a projective or zero. For a left A-projective P, inflation has projective dimension at most one via

    0 → (M⊗_A P at f) → Te⊗_A P → iP → 0,

since the scalar left simple Tf is projective. Hence pd_T iX≤pd_A X+1 for any left module of finite projective dimension. For any left T-module its f-component is a projective submodule and its quotient is the inflation of the old component. The bound now follows from the [left big finitistic bound](2026-12-04-212923-big-and-little-finitistic-dimensions-on-the-finite-side.md) over A. Thus any failure yields gaps of unbounded size between the finite left regular dimension and the left big finitistic dimension. In addition all the right-projective top Ext modules just obtained have square zero under ordinary tensor product, since f acts trivially on iE.

Conversely for any algebra with finite left regular dimension m≥1, if its nonzero top regular Ext is projective on the right, its right regular dual is nonzero. At m≥2 the [highest-degree comparison](2026-12-04-220415-maximal-localization-degree-at-the-original-regular-dimension.md) certifies failure. This construction produces m≥3. Accordingly, over each fixed field GSC in all dimensions is equivalent to the absence, in finite left regular dimension at least three, of a nonzero top regular Ext projective on the right. The same statement holds with the displayed single-source bimodule form required.
