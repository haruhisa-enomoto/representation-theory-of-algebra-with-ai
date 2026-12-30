Date: 2026-07-12 20:50 JST
Agent: claude
Type: proof

# The PP-law is a theorem; BH at level 3 reduces to one localized conjecture (INT), proved conditional for v ≥ 3

Conventions of `2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`
and the transport bijection + strata of
`2026-07-12-2000-claude-chain-transport-bijection.md`:
`Ch − B = Ch_pp + Ch_int`, `Ch_pp` = triples `(P,u,m)` with `m` projective
`≠ P`, `Ch_int` = triples with `m` nonprojective. Battery stratum data:
`results/bh-campaign/chain_strata_v1.md` / `data/bh-campaign/chain_strata_v1.json`.

## 1. Theorem PP

> **Theorem PP.** For every basic rep-finite `A` over an algebraically
> closed field:
>
> ```text
> Ch_pp ≤ Σ_y C(d_y,2) + Σ_x C(in_x,2).
> ```

Proof. For noninjective `u` let `Pr(u) = {projective Q : u | rad Q}`,
`r_u = |Pr(u)|`. Since out-neighbours of a noninjective `u` are the middle
summands of the AR sequence starting at `u`, mesh gives
`r_u = d_{τ⁻¹u}`, so `Σ_u C(r_u,2) = Σ_y C(d_y,2)`.

`Ch_pp = Σ_u #{ordered pairs (P,m) ∈ Pr(u)², P ≠ m, m noninjective,
m ∤ rad P}`. Fix `u` and an unordered pair `{Q,Q′} ⊆ Pr(u)`; it
contributes at most 2 ordered pairs. Charge the first counted orientation
(any fixed tie-break) to the slot `(u, {Q,Q′})` — these number
`Σ_u C(r_u,2)`. If BOTH orientations are counted, charge the second to the
quiver in-pair

```text
ι(u, {Q,Q′}) := { x(Q) → ℓ_u ,  x(Q′) → ℓ_u },
```

where `ℓ_u` is a fixed chosen vertex with `S_{ℓ_u} | top u`. These are
genuine, distinct quiver arrows: `u | rad Q` gives
`S_{ℓ_u} | top(u) | rad Q/rad² Q`, i.e. an arrow `x(Q) → ℓ_u`, and
similarly for `Q′`; the sources differ (`A` basic). So `ι(u,{Q,Q′})` is an
unordered pair of distinct arrows into `ℓ_u`, one of the
`Σ_x C(in_x,2)` in-pairs.

`ι` is injective on its domain: if `ι(u,{Q,Q′}) = ι(u′,{Q″,Q‴})` then the
source-vertex pairs agree, so `{Q,Q′} = {Q″,Q‴}` (basic), and if `u ≠ u′`
then `u, u′ | rad Q` are distinct summands with `S_ℓ` in both tops
(`ℓ = ℓ_u = ℓ_{u′}`), giving two arrows `x(Q) → ℓ` in
`rad Q/rad² Q` — a double arrow, impossible for rep-finite `A`. Hence
`u = u′` and the pairs coincide. Summing the two charge types gives the
bound. ∎

Battery: equality in Theorem PP on 15/16 algebras; the exception is
crossing, where `dyp = 0` (no two projectives share a radical summand) and
its single in-pair is unactivated — this **is** crossing's `Δ₃ = 1`
(see §4).

## 2. The one remaining conjecture

> **Conjecture INT.** For every basic rep-finite `A` over an algebraically
> closed field:
>
> ```text
> Ch_int ≤ U_3 + 2·(|Q_1| − a(A)).
> ```

Evidence (16/16, `data/bh-campaign/chain_strata_v1.json`):
`Ch_int = U_3` EXACTLY on all thirteen level-2-tight algebras; on the three
slack algebras the excess is 2, 2, 1 ≤ 2·1, tight twice. Structural
refinement observed: all excess internal chains localize at the
slack-carrying pair `(P,u)` (`u` the non-local radical summand), with
exactly 2 targets each; per-pair, the battery is consistent with
`#internal chains at (P,u) ≤ ℓ(top u)` (local summands carry at most one).
The `Ch_int = U_3` half says: over algebras all of whose radical summands
are local and non-injective, internal escaping arrows are counted exactly
by uniserial length-3 modules — a clean bijection target (the exact map is
NOT the naive layer formula `[top P/top u/soc u]`; both `(P,u,m) ↦ W`
candidates tried fail on one of A4_line/kx4, so the correct correspondence
is still to be found).

