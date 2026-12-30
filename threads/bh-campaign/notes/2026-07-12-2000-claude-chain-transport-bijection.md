Date: 2026-07-12 20:00 JST
Agent: claude
Type: proof

# The chain-transport bijection: chains are escaping arrows from radical summands; typology-transport reading of the extreme-level BH inequalities

Companion to `2026-07-12-1950-claude-dagger-refuted.md`. Conventions of the
program note `2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md`
(`A` basic rep-finite over algebraically closed `k`; `Ch`, `B`, `d_y`,
`d(P)`, `U_3` as there). Mesh input used twice: for `Y` nonprojective,
AR-arrow `X→Y` ⟺ AR-arrow `τY→X` (mesh symmetry, as in the audited level-2
theorem); `τ` is a bijection nonprojectives → noninjectives; no loops.

## 1. Theorem (chain transport)

> The map `(P; y→z) ↦ (P, τy, τz)` is a bijection from the chord-free
> chains `{(P; y→z) : P projective, y,z nonprojective, arrows P→y, y→z, no
> arrow P→z}` onto the triples `(P, u, m)` with
>
> - `P` projective, `u` a (noninjective, automatic) summand of `rad P`,
> - an AR-arrow `u→m` with `m` noninjective and `m` NOT a summand of
>   `rad P`.

Proof. Forward: `u := τy`, `m := τz` are defined and noninjective (`y,z`
nonprojective). Arrow `P→y` ⟺ arrow `τy→P` (mesh at nonprojective `y`) ⟺
`u | rad P` (in-neighbours of a projective are its radical summands). Arrow
`y→z` ⟹ arrow `τz→y` (mesh at `z`) ⟹ arrow `τy→τz` (mesh at `y`), i.e.
`u→m`. Chord `P→z` exists ⟺ arrow `τz→P` exists ⟺ `m | rad P`; so
chord-free ⟺ `m ∤ rad P`.

Backward: given `(P,u,m)`, set `y := τ⁻¹u`, `z := τ⁻¹m` (defined since
`u,m` noninjective; both nonprojective). Arrow `P→y` ⟺ `u | rad P` ✓; arrow
`y→z` ⟺ arrow `m→y` (mesh at `z`) ⟺ arrow `τy→m = u→m` (mesh at `y`) ✓;
chord-freeness as above. The two maps are mutually inverse. `u ≠ m` and
`y ≠ z` correspond under `τ` (no loops). ∎

## 2. Stratification and consequences

Split the triples by `m`:

- **`m = P`** (needs `P` noninjective; `u→P` is automatic for `u | rad P`,
  and `P ∤ rad P` by length): the stratum is
  `{(P,u) : P ∈ P∖I, u noninjective summand of rad P}`, of cardinality
  exactly `B = Σ_{P∈P∖I} d(P)` — an independent rederivation, through the
  bijection, of the corank-3 note's bad-chain count `B_Q` (bad chains are
  precisely `τz = P`).
- **`Ch_pp` (`m` projective `≠ P`)**: `u` is a common noninjective radical
  summand of the two projectives `P, m`, with `m` noninjective and
  `m ∤ rad P`. With `r_u := #{projective Q : u | rad Q}`, mesh gives
  `r_u = d_{τ⁻¹u}` (out-neighbours of noninjective `u` = in-neighbours of
  `τ⁻¹u`), so `Ch_pp ≤ Σ_y d_y(d_y−1) = 2·Σ_y C(d_y,2)`, and the ordered
  pair `(P,m)` is matched by its reverse `(m,P)` in the same stratum iff
  `P` is also noninjective and `P ∤ rad m` — the factor-2 defect is exactly
  the asymmetry in (injectivity of one endpoint) ⊔ (proj-proj radical
  arrows).
- **`Ch_int` (`m` nonprojective)**: internal escaping arrows `u→m` from a
  radical summand, `m ∤ rad P` — the stratum that must pair with
  `Σ_x C(in_x,2) + U_3` (two-peak and uniserial-3 configurations).

So `Ch − B = Ch_pp + Ch_int`, and the level-3 BH question `Δ₃ ≥ 0` is: the
two escaping strata are funded by
`Σ_y C(d_y,2) + Σ_x C(in_x,2) + U_3 + (|Q_1|−a(A))(v−1)
+ [Σ_x C(out_x,2) − Σ_P C(d(P),2)]`.

## 3. Typology transport: the structural reading of levels ≤ 3

The extreme-level identities/inequalities are injections of configuration
types, refining the numeric proofs:

- Level 1: deletable singletons = projectives ↪ closed singletons = simples
  by `P ↦ top P` (bijection).
- Level 2: `{P,P′} ↦ {top P, top P′}`; AR-adjacency pairs `{P,y}` ↦ closed
  pairs `{U_α, top α}` via `u = τy | rad P ↦` a quiver arrow
  `α : x(P) → j` with `S_j | top u`. Injectivity is the DISJOINT-TOP
  principle: distinct summands of `rad P` have disjoint top supports,
  because `top(rad P) = rad P/rad²P` and rep-finiteness forbids double
  arrows. Lemma 1 of the program note is this injection's counting shadow;
  its non-surjectivity measure is the level-2 slack `|Q_1| − a(A)`.
- Level 3, types (a),(b): `{P,P′,P″} ↦ {tops}`;
  `{P,P′,y} ↦ {U_α, top α, top P′}` (choose the in-neighbour `P` by a fixed
  tie-break; injective since `α` determines `(P,y)` and the extra simple
  determines `P′`; `top P′ ≠ top α` because `P′ ≠ P` and `A` is basic).
- Level 3, type (c): `Σ_P C(d(P),2)` ↦ out-pairs at `x(P)` (two summands of
  `rad P`, disjoint tops — injective); the remainder is `Ch − B` in the
  §2 form. OPEN: inject `Ch_pp ⊔ Ch_int` into
  `d_y-pairs ⊔ in-pairs ⊔ uniserial-3s ⊔ (unused type-(b) slots)`, where
  the unused slots number `(|Q_1| − a(A))(v−1)` plus the out-pair surplus.

Battery evidence that this transport is exactly right: on 12 of 13
level-2-tight algebras the count identity `Ch − B = ΣC(in,2) + ΣC(d_y,2)
+ U_3` holds on the nose; the sole strict case (crossing, defect +1, the
known non-palindromic acyclic gentle) and the three funded overshoots
(comm_square, both posets) are the places to reverse-engineer the defect.

## 4. Next steps

1. Case-study crossing: identify the unmatched in-pair/uniserial slot
   behind its `+1` (its `Δ₃ = 1` is pure chain-deficit — first structural
   window into WHY it fails palindromy at level 3).
2. Prove the `Ch_pp` bound with its defect ledger (§2), and fund the defect
   by level-2 slack: each asymmetric pair forces an injective radical
   summand or a proj→proj radical arrow, both of which produce unused
   type-(b)/arrow slots.
3. `Ch_int`: transport `u→m` to Loewy-≤3 data at `x(P)` (candidate: the top
   of `m` versus the second radical layer of `P` — two-peak vs uniserial
   dichotomy).
4. Assemble `Δ₃ ≥ 0`; then test the sharper empirical law
   `Ch − B − [ΣC(in,2)+ΣC(d_y,2)+U_3] ≤ 2(|Q_1|−a(A))` on wider scopes
   before attempting it.

## Proposed ledger changes

None without owner instruction. If recorded: the §1 bijection and the §2
`B`-stratum identification as `proved/agent`; the §3 level-≤2 and level-3
(a),(b) transport injections as `proved/agent`; the type-(c) injection as
the open level-3 target replacing sharp (†).
