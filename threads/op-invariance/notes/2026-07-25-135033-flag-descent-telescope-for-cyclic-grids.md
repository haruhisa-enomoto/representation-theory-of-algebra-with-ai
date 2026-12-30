Date: 2026-07-25 13:50:33 JST
Agent: claude
Type: theorem (conditional), verified architecture
Strand: structural

# The flag-descent telescope for claim 23's cyclic grid identity

Claim 23 (in-degree-one string algebras with an oriented cycle of length
`>= 2`) has been open since 2026-07-12 at one step: the "assembly telescope"
for the cyclic grid identity.  The parked state
(`archive/.../2026-07-12-0300-boundary-coupling.md`) was: per-diagonal
decoupling holds in the bulk, coupling is a boundary phenomenon at full-length
runs, and "what is missing is the right organization of the final double sum."

This note replaces that organization problem with a two-line linear-algebra
telescope whose single unproved input is one new q-lemma of the same species
as the proved claim 2-FORCED.  Everything else below is proved.  The new
lemma is verified exactly (all instances, grids through `(3,1)`, two values
of `q`), and the whole chain is pinned end to end on a real open-class
algebra with 15 indecomposables.

## The identity

(`paper/op_invariance/op_theorem.tex`, "Open problems" item 1.)  Grids
`[0..m_t] x [0..n_t]`, `t in Z/k`.  Sum over tuples `(C_t)` of join-closed
subsets with the cyclic forcing

```text
i in P_1(C_t), i >= 1   ==>   (i-1, 0) in C_{t+1},
```

of the weight `prod_t q^{|C_t|} prod_{j in P_2(C_t), j >= 1} q^j/[j+1]`.
Claimed value: `prod_t Gauss(m_t + n_t + 2, m_t + 1)`.  The paper reduces
claim 23 to this identity (model theorem + universal-cost absorption of the
hanging trees); the reduction is on record and is not re-derived here.

## Transfer form

States for grid `t`: subsets `gamma` of `[0..m_t]` (the value of `P_1(C_t)`).
The transfer operator

```text
A_t[alpha, gamma] = sum over join-closed C in grid_t with
                    {(i-1,0) : i in alpha, i >= 1} <= C  and  P_1(C) = gamma
                    of the weight above,
```

acts `V_t -> V_{t-1}` by `(A_t y)_alpha = sum_gamma A_t[alpha,gamma] y_gamma`,
and `Z = tr(A_1 A_2 ... A_k)`.  Reproduced by brute force on 8 systems
(mixed sizes, `k <= 3`), exactly, at `q = 2` and `q = 3`.

## The three structural facts

Write `c_l = q^l/[l+1]` for `l >= 1` and `c_0 = 1` — the universal cost of a
forced entry point of length `l-1`, i.e. exactly the cost constants of
Proposition "universal cost" (claim 2-FORCED).

**(F1) The `w`-line.**  `w(gamma) = prod_{i in gamma} c_i` satisfies
`A_t w = G_t w` with `G_t = Gauss(m_t+n_t+2, m_t+1)`.  This *is* claim
2-FORCED, proved in the paper: the row sum of `A` against the downstream
costs of the output equals the free Gauss value times the costs of the
forced input.

**(F2) Level-0 exactness.**  Rows `alpha u {0}` and `alpha` of every `A` are
*equal*: the forcing enters only through `shift(alpha) = {i-1 : i in alpha,
i >= 1}`, which does not see `0`.  Trivial from the definition.

**(F3) Descent lemma** (the one new input; exact status below).  For every
grid, every `l >= 1`, and every `alpha` with `l notin alpha`:

```text
row_{alpha u {l}}(A) - c_l . row_alpha(A)
     lies in   span{ psi_{gamma, l'} : 0 <= l' <= l-1 },
where   psi_{gamma, l'} = e*_{gamma u {l'}} - c_{l'} . e*_gamma .
```

In words: *the failure of a newly forced bottom point at level `l-1` to
contribute exactly its universal cost is a combination of output
discrepancies at levels strictly below `l`* — no `w`-term, no higher levels.
This matches the cascade geometry: the forced point at level `l-1` propagates
to the next grid's forcing at level `l-2` and lower.

Equivalent combinatorial form (the shape a proof will use).  For a fixed
output ceiling: for every `S <= [l..m]` and forced `beta` with
`lambda = l-1 notin beta`,

```text
sum over C with (beta u {lambda})-forced bottom,  P_1(C) cap [l..m] = S,
     of  w(C) . prod_{i in P_1(C) cap [0..l-1]} c_i
  =  c_l  .  (the same sum with beta-forced bottom).
```

That is claim 2-FORCED *conditioned above a ceiling and cost-collapsed below
it*.  The unconditioned case (`ceiling = m+1`, sum over all `S`) is claim
2-FORCED itself.

## The telescope (proved, given F1-F3)

Define on each state space the flag

```text
W_j = { x : x_{alpha u {l}} = c_l . x_alpha  for all  l < j,  alpha not ni l },
V = W_0  >=  W_1  >=  ...  >=  W_{m+1},
```

- `W_{m+1} = Q.w` **exactly**: all levels collapsed means
  `x_alpha = x_empty . prod_{i in alpha} c_i = x_empty . w(alpha)`.
