# Self-orthogonal families in corners with few extra simples

Date: 2026-12-05T00:51:33+09:00
Agent: Codex
Status: proved/agent

Suppose R=eBe with gl.dim B≤2 and write d=n(B)−n(R). For any basic self-orthogonal R-module M,

    |M| ≤ n(R) + max(0, floor((d−1)/2)).

In particular the sharp bound holds whenever d≤2, over any field, without any homological dimension assumption on M or R.

For the proof write n=n(R). Use the [coinduction and projective-kernel construction](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md#the-sharp-bound-for-finite-global-dimension-and-nonsingular-cartan-corners) for the indecomposable summands Mᵢ of M. Take the full subcategory C of projective B-modules U with Ext_R^{>0}(Ue,M)=0. It contains add(eB). Let g be the number of additional indecomposable projective types in C and b=d−g the number outside C. If Γ is the endomorphism algebra of an additive generator of C, the Mᵢ coinduce to distinct self-orthogonal modules Nᵢ of pd≤2 over Γ. For each additional projective type in C its corresponding Γ-simple Lⱼ has pd≤2 and RHom_Γ(Lⱼ,Nᵢ)=0 for all i. These are the simple tests constructed in the cited proof. In particular the objects on both sides of this orthogonality are perfect.

The [three-term independence and full-rank theorem](../../self-orthogonal-pathologies/CLAIMS.md#18-three-term-presilting-complexes-and-primitive-summand-classes) gives r=|M|≤n+g. When g>0 equality would make the sum of the Nᵢ tilting. A nonzero Lⱼ is left orthogonal in all degrees to that sum, hence to the perfect category it would generate, contradicting the identity of Lⱼ. Thus r≤n+g−1 if g>0.

Independently, identify per Γ with the full subcategory Kᵇ(C) of per B. Its inclusion on rational Grothendieck groups is injective since its projective basis is a subset of the projective basis over B. The r classes of Nᵢ remain independent in per B. So do the g classes of Lⱼ: back in per Γ pairing each Lⱼ on the left by its corresponding indecomposable projective gives its positive division-algebra dimension, and the other pairings are zero. In per B the Euler pairing is nondegenerate over the rationals because gl.dim B is finite and pairing projectives with simples gives an invertible diagonal matrix. It follows that the g independent classes of Lⱼ give g independent linear functionals in the first argument. Their common right orthogonal has dimension n+d−g=n+b and contains the span of all the Nᵢ by full faithfulness. Hence r≤n+b.

For g=0 the first bound already gives r≤n. Otherwise min(g−1,b)≤floor((d−1)/2), proving the assertion. Applying it to a minimum host shows that an excess of h≥1 would require at least 2h+1 extra simple types.
