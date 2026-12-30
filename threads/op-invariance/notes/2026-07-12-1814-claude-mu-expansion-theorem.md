Date: 2026-07-12 18:14 JST
Agent: claude
Type: proof

# Theorem M: the μ-expansion of the closure profile — graded OP is ONE polynomial identity in lethal-configuration statistics

Claude corank-4 campaign. This note supersedes the family-by-family assembly
plan of `2026-07-12-1809-claude-j1-acyclic-typology.md` §4: the J2/F-A/F-CHAIN
satellites, the spectator conditions, and the strata all UNIFY into a single
inclusion–exclusion expansion, verified exactly on the battery. The campaign
target (and in fact every corank at once) reduces to one reversal identity
between weighted configuration enumerators.

Setting: finite translation quiver `Γ` (AR quiver of a rep-finite algebra for
the module-theoretic reading), vertex set `V`, `n = |V|`. For `D ⊆ V` and
`w ∈ D`, "`w` dead in `D`" = the factor-ladder of `w` (Theorem L,
`2026-07-12-1725-claude-ladder-reading-answers.md`) never reaches `D ∩ P`;
`Dead(D)` = the set of dead members; `D` covered ⟺ `Dead(D) = ∅` ⟺ (for AR
quivers) `ind A ∖ D` is quotient-closed. `N_k = #{covered k-sets}`, so
`R_Q(A;q) = Σ_k N_{n−k} q^{n−k}` — the `N_k` ARE the profile coefficients.

## 1. Theorem M (μ-expansion)

For `C ⊆ V` let `zone(C) = C ∪ N⁻(C)` and, for `t ∈ Dead(C)`,
`cone_C(t)` = the ancestors of `t` inside `C` (including `t`). Define

```text
μ(C) = Σ (−1)^{|T|}  over nonempty T ⊆ Dead(C) with ∪_{t∈T} cone_C(t) = C.
```

> **THEOREM M.** For every finite translation quiver and every `k`:
>
> ```text
> N_k = C(n,k) + Σ_{C ⊆ V, μ(C) ≠ 0} μ(C) · C(n − |zone(C)|, k − |C|).
> ```

Proof. For any `D`, `[Dead(D) = ∅] = Σ_{T ⊆ Dead(D)} (−1)^{|T|}` (binomial
theorem). Sum over all `k`-sets `D` and exchange: the `T = ∅` term gives
`C(n,k)`. For `T ≠ ∅` write `C := ∪_{t∈T} cone_D(t)`. Then:

1. `C` is ancestor-closed in `D`, hence no member of `F := D ∖ C` has an
   arrow into `C`: `F ∩ N⁻(C) = ∅`, i.e. `F ⊆ V ∖ zone(C)`, and `F` is
   otherwise arbitrary.
2. By cone-locality (Lemma C1 of
   `2026-07-12-1757-claude-kill-structure-and-j2-theorem.md`; the ladders of
   cone members are computed identically in `C` and in `D`), each `t ∈ T` is
   dead in `D` iff dead in `C`, and `cone_D(t) = cone_C(t)`.
3. Conversely, any pair (`C` with `T ⊆ Dead(C)`, `∪cone_C(t) = C`;
   `F ⊆ V∖zone(C)`) yields `D = C ⊔ F` with `T` all-dead and cone-closure
   `C` — and `C` is determined by `(T, D)`, making the correspondence
   bijective.

Hence `Σ_{D} Σ_{∅≠T ⊆ Dead(D)} (−1)^{|T|} = Σ_C [Σ_T (−1)^{|T|}] ·
C(n − |zone(C)|, k − |C|)` with the inner sum equal to `μ(C)`. ∎

Call `C` with `μ(C) ≠ 0` a **lethal configuration**. (Theorem R's atoms are
the coarse shadow: replacing "dead" by "unfed" in the same expansion gives
exactly the rooted-count inclusion–exclusion of
`2026-07-12-1737-claude-theorem-r-rooted-wall-identity.md`.)

## 2. Machine verification

`mu_expansion.py` (session scratch): for all 13 battery algebras with
`n ≤ 13`, BOTH sides, `k = 1..5`: the expansion reproduces every `N_k`
exactly, 130 comparisons, 0 mismatches. Observed on this scope (not yet a
claim): `μ(C) ∈ {−1, +1}` for every lethal configuration.

