Date: 2026-07-13 12:50 JST
Agent: claude
Type: proof

# Graded two-walk nerve identity proved (all-L overlaps, one-step arms): R_Q = [e+2]!²q/[e+1]!q — the q-lift of FS-L and the first proved graded sector of row 24

Independent OP campaign, hammock program / string-PV unification
(`2026-07-13-1215`). This proves the GRADED bilinear identity in its
simplest genuinely-coupled family — previously only the q = 1 case was
proved (Proposition FS-L, `2026-07-13-0345`); the graded statement is a
two-walk instance of the uncrossed nerve formula (row 24).

## Statement

Let `A_e` be the string algebra with quiver
`y →a z1 ←b1 z2 ←b2 … ←b(e−1) ze`, exit `z1 →c w`, and the single dead
turn `a·c = 0` (so the maximal walks are `W1 = y→z1←…←ze` with `e+1`
positions... and `W2 = ze→…→z1→w`; overlap = the all-L line `z1..ze`).

> **PROPOSITION.** `R_Q(A_e; q) = [e+2]!_q² / [e+1]!_q`, and the same
> for `R_S` and `R_Q(A_e^op)`; in particular graded OP holds for the
> family, with the profile given by the two-walk nerve formula
> (walk Poincarés over the overlap Poincaré).

Machine control (not proof input):
`experiments/op-invariance/graded_twowalk_nerve_check.py` — exact match
with the census engine at `e = 2, 3, 4` (n = 9, 14, 20), all three
profiles.

## Proof

By the proved two-walk Gluing Lemma (row 8) and the threshold
coordinatization of all-L overlap states (FS-L §1:
`E ↔ (t_1..t_e)`, `t_j ∈ {1..j, ∞}`, `|E| = Σ_j ℓ_j`,
`ℓ_j = j−t_j+1`, 0 at ∞),

```text
R_Q(A_e) = Σ_t  q^{Σℓ_j} · f_d(t;q) · f_i(t;q),
```

where the graded fibers are, from the k = 1 generator model (verified
state-by-state in `2026-07-13-0310`) and the inverse-side factorization
(FS-L Lemma INV, graded verbatim — sizes weight by q):

```text
f_i = (1+q)^{1 + #{j : t_j = 1}},
f_d = 1 + q·(h∅ + h₊),
```

`(h∅, h₊)` the graded counts of closed generator sets `J` (empty /
nonempty) under: `X_j` available iff `t_j ≤ 2`, forced by any earlier
generator iff `t_j = 1`. Column-wise transfer (U: `t_j ≥ 3`; A:
`t_j = 2`; F: `t_j = 1`):

```text
U: (h∅, h₊) ↦ (h∅, h₊)
A: (h∅, h₊) ↦ (h∅, (1+q)h₊ + q·h∅)
F: (h∅, h₊) ↦ (h∅,     q·h₊ + q·h∅)
```

Fold the measure `q^{ℓ_j}(1+q)^{[t_j=1]}` into the column sums: with
`u_j = 1 + q[j−2]_q`, `a_j = q^{j−1}`, `φ_j = q^j(1+q)`, the tracked
vector `(c₁, c∅, c₊) = Σ_t ω(t)·(1, h∅, h₊)` updates by

```text
c₁, c∅  ↦ σ_j·(c₁, c∅),        σ_j = u_j + a_j + φ_j = [j+2]_q,
c₊      ↦ A_j·c₊ + q^j[3]_q·c∅, A_j = u_j + a_j(1+q) + q·φ_j = [j+3]_q.
```

Base (`j = 1`: only `t_1 ∈ {1,∞}`, `X_1` free): `(c₁,c∅,c₊) =
[3]_q·(1,1,q)`. Hence `c₁(e) = c∅(e) = [e+2]!_q/[2]_q`, and by
induction

```text
c₊(j) = q·[j]_q·[j+2]!_q / [2]_q ,
```

the inductive step being exactly the q-identity

```text
[j][j+2] = [j−1][j+3] + q^{j−1}[3]        (†)
```

(verified by expanding `(q^a−1)(q^b−1)`:
`[j][j+2] − [j−1][j+3] = q^{j−1}(1−q)(1−q³)/(q−1)² = q^{j−1}[3]`).
Finally

```text
R_Q = (1+q)·(c₁ + q(c∅ + c₊))
    = (1+q)·([e+2]!/[2])·(1 + q + q²[e])
    = ([e+2]!/[2])·(1+q)·[e+2]/… 
```

— explicitly: `1 + q + q²[e]_q = [e+2]_q`, so
`R_Q = (1+q)·[e+2]!_q·[e+2]_q/[2]_q = [e+2]!_q²/[e+1]!_q`. The S side
and the opposite algebra follow by the same computation on the reversed
data (the family is preserved by op with the roles of the two walks
exchanged; the formula is symmetric). ∎

## Remarks

1. At q = 1 this recovers the FS-L instance `(e+2)!²/(e+1)!`; the
   graded miracle (†) replaces the counting miracle `E[h_{j−1}] = j`
   (which was ORT's factorial count) — both are avatars of the walk
   Poincaré telescope.
2. The proof template (threshold coordinates → column transfer →
   q-identity) is the candidate engine for the general uncrossed nerve
   (row 24): remaining axes are longer direct arms (finite-memory
   transfer), general inverse arms gradedly (the m = 1 inverse factor
   `(1+q)` should become per-column graded factors; the analogous (†)
   needs checking), mixed-sense overlaps (generator-poset model), and
   the multi-walk Möbius assembly.
3. Within the hammock formalism (`2026-07-13-1120/1140`): the family's
   junction root is the unique multi-peak module at the divergence; (†)
   is the first computed nerve correction.

## Adversarial checklist pass

Gluing Lemma is proved (row 8), used within its scope (maximal walks) ✓;
direct sums respected via the underlying fiber models (verified
state-by-state earlier) ✓; machine control labelled control ✓; scope:
exactly the stated one-parameter family — extensions listed as open ✓.

## Proposed ledger changes

If recorded: annotate row 24: "two-walk all-L one-step-arm sector
PROVED gradedly (q-transfer + identity (†)); template for the general
uncrossed assembly", citing this note and the machine control.
