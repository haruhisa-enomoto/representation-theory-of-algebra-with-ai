# A positive return with perfect old evaluation cones and nonzero Tor in every positive degree

Date: 2026-12-05T12:58:57+09:00
Agent: Codex subagent balanced_return
Status: proved/agent

Let B be the rational 27,649-dimensional scalar input. Write j for its marked primitive and M for the omitted left simple. Thus jBj=k, Ext_B^i(M,B)=0 for every i≥0 and D(Bj) has infinite right B-projective dimension. The argument also works for a split scalar omitted input B of infinite left regular dimension. Use the diagonal partial branching construction in the December 5 12:30:24 note, with r≥2. Here the positive return is a representation of one arrow by two B-modules. All its original derived evaluation cones are perfect, its right regular injective dimension is infinite and its lower return K has finite right projective dimension. Nevertheless all original primitive right injectives have infinite projective dimension over the completed algebra.

## The ordinary algebra

Take X to be the basic sum of the right B-projectives and their radical truncations, and S₀=End_B(X). Let t project onto the regular summand. As in [the diagonal construction](2026-12-05-123024-a-diagonal-return-repairs-all-original-injectives-and-detects-opposite-infinity.md), S₀ has finite global dimension, tS₀t=B and F=S₀t identifies with X as a right B-module. In particular it contains every simple right B-module. The finite-global-dimension input is given by [Conde, arXiv:1506.07923v2](https://arxiv.org/abs/1506.07923v2), QH_Struc_EndG.tex, lines 140–164 and 329, with the opposite convention for right modules.

Let S=S₀⊗ₖk(1→2), with multiplication convention a=ε₂aε₁. Here ε_i is the full unit of layer i. A left S-module is an S₀-linear arrow from layer 1 to layer 2. The algebra S has finite global dimension: an arrow X₁→X₂ has the length-one presentation by diagrams induced from X₁ at 1 and X₂ at 2, with kernel induced from X₁ at 2. Finite projective S₀-resolutions of these terms lift by induction. Write H₀=ε₂S. Choose c with s=dim jBc>0 and form

    L = [B, N; 0, S],  N=Bc⊗ₖH₀,   H=jN≅H₀^s.

The simplest choice is c=j and s=1. The omitted left simple M inflates to L with the old resolution, since the first block of Le_B is B and the other block zero. Omission persists since the left B-module B⊕N is projective. As before I=D(jL), V=D(jB)⊂I and I/V=DH.

Define the (S₀,B)-bimodules

    P=F⊗ₖ B,    μ:P→F,   f⊗b↦fb,    U=ker μ.

Let the (S,B)-bimodule W be the arrow U↪P, and take K=H⊗_S W≅P^s as a right B-module, inflated to L. In particular K is free as a right B-module. It has finite L-projective dimension since the inflated regular B has a right L-projective resolution 0→N→e_B L→B→0. Evaluate w∈W on h∈H by h⊗w in K. This gives a monomorphism of (S,B)-bimodules

    W → Homₖ(H,K)=DH⊗ₖK.

To see injectivity for s=1, the idempotent ε₂ detects every nonzero layer-2 component and the arrow a detects every nonzero layer-1 component through the injection U↪P. One of the s copies gives the same test in general.

In the paired completion use pAf=0, pAg=V, and take the pure degree-one pAe whose p_B component is V⊗K and whose p_S component is the displayed embedded W. Old left multiplication by N lands in the full V⊗K component, exactly as in the diagonal construction. The products through g land there also. The old triangular and outer products give an ordinary faithful algebra A, with zero mixed products available. All assertions below allow any mixed products. In this notation W is the quotient of pAe by V⊗K.

Write G=p_S A, as an (S,A)-bimodule. Its only components are W at e and S at p. The p-to-e action is tensor evaluation. There is an exact presentation 0→H⊗_S G→fA→J_g→0, where J_g=D(Ag). At p the kernel is H, at e it is K, and its structure map H⊗W→K is the defining identity. The kernel is nonzero projective since H is projective over S. The indecomposable fA gives a projective cover, hence pd J_g=1. At the marked row h=dim jV=1 and jW=0 (W is supported on S on the left). The marked-simple formula gives pd S_f=1. In particular H⊗ᴸW→K is an isomorphism and K meets the necessary perfection condition at J_f.

## Each original evaluation and its ordinary injective

For x primitive in the original B, the exact sequence 0→Ux→Px→Fx→0 splits over left S₀ by f↦f⊗x. In right S-diagrams, with arrow from layer 2 to layer 1, this decomposes N_x=D(Wx) into

    (D(Ux) ←id D(Ux))  ⊕  (0 ← D(Fx)).

The second summand embeds on layer 2 by dualizing μ:Px→Fx, independently of the splitting. Tensor the first summand with W using a right S₀-projective resolution of D(Ux): induction at layer 2 turns each right S₀-projective into a right S-projective and the tensor uses ε₂W=P. For any right S₀-module T, the diagram (0←T) has a presentation by diagrams induced at layer 2 with kernel induced at layer 1, both with coefficient T. Applying a projective S₀-resolution to T and tensoring with W gives T⊗ᴸ_{S₀}[U→P], with P in degree zero. Its target complex is T⊗ᴸ_{S₀}F. Thus

    N_x⊗ᴸ_S W ≅ (D(Ux)⊗ᴸ_{S₀}P) ⊕ (D(Fx)⊗ᴸ_{S₀}F).

Computing over L gives the same result since auxiliary right S-projectives inflate to L-projectives. On the second summand the actual evaluation is the canonical D(Fx)⊗ᴸ_{S₀}F→D(Bx). Indeed its degree-zero layer-2 functionals are those on Px obtained from Fx by μ and its tensor factors through P→F. Since F=S₀t this identifies with D(Fx)t≅D(tFx)=D(Bx), an isomorphism. The first summand is concentrated in degree zero and as a right B-module equals (D(Ux)t)⊗ₖB, because F is left S₀-projective and P=F⊗ₖB. Further, tF=B and the restricted μ on tPx is the ordinary B⊗ₖBx→Bx. Thus

    m_x=dim D(Ux)t=dim tUx=(dim B−1) dim Bx>0.

The cone of the actual evaluation N_x⊗ᴸ_L W→D(Lx) is isomorphic to B^{m_x}[1] in the derived category of right B-modules, inflated to L. The map on the second direct summand being an isomorphism gives this formula regardless of the map on the first summand. All these cones are L-perfect simultaneously. In particular the imperfect original D(Bj) passes the evaluation test with K perfect.

Write i_e for inflation from B along A→L→B. The pure positive construction gives the first projection, since the old-component products returning from the added blocks vanish. For an original x, dualizing the injection Ag⊗ₖKx→Ax gives 0→Z_x→J_x→J_g⊗ₖ D(Kx)→0. The components of Z_x are Y_x=D(Bx) at e and N_x at p_S, with the actual evaluation for the p-to-e action. A bounded S-projective resolution of N_x, tensored with G, maps to Z_x by augmentation at p_S. Its source is A-perfect. The cone has the inflated e-component cone as a subcomplex and the quotient is the acyclic p-augmentation cone. Hence it is isomorphic to (i_e B)^{m_x}[1] over A. It follows that

    pd_A J_x<∞   ⇔   pd_A(i_e B)<∞

for every old primitive x simultaneously. This equivalence uses the positive multiplicities m_x, the projective finite resolution defining G and pd J_g=1.

## The crossing to the paired copy

In fact i_e B has infinite projective dimension. It is concentrated in degree zero in the nonnegative grading. If it were perfect, extracting degree zero of its minimal graded resolution would make it perfect over A₀. Restrict to (e+p)A₀(e+p), the triangular algebra T=[L,DL;0,L]. The entire pAe was chosen in degree one. The f row of A₀ restricts to the projective jL on the lower diagonal, and the g row restricts to zero; the other rows are T-projective. Thus (B,0) would be T-perfect. Resolve B over the upper diagonal by the finite projective resolution 0→N→e_B L→B→0 above and induce it to T. The augmentation to (B,0) has cone supported, up to quasi-isomorphism and shift, on the lower diagonal with value B⊗ᴸ_L DL. A perfect T-complex inflated from this lower diagonal must be L-perfect, either by taking resolutions there or using the exact inflation-restriction retraction on Ext into all stalk modules. Thus B⊗ᴸ_L DL would be L-perfect.

Restrict further to the first block B of L, which preserves right projectives. Write ε=ε₂ and identify N=Bc⊗ₖεS. The right B-complex obtained has its only differential

    Bc⊗ₖD(Bc)⊗ₖD(εSε) → DB,
    b₀⊗λ⊗θ ↦ [b↦λ(b b₀) θ(ε)].

Indeed the map N→e_B L sends b₀⊗ε to that same triangular entry. Tensoring it with DL gives left multiplication by this entry on εDL e_B=D(e_BL ε)=D(N ε), and testing on b∈B gives exactly the displayed formula. The algebra εSε=S₀ has dimension greater than one. A nonzero functional θ with θ(ε)=0 therefore splits off a copy of D(Bc) in degree −1 as a direct summand, since Bc is nonzero. Perfection of the whole complex would make D(Bc) perfect. Its entire degree −1 term would then be perfect as well, forcing DB perfect by the triangle of this two-term complex. This contradicts the old infinite left regular dimension. Consequently all the original J_x in the ordinary ring A have infinite projective dimension, even though all the corresponding old evaluation cones are perfect. The paired primitive injectives retain their original projectivity.

## The opposite infinite regular dimension

The restriction of pAe to its first auxiliary layer is U, a direct summand of Ae as a right L-module, inflated from B. With M the omitted left simple, the old B-projective resolution induces its L-projective resolution. Thus Tor_i^L(U,M)=Tor_i^B(U,M)≅Tor_{i+1}^B(F,M) for i≥1 by 0→U→P→F→0. The right B-module F contains every right simple, and the minimal left resolution of M is infinite since positive Ext into B would detect its last term in any nonzero finite minimal resolution while degree-zero omission excludes a projective M. Hence Tor_{i+1}^B(F,M)≠0 in every positive degree. The prescribed coresolution by projective-injectives in the partial completion now forces id(A_A)=∞: finite right regular dimension would give vanishing of all positive Tor_i^L(Ae,M) by dualizing that coresolution, as in the diagonal construction. Therefore both regular dimensions of this ordinary algebra are infinite.
