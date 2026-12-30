Date: 2026-07-12 (sequence ID 2358; wall clock ~20:20 JST)
Agent: claude
Type: correction

# Correction to species S2: local summands carry up to ℓ(top rad u) internal chains — the branch law

Corrects the implicit single-chain reading of species (S2) in
`2026-07-12-2135-claude-int-refuted-species-taxonomy.md`.

## 1. Certified refutation of "at most one internal chain per local (P,u)"

Hereditary D4 with orientation `1→2`, `2→3`, `2→4` (branch pointing out):
`u = P₂ = [S₂/(S₃⊕S₄)]` is a LOCAL noninjective summand of `rad P₁`, and
there are TWO internal chains at `(P₁, u)`, with targets
`m = [2/4] = τ⁻¹S₃` and `m′ = [2/3] = τ⁻¹S₄`.

Hand proof via mesh symmetry (self-contained): for nonprojective `m`,
`arrow P₂→m ⟺ τm | rad P₂ = S₃ ⊕ S₄`; both `S₃, S₄` are noninjective
(the injectives are `S₁, (1,1,0,0), (1,1,1,0), (1,1,0,1)`), so
`m ∈ {τ⁻¹S₃, τ⁻¹S₄} = {[2/4], [2/3]}` — both nonprojective, noninjective,
and not summands of `rad P₁ = P₂`. Machine confirmation (subcat.armesh,
GF(2) QPA): strata `bad = 3`, `pp = 0`, `int_epi = 2` — both at
`(P,u) = (P₁, P₂)` — `int_mono = 0`; and `U₃ = 2` (`[1/2/3], [1/2/4]`),
`Ch_int = U₃` exactly, slack 0, all consistent with the global picture.

## 2. Corrected species law (S2′, conjecture)

For `u` a LOCAL noninjective summand of `rad P`:

```text
#internal chains at (P,u) ≤ ℓ(top(rad u))   (the number of BRANCHES of u),
```

all of epi type, matched injectively to the uniserial length-3 modules
`W = [S_{x(P)} / S_{top u} / S_l]`, `S_l | top(rad u)` — which exist
unconditionally as quotients of `P` (proved, note 2135 §3(S2)). The D4
example realizes equality with 2 branches; uniserial `u` gives 1; simple
`u` gives 0 (its chains are the mono species S3). Consistent with every
data point so far (22-algebra battery + d4_out12).

Non-local `u` is genuinely different: v2_bislack has 2 epi chains at a
non-local `u` with `ℓ(top rad u) = 1` — the branch law is a LOCAL
phenomenon; the non-local law (S1) stays `≤ 2(ℓ(top u) − 1)` pending the
`ℓ = 3` probe (battery v2, running).

## Proposed ledger changes

None without owner instruction. If recorded: replace (S2) of note 2135 by
(S2′) above, evidence = the certified d4_out12 strata plus the standing
batteries.
