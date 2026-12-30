# A split evaluation for a nonprojective first injective syzygy

Date: 2026-12-04T20:31:42+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Over any field, take the radical-square-zero algebra on

    h → j → i → t,       j → s.

Let S_x denote the simple at x, with its side specified as needed. For right modules the projective P_j has radical S_i⊕S_s. The injective I_s is its quotient by S_i: I_s has top S_j and socle S_s. Thus U=ΩI_s=S_i is an indecomposable torsionless right module of projective dimension one; its first syzygy is S_t. Its stable endomorphism algebra is k. It is also a summand of Ω²S_h=S_i⊕S_s, the other summand being projective.

The left module U*=Hom_B(U,B) is the left simple at j. Indeed only P_j contains S_i in its right socle, via the arrow j→i. Dualizing again gives

    U** = S_i ⊕ S_s

on the right. The left simple at j occurs in the socle of the two left projectives at i and s, via the respective arrows out of j. Evaluation U→U** includes S_i into the first summand, as evaluation on the map U→P_j is nonzero there. It is split, and its cokernel is the nonzero simple projective S_s. In particular the left module U* is nonreflexive, and the cokernel of U*→U*** is the left projective B e_s. This example realizes a split bidual inclusion, a nonzero torsionless bidual cokernel, and a projective summand in that cokernel.

The high injective I_h=S_h has projective dimension three. The right simples have projective dimensions at most three, as their syzygies walk along the displayed arrows and all length-two paths vanish. This proves global dimension three and left regular dimension three. The other side has dimension three as well, either by reversing paths or by the finite global dimension argument. For completeness I_j=P_h, I_t=P_i and ΩI_i=S_s is projective. Consequently the full stable endomorphism algebra of the first right injective syzygies is even semisimple, with its two simple types S_j and S_i. The selected U is the one of projective dimension one. The left dual U*=S_j has a length-one left projective resolution with syzygy S_h and therefore Ext¹_{B-mod}(U*,B)≠0. When the left regular dimension is two, this Ext group vanishes. Indeed the regular dual of a finite right module is, up to projectives, a second left syzygy of its transpose, so its first left regular Ext is a third Ext into B. Thus the example distinguishes the [dimension-two splitting criterion](2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md) from a test on first injective syzygies with no bound on the left regular dimension.

For any B and finite U, being a stable summand of a second syzygy already makes U→U** split. To see this, the kernel in a projective presentation P₁→P₀→M is naturally (Tr M)* by the ordinary transpose presentation. A dual has a canonical split bidual inclusion, by the triangle identity for evaluation. Split evaluation is preserved by taking direct summands and stable isomorphisms, since projectives are reflexive. Thus the split inclusion itself only needs the second-syzygy occurrence. If U→U** splits with U nonprojective of projective dimension one, its split retraction also gives a direct summand

    Ext¹_{mod-B}(U,B) | Ext¹_{mod-B}(U**,B)

as left B-modules. The nonzero summand on the left has zero Hom into B: it is Tr U in a minimal length-one projective resolution, and the kernel of the original projective differential is zero. Hence the regular Ext module on the right cannot be torsionless. The example shows why a contradiction at dimension two must use an additional structural property of the finite left side.
