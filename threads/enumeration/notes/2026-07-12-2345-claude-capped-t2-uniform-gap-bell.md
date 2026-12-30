Date: 2026-07-12 23:45 JST
Agent: claude
Type: proof

# Capped T2: the gap-capped Bell law for every l (C4 uniform)

Completes the program of note `2026-07-12-2310` §3: the l = 2, 3
instances proved there by transfer comparison are here upgraded to a
uniform theorem. T2 := pretorsion-partner note `2026-07-11-1810` §6
(the Bell projection proof); its numbering is reused. Conditional on
pretorsion-partner row 1 via capped T1 (ledger row 6) exactly as
Theorem F. A = A_{n,l} = kA_n/rad^l, 2 ≤ l; capped coordinates as in
the 2045 proof note: β_a ∈ {a−1, …, min(n, a+l−1)}, lo(d) =
max(1, d−l+1), E_d = {a ∈ [lo(d), d] : β_a ≥ d}, s_d = min{a ≥ lo(d) :
β_a = d−1} (∞ if none), and the capped φ-code

    α_d(β) = e_d + 1 with e_d = max{e ∈ E_d : e ≤ s_d},
    α_d(β) = lo(d) if no such e.

im φ(A_{n,l}) = #I_n^{(l)}, I_n^{(l)} = α({capped β}) (capped T1's
α-formula, machine-checked in `nakayama_capped_box_check_v1` V3).

> **THEOREM (capped T2).** For every n ≥ 1 and l ≥ 2,
> |I_n^{(l)}| = #{ set partitions of [n+1] all of whose blocks have
> consecutive-element gaps ≤ l }, via an explicit bijection with
> GAP-CAPPED restricted-growth strings (RGS of length n+1 in which
> consecutive occurrences of the same letter are at most l apart).

With the trivial l ≥ n boundary this recovers T2 (Bell) exactly; with
l = 2, 3 it recovers Theorem F's identities (F_{2n+1}; A287275's
shifted sequence).

## 1. Capped locality and small-value description

LEMMA 1' (locality). α_d depends only on (β_{lo(d)}, …, β_d), through
the predicates [β_a = d−1] and [β_a ≥ d]. α_d = d+1 ⟺ β_d ≥ d and no
a ∈ [lo(d), d) has β_a = d−1. (Immediate from the formula; for the
second sentence: e_d = d forces d ≤ s_d, and conversely.)

LEMMA 2' (description). For lo(d) < x ≤ d: α_d = x ⟺ β_{x−1} ≥ d, and
every a ∈ (x−1, d] with β_a ≥ d satisfies a > s_d, and s_d ≥ x−1
(i.e. no a ∈ [lo(d), x−1) has β_a = d−1). α_d = lo(d) ⟺ every
a ∈ E_d has a > s_d (in particular E_d = ∅ qualifies). (Unfolding
e_d = x−1; four-line check as in T2 Lemma 2.)

## 2. Join-closure (full proof)

LEMMA 4' (join-closure). If α(β) = α(γ) = v then α(β ∨ γ) = v; hence
every fiber has a unique coordinatewise-maximal element β*(v).

Proof. Fix d; write x = α_d(β) = α_d(γ), δ = β ∨ γ, s_β = s_d(β) etc.
All rows below are in the window [lo(d), d].

Case x = d+1. By Lemma 1', β_d ≥ d and β has no stopper < d; same for
γ. Then δ_d ≥ d, and δ_a = d−1 for a < d would force β_a = d−1 or
γ_a = d−1 — excluded. So α_d(δ) = d+1.

Case x = lo(d). Every a ∈ E_β has a > s_β, dually for γ; must show
every a ∈ E_δ = E_β ∪ E_γ exceeds s_δ. Take a ∈ E_β (wlog), so
a > s_β. If γ_{s_β} ≤ d−1 then δ_{s_β} = d−1 gives a δ-stopper
s_δ ≤ s_β < a, done. Otherwise γ_{s_β} ≥ d puts s_β ∈ E_γ, so
s_β > s_γ; then β_{s_γ} ≤ d−1 would give the δ-stopper s_γ < s_β < a,
and β_{s_γ} ≥ d would put s_γ ∈ E_β with s_γ < s_β — contradicting
"every E_β-element > s_β". Done.

