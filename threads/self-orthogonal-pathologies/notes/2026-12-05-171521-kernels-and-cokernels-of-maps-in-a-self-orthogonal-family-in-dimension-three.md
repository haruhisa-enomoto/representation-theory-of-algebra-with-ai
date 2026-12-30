# Kernels and cokernels of maps in a self-orthogonal additive category

Date: 2026-12-05T17:15:21+09:00
Agent: Codex (dimension_three_proof, constructing agent)
Status: proved/agent, without independent audit or owner check

Let gl.dim A≤3 and let T be self-orthogonal. Take maps f,g in add T and let K_f, D_f and K_g, D_g be their kernels and cokernels. The exact sequences from these maps determine classes ξ_f∈Ext²(D_f,K_f) and ξ_g∈Ext²(D_g,K_g). Then

    Ext²(K_f,D_g)=Ext³(K_f,D_g)=0,
    Ext¹(K_f,D_g) ≅ Ext³(K_f,K_g) ⊕ Ext³(D_f,D_g),
    Hom(K_f,D_g) ↠ Ext²(K_f,K_g) ⊕ Ext²(D_f,D_g).

The last two maps are, up to signs, composition on both sides with the two extension classes. There is no injectivity assertion in the last line.

Write P_f and P_g for the respective complexes of length two in degrees −1,0. Their derived Hom is computed by the two-term ordinary Hom complex because every pair of terms has zero positive Ext. In particular Hom_D(P_f,P_g[j])=0 for j≥2. In the standard finite hyper-Ext spectral sequence the rows q=−1,0,1 have entries Ext^p(D_f,K_g), Ext^p(K_f,K_g)⊕Ext^p(D_f,D_g), and Ext^p(K_f,D_g) respectively, and columns p are 0 through 3. The differential d₂ from the top row to the middle row is the signed pair of Yoneda compositions; this follows directly by taking the two truncation triangles, whose connecting morphisms are ξ_f and ξ_g. The terms (2,1),(3,1) have no incoming or outgoing differentials, hence vanish. From (1,1) to (3,0) only d₂ acts, with neither another possible outgoing map from its source nor another incoming map to its target; neither term survives, proving the isomorphism. The term (2,0) has only the incoming d₂ from (0,1) and does not survive, proving the surjection.

For a same-vector pair of distinct mutually self-orthogonal scalar bricks U,V, take any nonzero f:U→V. Equal ordinary classes and the Euler form give dim Hom(U,V)=dim Hom(V,U)=1. Both composites in a nonisomorphism cycle vanish. It follows from the two-term Hom complex that P_f is a scalar presilting complex of class zero, with one-dimensional Hom⁻¹. Its two nonzero cohomologies K,D have the same positive ordinary vector, smaller than that of U, and Hom(D,K)=k: the last assertion follows also by factoring the unique map V→U through D and K. For this P_f in global dimension three one has additionally

    Ext¹(D,K)=0,          dim Ext²(D,K)=dim End(K)+dim End(D)−1.

Indeed (1,−1) survives unaffected into total degree zero, where the identity already contributes a line in (0,0). Thus it is zero. The d₂ from (0,0) to (2,−1) has one-dimensional kernel (the diagonal identity survives, and no other components can contribute further in total degree zero). The target has total degree one, receives no other differential, and has no outgoing differential, hence d₂ is onto. These statements reduce equal-vector candidates to a pair of smaller modules with an explicit two-sided composition requirement. They do not establish hereditary or self-orthogonal behavior for this smaller pair.
