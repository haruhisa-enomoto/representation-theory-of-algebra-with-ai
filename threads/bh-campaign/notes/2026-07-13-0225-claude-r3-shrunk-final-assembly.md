Date: 2026-07-13 (sequence ID 0225; wall clock 2026-07-12 ~21:45 JST)
Agent: claude
Type: proof

# R3 shrinks to local-u mono chains; the final assembly statement

## 1. R3 reduction (immediate from Theorem R2)

Theorem R2 (note 0210) bounds ALL internal chains at non-local `u` —
epi- and mono-type alike — by `2(ℓ(top u) − 1)`. Hence the mono species
needing separate booking is ONLY: mono chains at LOCAL `u`. For these:

- `u` simple: Ext-forcing (note 2135/2050, proved) gives a quiver arrow
  `a → l(u)` from a composition factor of the indecomposable cokernel
  `m/u`; with the arrow `x(P) → l(u)` this is an in-pair unless
  `a = x(P)`.
- `u` local nonsimple: the same induction gives `Ext¹(S_a, u) ≠ 0`,
  i.e. a nonzero non-projectively-factoring map `rad P_a → u` (PROVED);
  its conversion into a bookable quiver/in-pair slot is the open half.

**R3 (final open form).** Aggregate: #(mono chains at local `u`)
`≤ (in-pairs not consumed by Theorem PP) + (slack + outsur remainder in
the Δ₃ ledger)`. Corpus: tight at v2_bislack3 (2 ≤ 1 + 1), satisfied
everywhere else with room.

## 2. The final assembly statement (paper main-theorem shape)

> **Theorem (conditional).** Let `A` be basic representation-finite over
> an algebraically closed field with `v ≥ 3` simple modules. Assume
> Lemma L (both-epi at local summands forces injectivity; 17/17
> verified) and the R3 aggregate of §1. Then `a_3 ≥ a_{n−3}`.
>
> Unconditionally proved inputs: the Δ₃ identity; Theorems PP, MP, SDR,
> R2, PO; the W-existence and Ext-forcing lemmas; `outsur ≥ 0`;
> `Σ_{nonlocal u} 2(ℓ(top u)−1) ≤ 2·slack ≤ slack(v−1)` for `v ≥ 3`.

With BH2 (proved) this completes the extreme-level bottom-heaviness
picture except: Lemma L, the R3 aggregate, and the `v = 2` case (where
`Δ₃ ∈ {0, 1}` in all data; no theorem yet).

## Proposed ledger changes

None without owner instruction. If recorded: the R3 reduction (§1,
first paragraph) is `proved/agent` as a corollary of Theorem R2; the §2
conditional statement supersedes all earlier assembly formulations.