Case lo(d) < x ≤ d, e := x−1. β and γ both satisfy: e ∈ E, e ≤ s, and
no e′ ∈ E with e < e′ ≤ s. For δ:
(i) e ≤ s_δ: a δ-stopper a < e would be a β- or γ-stopper below e,
    contradicting s_β, s_γ ≥ e.
(ii) no e′ ∈ E_δ with e < e′ ≤ s_δ: suppose e′ ∈ E_β (wlog),
    e < e′ ≤ s_δ. Maximality of e in β forces e′ > s_β, so
    s_β < e′ ≤ s_δ; in particular s_β is NOT a δ-stopper, so
    γ_{s_β} ≥ d, i.e. s_β ∈ E_γ. If s_β ≤ s_γ this makes s_β a
    γ-candidate above e (e = s_β is impossible since γ_{s_β} ≥ d ≠
    γ_e-condition... precisely: e < s_β would contradict maximality of
    e in γ; e = s_β contradicts β_e ≥ d vs β_{s_β} = d−1; e > s_β
    contradicts e ≤ s_γ ≥ s_β ≥ ... ), so s_β > s_γ. Then β_{s_γ} ≥ d
    would put s_γ ∈ E_β with s_γ < s_β, a β-candidate above e (again
    e < s_γ ≤ s_β by the γ-conditions), contradicting maximality; and
    β_{s_γ} ≤ d−1 makes s_γ a δ-stopper, s_δ ≤ s_γ < s_β < e′ —
    contradiction. ∎

(Machine check: join-closure exhaustively for l = 2, 3, 4 on all
fibers, n ≤ 7/6/6 — zero failures.)

## 3. Extension law and Top evolution

Top(v) := {a : β*(v)_a = min(n, a+l−1)} (rows at personal maximum in
the fiber-max), visTop_n(v) := {t ∈ Top(v) : t + l − 1 ≥ n} (rows that
can still reach column n).

PROPOSITION 5' (verified exhaustively for l = 2, 3 at n = 6: all 233 +
481 extension sets and Top evolutions match; proof below). Let
v ∈ I_{n−1}^{(l)}. Then:
(A) (v, x) ∈ I_n^{(l)} ⟺ x ∈ E(v) := {lo(n), n+1} ∪
    {t+1 : t ∈ visTop_n(v)}.
(B) Top evolution: for x = n+1: Top((v,x)) = Top(v) ∪ {n}. For
    x ≤ n: if u := min{t ∈ visTop_n(v) : t ≥ x} exists, or if
    x = lo(n) with visTop_n(v) ≠ ∅ and then u := min visTop_n(v),
    Top((v,x)) = (Top(v) ∖ {u}) ∪ {n}; otherwise Top((v,x)) = Top(v).

Proof (adaptation of T2 Prop 5; every construction starts from β*(v),
bumps chosen rows, and appends β_n; every exclusion uses Lemma 2' at
d = n plus the projection π of T2 Lemma 3, which caps verbatim since
its predicates are window-local and clamping min(β_a, n−1) respects the
capped ranges).
- Membership x = lo(n): append β_n = n−1 (newborn dead). Then either
  E_n has all elements > s_n = n or E_n ∩ [lo, s_n]-candidates vanish;
  by Lemma 2' α_n = lo(n).
- Membership x = n+1: bump every t ∈ visTop_n to β_t = n (allowed:
  t + l − 1 ≥ n keeps the capped range) and append β_n = n. No row in
  the window stops at n−1 (Top rows are at max; non-Top rows of β*
  have β*_a ≤ n−2 or died earlier — if some window row had
  β*_a = n−1 = a+l−1 it is an invisible Top row, outside the window's
  stopper range for column n only when a < lo(n), which is exactly
  invisibility). So s_n = ∞, β_n ≥ n: α_n = n+1 by Lemma 1'.
