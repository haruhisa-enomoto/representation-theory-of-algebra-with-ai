# Strict generator-dimension gaps at unbounded corner global dimension

Date: 2026-12-05T01:07:13+09:00
Agent: Codex
Status: proved/agent

For every r≥1 and every field k there is a finite-dimensional algebra R with

    r ≤ c.gldim R ≤ r+1,       gen.dim R = gl.dim R = r+2.

Thus strict separation occurs at unbounded corner global dimension. The [parameter-family lower bound](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md) sharpens the first inequality to c.gldim R=r+1, giving a difference of one throughout the family.

## Kernels and a generator

Let G be a finite generator over an algebra R, E=End_R(G), H=Hom_R(G,−). Suppose gl.dim E=d≥2. Every module in the smallest summand-closed additive subcategory containing the projectives and closed under ordinary kernels has pd_E H(X)≤d−2. Indeed the modules satisfying this inequality contain add R. For a map X→Y between two of them with kernel K, left exactness gives an exact sequence

    0 → H(K) → H(X) → H(Y) → Z → 0.

The long exact sequences for Ext and the bound pd Z≤d give pd H(K)≤d−2. Summands preserve the inequality. This uses the full Hom functor from a generator and applies to arbitrarily many iterations of taking kernels.

## Two source vertices

Start with an algebra C and add a source s with projective radical DC, the right injective cogenerator inflated from C. Add a source t with projective radical the simple S_s, so any path from t through s into C is zero. Call the resulting algebra R. Restriction to the old idempotent and inflation from C give an exact retraction on the inflated C-modules. Their projective and injective modules hereafter refer to C.

The inflated DC is a second syzygy of S_t. Hence all inflated injectives lie in the kernel closure above, and so does every inflated finite C-module, by injective copresentation. If C has global dimension r then gl.dim R≤r+2: the old projectives remain projective after inflation, pd S_s≤r+1, and pd S_t≤r+2.

There is a smaller corner bound. Start with a host A of C=eAe and attach a source w with projective radical (DC)⊗_C eA. Restriction of this radical to C is DC. Next attach a source s whose projective radical is the entire projective at w, then t with radical S_s. In this algebra B the first attachment raises global dimension by at most one, and the new simples at s,t have projective dimension one and two respectively. On retaining e,s,t and omitting w and the other complement of e, the radical at s restricts to DC, the radical at t is S_s and their product into C is zero. The corner is exactly R. In particular

    c.gldim C ≤ c.gldim R ≤ max(2, c.gldim C+1).

## The lower bound for every generator

Use C=H₀ to the r-th tensor power, where H₀ is the incidence algebra of the alternating four-cycle. Its global and corner dimensions both equal r. Over S=k[t₁,…,tᵣ] there is a finite free family L of C-modules with nonzero specialization of the degree-r Koszul class at every scalar tuple, over every extension field. This is the tensor product of the one-parameter four-cycle diagrams, and the top class is the external product of their nonsplit self-extensions. [Family and nonvanishing](2026-12-05-001113-incidence-algebras-and-subspace-flags.md)

Fix a generator G over R whose endomorphism algebra E has finite global dimension d. We have d≥2 because the simple at t has a nonzero second syzygy. More explicitly, if E were hereditary then its corner R would be hereditary, contrary to this minimal simple resolution. Inflate L to R, and take the family Hom_R(G,L) of right E-modules. After inverting one nonzero polynomial this family is free over S and specializes to Hom_R(G,L(a)) under arbitrary scalar base change there. Indeed a finite projective presentation of G realizes the Hom space as a matrix kernel; localize so that the kernel, image and cokernel are free. The generic base change statement follows. The Koszul extension at any tuple a in this open set maps, by tensoring with this flat family, to an r-extension of H(L(a)) by itself over E. Evaluation on the old projectives recovers the ordinary C-extension. For this evaluation one may replace G by G⊕R without changing the Morita type of E, and use the old C-idempotent inside the regular summand. Nonvanishing over C therefore implies nonvanishing over E.

Over an infinite k choose a k-point in the open set. Over a finite k choose a tuple over a finite separable extension K; base change gives gl.dim E_K≤d since an E_K-module is a summand of its restriction followed by induction. The kernel-closure argument applies to G_K as well, and the construction with DC commutes with the field extension. In both cases the fiber lies in the inflated module category, so its Hom module has projective dimension at most d−2 by the kernel bound (or the stronger bound over E_K). The nonzero r-extension forces d≥r+2. Taking the regular generator for the reverse inequality proves the assertion.
