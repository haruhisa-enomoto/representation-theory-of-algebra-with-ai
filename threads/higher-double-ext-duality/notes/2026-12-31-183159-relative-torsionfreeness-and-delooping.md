Date: 2026-12-31T18:31:59+09:00
Agent: Codex (lead, constructing argument)
Status: proved/agent. No independent audit, owner check or priority claim.

# Relative torsionfreeness and an ordinary delooping bound

## Statement

Let `_Λ U_Γ` be a faithfully balanced selforthogonal bimodule over Artin
algebras, finite on both sides. Use finite left Λ-modules and right
Γ-modules. Write * for Hom into U on either side and E_j, E′_j for
Ext into U on the Λ and Γ sides respectively. Grade always refers to U.
Let M be a left module of grade ≥ n ≥ 1, N = E_n M, and Z = Ωⁿ M, using
ordinary projectives. Define C₀ = Z and let C_{i+1} be the cokernel of
a left add U approximation of C_i constructed below. Write e_X : X → X**
for ordinary U-evaluation. Then there is an exact sequence

    0 → E′_{n−1} N → ker e_{C_n} → M ─σ_n(M)→ E′_n N → coker e_{C_n} → 0.    (1)

In particular if M embeds in E′_n V for a right Γ-module V of grade ≥ n,
then C_n is U-torsionless (embeds in a finite sum of U) iff E′_{n−1}N = 0.
No grade hypothesis on E′_n V is necessary.

If also grade N ≥ n, there is a U-dual-exact sequence

    0 → Ωⁿ M → U₀ → U₁ → ⋯ → U_n → C_{n+1} → 0,                (2)

where each U_i belongs to add U. If pd_Λ U = p < ∞, it follows that

    Ω^{n+p} M ≅ Ω^{n+p+1} C_{n+1}     modulo projectives,
    dell_Λ M ≤ n+p.

For an n-Gorenstein bimodule these conclusions apply to every nonzero
submodule M of the first degree-n Ext of a right Γ-module of grade n.
Here the grade lower bounds are exactly the two strong-grade conditions in
[the relative purity argument](2026-08-07-091115-relative-gorenstein-bimodule-purity.md).
The argument reverses sides.

## Proof of the relative sequence

Use a projective resolution P of M and set

    X = coker(P_{n−1}* → P_n*),     Y = im(P_n* → P_{n+1}*),
    T = coker(P_n* → P_{n+1}*).

Grade gives a resolution 0 → P₀* → ⋯ → P_n* → X → 0 by add U terms.
These terms are acyclic for the opposite dual by selforthogonality and
bidualize to P_i by balance. Thus E′_n X = M and E′_i X = 0 for all other
positive i. Restriction X* → N* is zero. A functional on X is represented
by an element in ker(P_n → P_{n−1}) = im(P_{n+1} → P_n) by the same
biduality, so it annihilates the degree-n cocycles.

Apply the opposite dual to 0 → N → X → Y → 0. The restriction observation
handles n = 1. Dimension shifting along 0 → Y → P_{n+1}* → T → 0 gives

    0 → E′_{n−1}N → E′_{n+1}T → M → E′_n N → E′_{n+2}T → 0.     (3)

The middle map is the relative σ_n(M). Indeed it is restriction along
N → X after identifying M = E′_n X. Truncating the dual resolution at
P_n* and including the cocycles realizes the bottom map N[−n] → DM.
Dualizing this description gives the stated restriction, just as in the
regular case ([paper-conjecture-resolutions:2](../../paper-conjecture-resolutions/CLAIMS.md)).
Only biduality on projectives and acyclicity of their duals were used.

The sequence 0 → Z* → P_n* → P_{n+1}* → T → 0 gives

    ker e_Z = E′₁ T,    coker e_Z = E′₂ T,
    E′_j Z* = E′_{j+2} T  (j ≥ 1).

For the first two equalities, split the sequence at Y and dualize. The
cokernel of P_{n+1} → Y* is E′₁ T. The injection Y* → P_n identifies this
cokernel with the kernel of Z → Z**, whose cokernel is E′₁ Y = E′₂ T.

Choose a finite projective surjection Q_i → C_i* over Γ at each step.
The transpose C_i → U_i = Q_i* is a left add U approximation by balance
and the lifting property of projectives. Its kernel is ker e_{C_i}. In
particular e_{C_i} is monic precisely when C_i embeds in add U. Dualizing
the cokernel definition gives

    0 → C_{i+1}* → Q_i → C_i* → 0.

Dualize again. Comparison with the cokernel definition gives

    ker e_{C_{i+1}} ≅ coker e_{C_i},
    coker e_{C_{i+1}} ≅ E′₁ C_i* ≅ E′_{i+1} Z*.

Indeed C_i → Q_i* factors through the inclusion C_i** → Q_i*, and
Q_i* → C_{i+1}** is evaluation after passage to the cokernel. Induction
identifies ker e_{C_i} and coker e_{C_i} with E′_{i+1}T and E′_{i+2}T,
respectively, for i ≥ 0. This proves (1) using (3). This construction is
the relative version of the higher Auslander–Bridger calculation in
Gélinas, arXiv:2004.04828v1, `depth.tex`, lines 1034–1092, which credits
Hoshino–Nishida for the earlier ordinary result.

## Delooping

For an embedded M as in the statement, the transposition formula of
[Claim 1](../CLAIMS.md) on the opposite side makes σ_n(M) injective.
This gives the criterion for C_n. For 0 ≤ i < n the earlier kernels vanish
when grade N ≥ n. Indeed E′₁ T = 0 since Z embeds into a projective and a
projective embeds in add U by balance (or by faithfulness and finite length).
For 1 ≤ i < n, E′_{i+1}T = E′_i Y ≅ E′_{i−1} N follows from the same two
short exact sequences and the vanishing of restriction X* → N*. Hence
all n+1 approximations from C₀ through C_n are monic. Their short exact
sequences stay exact under * by the approximation property, proving (2).

For each 0 → C_i → U_i → C_{i+1} → 0, take a horseshoe projective
resolution. At step p its middle syzygy is projective since pd U_i ≤ p.
Thus Ωᵖ C_i and Ω^{p+1} C_{i+1} are stably isomorphic by Schanuel's lemma.
Successive application of syzygies and composition give the displayed
stable isomorphism, which implies the ordinary delooping bound by
definition. This last step needs finite projective dimension only on the
side of M. The adjacent criterion by itself makes no claim of exactness
at earlier approximations.

## Canonical implications

This supplies the relative torsionfreeness interpretation and the
ordinary delooping consequence under the stated projective dimension
hypothesis. It is a separate relative result outside the ordinary manuscript.