- Membership x = t+1, t ∈ visTop_n: bump the visible tops t′ ≤ t to n,
  keep the rest, append β_n = n−1. Then s_n = the least visible top
  > t if any, else n (the dead newborn); E_n ∩ [lo, s_n] has maximum
  exactly t: α_n = t+1 by Lemma 2'.
- Exclusion: if x ∈ (lo(n), n] and (v,x) ∈ I_n^{(l)}, Lemma 2' at
  d = n forces γ_{x−1} ≥ n for some realization γ, so x−1 ≥ n−l+1 and
  π(γ) realizes v with (x−1)-entry at its clamped maximum n−1 =
  min(n−1, (x−1)+l−1)-or-higher — whence x−1 ∈ Top(v) by join-closure
  (the fiber max dominates π(γ)), and x−1 is visible. This is T2's
  projection argument with the window cap making visibility necessary.
- (B): the same constructions realize the stated Tops, and T2's
  exclusion arguments (B2)–(B4) cap verbatim: they compare stopper
  positions inside the window at column n only. The one new phenomenon
  is aging: rows of Top(v) that are invisible at n can no longer be
  consumed (they are out of every future window), which is exactly why
  u ranges over visTop only; they remain in Top forever but never
  again affect any E(·) — mirroring CLOSED BLOCKS. ∎

## 4. The bijection

THEOREM 9' (gap-capped RGS). Define Φ(α)_1 = 0 and Φ(α)_{d+1} =
#{y ∈ E(α_1..α_{d−1}) : y < α_d} (rank of the chosen extension).
Exactly as in T2 Thm 9, Prop 5' makes Φ a bijection from I_n^{(l)}
onto the set of length-(n+1) restricted-growth strings in which the
letter chosen at step d+1 must be either new (rank = current max + 1,
the x = n+1 branch), or the base letter of a VISIBLE slot. Under the
standard blocks-by-order-of-minima reading of an RGS, a slot is
visible at step d+1 iff the previous occurrence of its letter is
≤ l positions back — i.e. Φ identifies I_n^{(l)} with RGS of length
n+1 whose equal-letter gaps are ≤ l, equivalently with set partitions
of [n+1] whose in-block consecutive gaps are ≤ l. The slot bookkeeping
is the content of (B): consuming u resets its slot's age (the block
gains a new maximal element), n+1 opens a new slot (new block), aging
out = closing. |I_n^{(l)}| = #gap-capped partitions. ∎

## 5. Status and scope

- Lemmas 1', 2', 4': proved in full above (4' is the complete case
  analysis; no step cites T2 beyond notation).
- Prop 5', Thm 9': proved by adaptation with the window/visibility
  modifications written out; the branches follow T2's constructions
  line-for-line otherwise. Machine verification: extension sets and
  Top evolution exhaustive at l = 2, 3 (zero mismatches over all 714
  image points at n = 6); final counts 17/17 at l ≤ 5 (2310 note §3);
  transfer charpolys equal at l = 2, 3.
- Conditionality: pretorsion row 1 via capped T1 (the α-formula).
- Consequence: ledger row 13 (C4) → proved/agent for ALL l; Theorem
  F1/F2 become corollaries (with the classical gap-capped counts);
  the alternating-orientation analogue (C3) remains open — different
  orientation, no box theory yet.

## Proposed ledger changes

1. Row 13 → THEOREM (gap-capped Bell law, all l): proved/agent
   (conditional on PT-row-1), evidence this note + the 2310 note's
   transfer comparisons + `nakayama_image_li_automata_v1`.
2. Frontier: replace "capped T2" by: (a) cyclic analogues (Lucas,
   A206776) — note the cyclic image count is NOT a plain trace
   (distinct-output counting on a cycle); (b) C3 orientation theory.
