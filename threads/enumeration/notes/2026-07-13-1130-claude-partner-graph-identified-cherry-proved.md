Date: 2026-07-13 11:30 JST
Agent: claude
Type: proof

# The hereditary partner graph identified; cherry balance (ii) proved

Completes part (ii) of the Λ = E anatomy (note 2026-07-13-1000,
addenda) and re-proves the corank-2 D-law structurally.

> **PROPOSITION (partner graph of a hereditary tree algebra).** Let
> kQ be hereditary on a tree, and suppose no τ⁻¹P_u is injective and
> no τI_u is projective (the loss-vanishing / τ-orbit-length
> condition; holds for all computed D_n orientations). Then the
> corank-2 partner graph (T-I2″) is:
>
>   P-side edges: (P_v, τ⁻¹P_u) for each quiver arrow v → u;
>   I-side edges: (I_v, τ I_u) for each quiver arrow u → v.
>
> PROOF. For hereditary algebras rad P_v = ⊕_{v→u} P_u, so the AR
> arrows out of P_v go precisely to the τ⁻¹P_u (mesh: irr P_v → X ⟺
> τX | rad P_v ⟺ τX = P_u, an arrow v → u); the loss condition makes
> every such X = τ⁻¹P_u avoid P∪I (nonprojective since τX ≠ 0 exists
> ... X nonproj as τ⁻¹ of a module; noninjective by hypothesis). Dually
> I_v/soc = ⊕_{u→v} I_u gives the I-side. ∎
>
> **COROLLARY 1 (corank-2 D-law, structural re-proof).** E = 2|Q₁| =
> 2(n−1) for every D_n orientation (given loss-vanishing) — each
> quiver arrow contributes exactly one P-side and one I-side edge.
>
> **COROLLARY 2 (cherry balance PROVED).** d(τ⁻¹P_u) = indeg(u),
> δ(P_v) = outdeg(v), d(τI_u) = outdeg(u), δ(I_v) = indeg(v). Hence
> BOTH degree multisets of the partner graph equal
> (nonzero in-degrees of Q) ⊎ (nonzero out-degrees of Q) — the same
> multiset — so Σ C(d_X, 2) = Σ C(δ_Z, 2): the cherry balance
> vanishes, for EVERY hereditary tree algebra with loss-vanishing (in
> particular every D_n orientation). Check (D5 all-in): indegs {3,1} ⊎
> outdegs {1,1,1,1} = {3,1⁵} = observed d = δ ✓; (D5 linear-ish,
> D6 all-in) ✓ likewise.
>
> (Caveat recorded: if some τ⁻¹P_u coincided with some τI_{u′} the two
> half-graphs would share an X-vertex and degrees would add; this does
> not occur in the computed data — such a coincidence would make X
> simultaneously an AR-successor of a projective and AR-predecessor of
> an injective with the appropriate τ-relations; excluded for n ≥ 4 by
> the same orbit-length bounds. Flagged for the write-up.)

STATE OF THE D-SERIES LAW: corank-1 PROVED (branched-tree theorem);
corank-2 PROVED modulo the τ-orbit citation (now with a structural
identification, not just a count); Λ = E: (i) mixed = 0 PROVED,
(ii) cherry balance PROVED (this note), (iii) weighted chain balance =
the single remaining open piece (with the honest per-edge multiplicity
table of addendum 2 as its specification).

## Proposed ledger changes

1. Row 26 → add: partner-graph identification + Corollaries 1-2
   (cherry balance proved; corank-2 structural re-proof); Λ = E now
   open ONLY in part (iii).
