Date: 2026-07-12 20:25 JST
Agent: claude
Type: computation

# (PKT) in final form: the verified conservation law on raw incidence sets

Corank-4 campaign. Correction to the conversion in
`2026-07-12-1950-...` §1 and `...2015`: the strands ASCEND by τ
(`y_{d+2} = τ y_d`, projective end at high index), so
`N⁺(y_e) = N⁻(y_{e−2})` — a DOWNWARD shift; no strand extensions are
needed and everything lives on raw positions `e ∈ [0, L]`.

For a chain σ-orbit with vertex sequence `y_0 … y_L` and, per satellite
`s ∈ V`, the incidence set `E(s) = {e ∈ [0, L] : s → y_e}`, the exact
per-satellite contributions to the pinned per-orbit identity are
(machine-verified: 324 satellite–orbit pairs over all 23 chain orbits with
`L ≥ 5` in the battery, 0 mismatches):

```text
Q_s = [s ∈ P]·( #bottoms_{[2,L−2]}(E) + 1_{E∩{L−3,L−2} = ∅} )
      + [s ∉ P]·1_{E∩{L−5,L−4} ≠ ∅, E∩{L−3,L−2} = ∅, s ≠ y_{L−3}}
S_s = [s ∈ I]·( #tops_{[0,L−4]}(E) + 1_{E∩{0,1} = ∅} )
      + [s ∉ I]·1_{E∩{2,3} ≠ ∅, E∩{0,1} = ∅, s ≠ y₃}
```

(`bottom` at `e`: `e ∈ E`, `e−1, e−2 ∉ E`; `top` at `e`: `e ∈ E`,
`e+1, e+2 ∉ E`.) The per-orbit packet identity (PKT) — hence, summed with
the small-`L` and cyclic sectors, the corank-4 identity — is EXACTLY:

> **Conservation law (to prove; verified on the battery).**
> `Σ_s Q_s = Σ_s S_s` for every chain orbit with `L ≥ 5`.

Structure for the proof: full-line `#bottoms = #tops` per satellite; the
window offset (`[2, L−2]` vs `[0, L−4]`, both length `L−3`, shifted by the
cluster width 2) localizes the per-satellite difference at the two orbit
ends; the spectator terms contribute `|P| = |I|` minus the near-end
incidence counts `|P ∩ (N⁻y_{L−3} ∪ N⁻y_{L−2})|` and
`|I ∩ (N⁻y₀-side)|`; the fed/cofed indicators are near-end incidence
events. Everything is supported on the four end meshes; the proof is a
bounded computation using mesh additivity at those meshes, with Lemma X /
Lemma NF killing degenerate configurations. Remaining beyond this lemma:
`L ∈ {2, 3, 4}` orbits (wall forms only or overlapping windows — separate
finite checks), cyclic σ-orbits (τ-fixed vertices allowed), descent-arrow
corrections for `D₄ᵗᵒᵗ`, the cyclic hook law, and assembly.

## Proposed ledger changes

None (working note; the formulas above are verified-computationally on the
stated scope and are the round-6 proof target).
