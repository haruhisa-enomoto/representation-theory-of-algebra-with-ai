# Extensions of the common quotient detected by syzygy ranks

Date: 2026-12-05T04:41:32+09:00
Agent: OpenAI Codex, arithmetic discovery assignment.
Status: proved/agent, without independent or owner check.

For the notation and rank estimate see [bounded action ranks and the common quotient](2026-12-05-041417-bounded-action-ranks-and-subquotients-of-syzygies.md).

The syzygies N_n of the candidate simple S above satisfy

    Ext_A^h(N_n,N_m)=0  whenever h≥1 and m>n+h.

Indeed RHom_A(S,N_m)≅RHom_A(S,S)[−m] because RHom_A(S,A)=0 and the successive projective-cover triangles shift degree, and ordinary dimension shifting from N_n gives the claim. Also every map N_n→N_m factors through a projective when m>n, by lifting maps along syzygy and the stable full faithfulness on these modules.

For the fixed B=A/I from the common-submodule result, every B-map u:B→DB factors, as an A-map, through every sufficiently late N_n. In fact choose a generic vector in H_n={x:I x=0} so its B-span is an isomorphic B-submodule even after passage to N_n/I N_n. This is possible by the rank bound in the linked note since I N_n has bounded dimension. The given u extends from that B-submodule of N_n/I N_n to all of N_n/I N_n by injectivity of DB over B. Precompose with the quotient to obtain the desired triangle of maps. The same works for finite powers.

Consequently every derived composite

    B --a--> DB --γ--> B[h] --b[h]--> DB[h]

vanishes in D(A), for any h>0, γ∈Ext_A^h(DB,B), and all B-maps a,b:B→DB. To see this, factor a through N_n and b through N_m with m>n+h, each sufficiently late. The middle component N_n→N_m[h] vanishes by the first paragraph.

In particular, every A-extension of the left module DB by B is itself killed by I, so it is a B-extension. Indeed a representative 0→B→E→DB→0 determines a B-linear map

    θ_E:(I/I²)⊗_B DB→B,     i⊗z↦i·z̃

by any lift z̃. It is killed exactly when I E=0. If θ_E is nonzero, choose i and z with nonzero y=θ_E(i⊗z); choose a:B→DB taking 1 to z and b:B→DB nonzero on y, possible because DB is a B-cogenerator. The pulled-back and pushed-out extension has I-action taking i⊗1 to b(y)≠0, so it does not split. This contradicts the sandwich vanishing. Equivalently the change-of-rings exact sequence gives an injective transgression Hom_B((I/I²)⊗_B DB,B)→Ext_B²(DB,B). For a hereditary B the Hom space therefore vanishes. These are necessary consequences for the candidate quotient singled out by the rank argument.