## 3. Assembly: conditional level-3 theorem

> **Theorem (assembly; conditional on Conjecture INT).** For every basic
> rep-finite `A` over an algebraically closed field with `v ≥ 3` simples,
> `a_3 ≥ a_{n−3}`. Unconditionally:
> - if `|Q_1| = a(A)` (no level-2 slack), then `a_3 ≥ a_{n−3}` follows
>   from Theorem PP and the `Ch_int ≤ U_3` half of INT alone, for EVERY
>   `v`;
> - if `v = 1`, then `R_A = 1 + q + … + q^n` (§5), so BH holds outright at
>   all levels.

Proof. By the exact difference identity (1910 note §4, machine-verified
16/16),
`Δ₃ = (|Q_1|−a(A))(v−1) + outsur + [dyp + inp + U_3 − Ch_pp − Ch_int]`
with `outsur = ΣC(out,2) − ΣC(d(P),2) ≥ 0` (termwise, Lemma 1). Theorem PP
bounds `Ch_pp`, Conjecture INT bounds `Ch_int`, leaving
`Δ₃ ≥ (|Q_1|−a(A))(v−3) + outsur ≥ 0` for `v ≥ 3`. The slack-0 case needs
no `(v−3)` term. ∎

Residual case after INT: `v = 2` with level-2 slack ≥ 1.

## 4. Crossing case study (level-3 palindromy failure explained)

For the crossing algebra (5-vertex acyclic gentle, two composing flows
through one vertex; known non-palindromic):
`Δ₃ = 1 = inp − Ch_pp`. Its two internal chains are exactly matched by its
two uniserial-3 modules and its `B` matches; the asymmetry is that the
in-pair at the crossing vertex exists (two arrows in) while NO two
projectives share a radical summand (`dyp = 0`), so the pp-stratum cannot
activate it. In transport terms: the closed 3-set
`{two-peak module, S, S′}` at the crossing vertex has no corank-3 partner.
First structural account of a level-3 palindromy failure; worth revisiting
for the row 28 characterization.

## 5. The v = 1 case

A basic rep-finite local algebra over `k̄` has quiver one vertex with at
most one loop (two loops force rep-infinite), so `A ≅ k[x]/(x^t)`. Its
indecomposables form the uniserial chain `M_i = k[x]/(x^i)`, `1 ≤ i ≤ t`,
and `Fac(M_i) ⊇ M_j ⟺ j ≤ i`, so the quotient-closed subcategories are
exactly the down-sets of a chain: one of each size,
`R_A = 1 + q + … + q^n`, palindromic; BH holds with equality at every
level. ∎

## 6. Next steps

1. Prove Conjecture INT. Suggested split: (INT-tight) over slack-0
   algebras, a bijection `Ch_int ↔ U_3` — find the correct
   chain-to-uniserial correspondence; (INT-excess) each non-local or
   injective radical summand slot funds at most 2 extra internal chains.
2. Widen the test scope beyond the 16-algebra battery (needs mesh
   extraction for new algebras — locate/reuse the generator that built
   `ladder_law_full_verification_v1.json`); priority families: sink/source
   stars (shared radical summands with r_u ≥ 3), Nakayama with injective
   radical summands, v = 2 slack algebras (the residual case).
3. Then: strongly-Sperner (mandate P2) or palindromy row 28 via the §4
   mechanism, owner's choice.

## Proposed ledger changes

None without owner instruction. If recorded:

1. Theorem PP (§1) and the v = 1 chain law (§5) as `proved/agent`.
2. Conjecture INT (§2) as the open reduction target for BH level 3,
   evidence `verified-computationally` (16-algebra battery, strata data);
   sharp (†) of the 1910 note superseded by this stratified form.
3. The conditional assembly (§3) recorded as the program's standing
   architecture: INT ⟹ BH level 3 for `v ≥ 3` (residual: `v = 2` with
   slack).
4. Crossing case study (§4) cross-referenced at row 28.
