# Projectivity on the old base forces a recurring regular summand

Date: 2026-12-01T21:45:26+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are pending.

Take the [33-dimensional symmetric algebra over ℚ and its base with one added sink](2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md). Write E=End_S(M) for the old Auslander–Dlab–Ringel algebra, f for the summand S of M, p for the full projective vertex at which the sink g is attached, and q for the other primitive vertex of S. The right regular dimension of the full zero-product algebra is infinite for every coefficient V. We show that the left regular dimension is infinite whenever the restriction V_old to (S,E)-bimodules is projective as a bimodule. The action along p→g can be any admissible S-linear map, including maps with nonprojective image.

Write F(Y)=Y⊗ᴸ_B D(fB), Z=F(V), and K=cone(DV⊗_S Z→F(DB)). We first give an observation about an arbitrary V projective on the left over S. Suppose the **bimodule** Z has a direct summand S j ⊗ₖ N, with j a primitive idempotent of S and N a right S-module having dim Nj≥2. Then K⊗_S Zⁿ cannot vanish for all large n. Indeed, along the same summand repeated n times, K⊗_S Zⁿ has a summand

    K j ⊗ₖ (N j)^(⊗ₖ(n−1)) ⊗ₖ N.

If K j were zero, one would have (DV⊗_S Z)j≅F(DB)j as left B-complexes. The dual of the right side is the indecomposable ν_B⁻¹(jB). The left side has dim Nj copies of (DV)j as a direct summand. This module is nonzero: jV=0 would imply jZ=0, contrary to j(S j)⊗ₖ N≠0. Thus K j cannot vanish, and the displayed summand persists. This argument uses the actual summand of Z, independently of how V decomposes.

Projectivity over S⊗ₖ Eᵒᵖ gives a decomposition of V_old into S j⊗ₖ e_b E indexed by primitive vertices j,b, with repetitions. This follows from split basicness of both algebras. For a summand with b≠p its map to the new sink is zero: the sink column is the simple left E-module at p and e_b E⊗_E L_p^{left}=0. The summand therefore extends by zero at the sink as an actual bimodule summand of V. Its contribution to Z is

    S j ⊗ₖ (e_b E f) ≅ S j ⊗ₖ M_b,

where M_b is the ADR summand of M indexed by b. This follows either by induction from E or by the three-term formula in the preceding note. For every nonsimple M_b the dimension of M_b at **each** vertex of S is at least two. Indeed each proper nonsimple truncation retains the entire first radical layer: the projective top at vertex 1 has one loop and seven outgoing arrows, and the projective top at vertex 2 has two loops and seven outgoing arrows. Full projectives retain that layer as well. Thus any such b≠p produces the recurring summand above.

Only the terms with b=p and those indexed by the two simple modules could remain if the left regular dimension were finite. Consider the old vertex b_q indexing the simple T_q. The fiber of pE there is Hom_S(T_q,P_p)=0, since soc P_p=T_p. Of the two simple-indexed old projectives, only the one for T_q has a nonzero fiber there. Its radical has zero component there: the endomorphism ring of T_q is the field. Hence every old radical action into V e_{b_q} vanishes. The projection F(I_{b_q})→T_q from the preceding note survives in the singular category and kills the evaluation through the socle of I_{b_q}. This contradicts the necessary regular-row isomorphism.

Equivalently, for a left S-projective V with a finite left regular dimension, V_old/(rad S)V_old must be nonprojective as a module over (S/rad S)⊗ Eᵒᵖ. Indeed a projective such quotient lifts to a projective S⊗ Eᵒᵖ-module P by lifting the primitive projective summands. Projectivity of P lifts the chosen isomorphism of reductions to a map P→V_old, surjective by nilpotence of rad S. The surjection splits as a left S-map. Its kernel therefore has zero reduction and is zero by nilpotence, giving bimodule projectivity.

## One coupled coefficient

Choose p at the short corner R=ℚ[t]/(t³). Take V_old=S p⊗ₖ E with its ordinary right E-action, and Vg=S p. On the arrow c:p→g define

    (s⊗w)c=(s t)·π(w),     w∈E p,

where π:E p→ℚ is projection onto its simple top. All preceding radical arrows act by zero on this composite, as required. The left action on V is projective. The image of c is S p t, a two-dimensional left S-module: it is spanned by t,t² while arrows entering p annihilate t. Neither indecomposable projective left S-module is this small. This V cannot be a sum of exterior products of projective S-modules and ordinary B-modules, since the image of any arrow on such a sum would be left S-projective. The old E-regular action is nonzero into all seven required ADR vertices (each has a nonzero radical map from its corresponding summand to another summand). Nevertheless the copy of qE in the regular module contributes S p⊗ₖ P_q to Z. Since dim P_q p=7, the obstruction above gives a nonzero summand of K⊗_S Zⁿ for every n≥1.

## Canonical implications

The 33-dimensional corner has a projective-left, non-exterior coefficient with all seven required old actions and a persistent regular obstruction. Arbitrary changes of the sink action on an old bimodule projective over S⊗ Eᵒᵖ still give two infinite regular dimensions. Any viable coefficient needs nonprojectivity already in the old E-module obtained on reducing the left action modulo rad S.