The expansion absorbs the entire previous typology: the 3-core enters with
`μ = −1` and its free binomial counts spectators (J2), siblings (F-A) and
chain-children (F-MID) in one stroke — their conditions (`P′ ∉ N⁻(y) ∪ N⁻(z)`
etc.) are exactly `F ∩ zone(C) = ∅`; the mid-return 4-chain has `μ = 0`
(its two dead members' cone-sums cancel: `(−1)¹ + (−1)² = 0` — it is NOT a
new lethal object, matching its absorption into the 3-core term); the
end-return chain has `μ = −1`; FBOTH likewise cancels to `0`.

## 3. The polynomial reformulation of graded OP

Since `Σ_k C(n−z, k−s) x^k = x^s (1+x)^{n−z}`, Theorem M is equivalent to
the generating identity `Σ_k N_k x^k = (1+x)^n + Λ(x)` with the **lethal
enumerator**

```text
Λ(x) = Σ_{C lethal} μ(C) · x^{|C|} · (1+x)^{n − |zone(C)|}.
```

> **COROLLARY.** For a rep-finite algebra `A`, graded OP (all coefficients,
> `R_Q = R_S`) holds iff `Λ_Q(x) = Λ_S(x)`, where `Λ_S` is the lethal
> enumerator of the reversed AR quiver (deadness w.r.t. the injective wall,
> `τ⁻`-ladders). One identity, all coranks simultaneously.

## 4. The packet phenomenon (the visible proof target)

The `(μ, |C|, |zone|)` statistics are NOT equal side-to-side (A3_fork,
D4_star, lollipop_dual, loop_two_exits differ; the other nine battery
algebras happen to match cell-by-cell). But the imbalances cancel through
exact `(1+x)`-packets. A3_fork worked example: the Q-surplus
`{(−1,3,5)×2, (−1,4,5)×2}` and S-surplus `{(−1,3,6)×2, (−1,4,6)×4, (−1,5,6)×2}`
satisfy

```text
[2x³ + 2x⁴](1+x)^{n−5} = [2x³ + 4x⁴ + 2x⁵](1+x)^{n−6}
```

identically — the S-configurations are the Q-configurations "extended by one
zone vertex": multiplying by `(1+x) = (free vertex kept out) + (vertex
absorbed into the configuration)`. The eventual proof of `Λ_Q = Λ_S` should
therefore be a correspondence not config-to-config but packet-to-packet: an
elementary-extension calculus in which a lethal `C` on one side matches a
pair `{C′, C′ ∪ {v}}` on the other with `zone` one larger — a homotopy/chain
map between the two lethal complexes, presumably implemented by the τ-slide
at the configuration's wall anchors (where the strata-mixing of
`...1757` §1 lives).

## 5. Campaign geometry

- The corank-4 target is the `x^4`-coefficient instance of `Λ_Q = Λ_S`
  (together with Theorem M at `k = 4`, replacing ALL of the J2/F-A/F-CHAIN
  assembly).
- The all-corank ambition (mandate route 5) is now precise: prove
  `Λ_Q = Λ_S` by classifying lethal configurations and constructing the
  packet correspondence. Any proof, even restricted to `|C| ≤ 4`, closes
  corank 4... note `|C| ≤ 4` does NOT suffice for the `x⁴` coefficient alone
  — `Λ`'s `x^k`-coefficient sees configs of size ≤ k only through
  `C(n−z, k−|C|)`: size ≤ 4 exactly. So corank 4 = the size-≤4 lethal
  balance; the classification is the (now-unified) typology of notes
  1757/1809 plus the cyclic residue.
- Next steps: (i) prove `μ ∈ {±1}` or find a counterexample (thinness of the
  dead-cone lattice); (ii) classify lethal `C` with `|C| ≤ 4` abstractly
  (small list, mostly done via the typology notes); (iii) find the packet
  bijection on the classified list — the D4_star/loop_two_exits surpluses
  are the discriminating test cases; (iv) machine-hunt packet structure on
  synthetic translation quivers to separate TQ-general from AR-specific.

## Proposed ledger changes

None applied without owner instruction. If recorded:

1. New row (proved/agent): "Theorem M — μ-expansion of the closure-profile
   coefficients over lethal configurations (this note §1); verified
   exactly, 13 algebras × both sides × k ≤ 5. Corollary: graded OP ⟺
   lethal-enumerator identity `Λ_Q = Λ_S` (§3)."
2. Frontier rewrite (row 29 / corank tower): "corank 4 = size-≤4 case of
   the lethal balance `Λ_Q = Λ_S`; proof target = packet correspondence
   (§4); prior family assembly superseded."
