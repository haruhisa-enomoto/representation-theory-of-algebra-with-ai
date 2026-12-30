Date: 2026-07-13 14:30 JST
Agent: claude
Type: proof

# Theorem: the graded two-walk nerve identity for arbitrary direct arms — R_Q = [e+k+1]!q·[e+2]!q/[e+1]!q, via the eigenstructure lemma

Independent OP campaign. Extends `2026-07-13-1250` (k = 1 proved) to all
k, discharging the arm-peeling program of `2026-07-13-1330`. Machine
context: rule system validated against QPA at k = 2 (6/6 states, graded);
profiles verified at (k,e) = (2,2), (2,3); eigenstructure verified for
k = 3 (all 8 states, e = 2,3,4); identities (†), (‡) checked symbolically
— all subsumed by the lemma below.

## Statement

Let `A_{k,e}` be the string algebra with quiver
`y_k → … → y_1 → z_1 ← z_2 ← … ← z_e`, exit `z_1 → w`, dead turn
(`y_1→z_1→w) = 0` (maximal walks `W_1` with `e+k` positions and
`W_2 = z_e→…→z_1→w` with `e+1`; overlap the all-L line `z_1..z_e`).

> **THEOREM.** `R_Q(A_{k,e}; q) = [e+k+1]!_q · [e+2]!_q / [e+1]!_q`
> for every `k ≥ 1, e ≥ 1` — the two-walk nerve formula. (For `R_S` and
> the opposite algebra, see Remark 3.)

## 1. The rule system (derived by the peak-stem calculus; validated vs QPA)

Overlap states: thresholds `t = (t_1..t_e)`, `t_j ∈ {1..j, ∞}`,
measure `μ(t) = ∏_j q^{ℓ_j}(1+q)^{[t_j=1]}` (overlap sizes + the
one-step inverse side's per-column factors), global inverse factor
`(1+q)`. Direct-side elements over a state: pure-y intervals (per top
`s`: a length-downset, weight `q^{λ_s}`, `λ_s ∈ {0..s}`) and crossings
`X_{s,j}`, with rules:

- availability: `X_{s,j}` requires `λ_s = s` and (for `j ≥ 2`)
  `t_j ≤ 2`;
- junction forcing (`j ≥ 2`): `X_{s,j}` is forced iff [`X_{s,j'}`
  present, some `j' < j`] AND [`t_j = 1` or `X_{s',j}` present, some
  `s' < s`].

(Derivation: submodules of `[y_s..z_j]` are the down-closed pieces; its
quotient summands are same-top y-pieces and z-tails `[z_{≥2}, z_j]`;
peaks are `y_s` and `z_j`; the y-peak stems are same-level shorter
crossings, the z-peak stems are `[z_1..z_j]` (∈ E iff `t_j = 1`) and
smaller-level same-column crossings. Validated graded state-by-state
against QPA at k = 2, e = 2.)

## 2. Eigenstructure Lemma

Run the column transfer `j = 1..e` on the state = the set
`S ⊆ {1..k}` of levels whose chains are so-far nonempty, with column
classes U (`t_j ≥ 3`, weight `u_j = [j−1]_q`), A (`t_j = 2`,
`a_j = q^{j−1}`), F (`t_j = 1`, `φ_j = q^j(1+q)`).

> **LEMMA.** The vector `v_j[S] = P̃_j · x_j^{|S|}`, with
> `P̃_j = ∏_{i≤j}[i+2]_q` and `x_j = q[j]_q`, is preserved by every
> column update (given the base `v_1[S] = [3]_q·q^{|S|}`).

*Proof.* Fix the target state `S'`, `n = |S'|`. Class F forces every
level of `S`, so the support must be exactly `S'`:
`W_F(S,S') = q^n` for all `S ⊆ S'`, contributing
`φ_j q^n (1+x)^n`. Class A (gate = "a smaller level is present this
column"): a support `R ⊆ S'` is violation-free iff `S∖R` lies entirely
below `min R`, and `S ⊇ S'∖R`; hence `R` is an upper suffix of `S'`,
`S = (S'∖R) ⊔ (any subset of R)`, giving
`Σ_S x^{|S|}W_A = Σ_{r=0}^{n} q^r (1+x)^r x^{n−r}`. Now the two-line
computation: `1 + x_{j−1} = [j]`, so `q(1+x_{j−1}) = x_j =: y` and
`y − x = q^j`; the geometric sum gives
`a_j·Σ = ([j]y^n − [j−1]x^n)`; adding the U-term `[j−1]x^n` and the
F-term `q^j(1+q)y^n`:

```text
[j−1]x^n + [j]y^n − [j−1]x^n + (q^j + q^{j+1})y^n = [j+2]_q·y^n .  ∎
```

(For `n = 1, 2` this is exactly the identities (†), (‡) of the earlier
notes.)

## 3. Assembly

For an active-level set `T` (those `s` with `λ_s = s`), the lemma gives
`Σ_t μ · N_T = P̃_e · (1 + x_e)^{|T|}` (sum over end-states `S ⊆ T`).
Summing the λ-weights per level,
`Σ_{λ_s} q^{λ_s}·(active?) = [s]_q + q^s·(1+x_e)`-split:

```text
Σ_t μ f_d = P̃_e · ∏_{s=1}^{k} ( [s]_q + q^s(1 + q[e]_q) )
          = P̃_e · ∏_{s=1}^{k} [e+s+1]_q ,
```

since `[s] + q^s + q^{s+1}[e] = [e+s+1]_q`. Hence

```text
R_Q = (1+q)·P̃_e·∏_{s≤k}[e+s+1] = [e+2]!_q·[e+k+1]!_q/[e+1]!_q . ∎
```

Remarks. 1. `k = 1` recovers `2026-07-13-1250`; the lemma replaces both
(†) and (‡) by one two-line identity valid for all state sizes.
2. Scope: equioriented direct arm (internal-sense independence remains
verified-computationally only — 1815 finding 4). 3. `R_S(A_{k,e}) =
R_Q(A_{k,e}^op)` and the opposite algebra is the `(1,e)`-family with a
length-k inverse arm; the engine verifies its profile equals the same
polynomial at (k,m) ≤ (2,3) — the two-sided general-(k,m) theorem needs
the inverse-arm eigenstructure composed with this one (next target),
after which graded OP for the whole two-walk family follows.

## Adversarial checklist pass

Rules derived by the same calculus as the verified k = 1 model AND
re-validated graded vs QPA at k = 2 before proving ✓; direct sums via
the underlying trace semantics ✓; machine controls labelled ✓; scope
stated exactly (equioriented arms; m = 1) ✓; no OP-strength residue —
the lemma and telescopes are self-contained ✓.

## Proposed ledger changes

If recorded: upgrade the row-24 annotation: "two-walk all-L sector with
ARBITRARY direct arm proved gradedly (eigenstructure lemma); remaining:
two-sided arms, mixed senses, multi-walk assembly."