- **Descent:** `A_t(W_j^{(m_t)}) <= W_{j+1}^{(m_{t-1})}`.  Indeed for
  `y in W_j` and `l <= j`: the level-`l` defect of `A_t y` is, by (F3),
  a combination of `psi_{l' <= l-1}(y)`, and `l-1 <= j-1` so all these
  vanish; the level-0 defect vanishes by (F2).  In particular
  `A_t(V) <= W_1`.
- **Trace.**  Let `T = A_1 ... A_k : V_0 -> V_0`.  The filtration
  `V_0 >= W_1 >= ... >= W_{m_0+1} = Q.w >= 0` satisfies `T(W_j) <= W_{j+1}`
  (compose the descents around the cycle; levels only ever advance).  So `T`
  induces the zero map on every graded piece `W_j / W_{j+1}`, `j = 0..m_0`,
  and acts on `Q.w` by `prod_t G_t` by (F1).  Trace is additive over a
  preserved filtration:

```text
     tr T = 0 + ... + 0 + prod_t G_t .           QED
```

This proves the cyclic identity for *every* admissible cyclic system at
once — mixed sizes, all `k`, all repetitions — and re-proves the loop case
and the `n == 0` cyclic chain lemma uniformly.  No diagonal bookkeeping, no
boundary corrections: the boundary coupling of the parked route lived inside
what is now the single lemma (F3).

## Verification scope (exact rational arithmetic, `q = 2` and `q = 3`)

`experiments/op-invariance/cyclic_grid_flag_descent.py`, output
`data/op-invariance/cyclic_grid_flag_descent.json`.  All checks pass; 0.92 s.

1. The identity itself, brute force: 8 systems (`k <= 3`, mixed sizes up to
   `(2,2)`), on top of the 20/20 recorded in 2026-07-12.
2. Spectrum purity: char poly of every single transfer is
   `x^{N-1}(x - G)`, and of mixed two-grid products `x^{N-1}(x - G_1 G_2)`.
3. `w`-eigen (F1) exact on all tested grids.
4. **Descent lemma (F3): every instance** (`all l, all alpha`, widest
   admissible upstream state space) on grids `(1,0), (1,1), (1,2), (2,0),
   (2,1), (2,2), (3,1)` — and explicitly *without* the `w`-functional in the
   allowed span.  Level-0 exactness (F2) on the same scope.  Widened
   post-commit: grids up to `(2,3)` and `(3,2)` at `q = 5, 7, 1/2, 3/5` as
   well — six exact rational points in total, against bounded-degree
   rational-function identities.
5. The flag is the joint image chain: iterating all admissible quotient
   operators (mixed `m` transitions included) gives dims exactly
   `2^{m+1-j} - 1` at level `j`, terminating at `j = m+1`.
6. End-to-end algebra control: `A = kQ/(be, aba, bab)` with
   `a: c0->c1, b: c1->c0, e: c0->e0, f: e0->e1` — a 2-cycle with an exit
   tree, `|ind A| = 15`, representation-finite, **not** covered by claims 2,
   3, 4, 34, or 35 (cycle of length 2, `rad^2 != 0`, non-Dynkin quiver,
   `n = 15 > 9`, non-directed).  Engine (AR-knitting + Horn/Rust):
   `R_Q = R_S = [1,4,10,20,33,47,59,66,66,59,47,33,20,10,4,1]`, equal to
   `Gauss(6,3) Gauss(4,3) Gauss(3,2) Gauss(2,1)` at `q = 2` and `q = 3`, and
   the cyclic-identity component for grids `[(2,2),(2,0)]` matches exactly.

## What remains, and why it should fall

The descent lemma (F3) in its combinatorial form is a refinement of claim
2-FORCED: condition `P_1(C)` above a ceiling, cost-collapse it below, and
show a newly forced bottom point still contributes exactly `c_l`.  The
proved machinery is adjacent: claim 2-FORCED's top-column peel is
forced-set-blind, and T-constancy is precisely the statement that
conditioning washes out of the top-fiber exchange sums.  The natural proof
route is the same induction with the output ceiling carried along, the base
case `ceiling = 0` being confinement to the subgrid `[0..l-1] x [0..n]`,
where the statement *is* claim 2-FORCED for the subgrid.  The FIBSUM closed
form (LAWS 1-2, proved 2026-07-12) is an alternative engine: F3 is a linear
identity among closed-form quantities.

Dead ends not taken, for the record: the per-grid left eigenvector `u`
exists and is unique but does **not** chain across mixed grids (checked
exactly), so spectral-projector telescopes fail; no naive subset statistic
or Moebius-basis change triangularizes the complementary part (checked);
none of that is needed — the filtration above does not use `u` at all.

## Consequences once F3 is proved

Claim 23 closes: OP for every representation-finite in-degree-one string
algebra (trees and loops already proved; cycles `k >= 2` are this identity).
That closes the smallest known members of the residual open class (the
2-cycle-with-exits algebras at `n >= 10`, e.g. the `n = 15` control above)
and makes the in-degree-one class the third infinite non-directed family
settled after Nakayama (claim 2) and radical-square-zero (claim 4).
