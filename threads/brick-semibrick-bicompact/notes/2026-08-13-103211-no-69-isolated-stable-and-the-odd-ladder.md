# No `(6,9)`-stable of the isolated type exists; the odd isolation ladder

Date: 2026-08-13T10:32:11+09:00
Agent: claude (Fable 5)

## Result

The `(6,9)` gate closes negatively, over every field:

**Theorem.**  Over any field, there is no `theta_{3/2}`-stable module of
class `(6,9)` and type `Z = J_5 + J_3 + J_1` over
`A_5 = k(1 -> 2, loop a)/(a^5)`.  Since `J_5 + J_3 + J_1` is the unique
Grassmann-isolated type at `(6,9)` (claim 80), the slope-3/2 edge trace
of a bicompact entangled pair contains no `(6,9)`-stables at all.

The dimension count behind the isolation criterion is exactly borderline
here (bad-locus incidence `4 + 14 = 18 = dim Gr(6,9)`), and the theorem
says the incidence map is dominant: every chart point is bad.

## Proof

Basis `e_1..e_5` (`a e_i = e_{i+1}`), `g_1, g_2, g_3` (`a g_i = g_{i+1}`),
`f` (`a f = 0`).  A stable `V` has `V + soc = Z` direct, so `V` has a
unique basis `v_1..v_6` lifting `e_1, e_2, e_3, e_4, g_1, g_2` with
socle corrections `p_i e_5 + q_i g_3 + r_i f`.  It suffices to produce,
for every such `V`, a 6-dimensional submodule `S` of `Z` with
`dim(V intersect S) >= 4`: then `(b^{-1}(V cap S), S)` is a
`theta`-trivial `(4,6)`-submodule and `V` is not stable.

For a candidate `S` of codimension 3, membership of `x = sum t_i v_i`
in `S` is three linear functionals in `t in k^6`, and
`dim(V cap S) >= 4` iff they have rank `<= 2`.  Four branches cover all
`(q_4, r_3, r_4, r_6)`:

- **`q_4 = 0`:** `S = R w_5 + k f` with
  `w_5 = e_1 + c_1 g_1 + c_2 g_2 + c_3 g_3`.  The functionals are
  `t_5 - c_1 t_1`, `t_6 - c_2 t_1 - c_1 t_2`, and the `g_3`-relation
  with coefficient vector `(q_1 - c_3, q_2 - c_2, q_3 - c_1, q_4, q_5,
  q_6)`.  Rank 2 iff the third lies in the span of the first two:
  the `t_4`-entry demands `q_4 = 0` (the branch hypothesis), and then
  `c_1 = q_3`, `c_2 = q_2 + q_6 q_3`, `c_3 = q_1 + q_5 q_3 + q_6 c_2`
  solve the rest.
- **`q_4 != 0, r_4 != 0`:** `S = R w_5 + k(g_3 + gamma f)`, same `w_5`
  with an `h f` term.  The third functional is now the `f`-relation;
  its `t_4`-entry `r_4 - gamma q_4` fixes `gamma = r_4/q_4 != 0`, the
  `t_3`-entry fixes `c_1 = q_3 - r_3/gamma`, then `c_2` and `h` solve
  the `t_2`- and `t_1`-entries (`c_3` stays free: a one-parameter
  family of witnesses).
- **`q_4 != 0, r_4 = 0, r_6 != 0`:** type `(4,2)`:
  `S = R w_4 + R x` with `w_4 = e_2 + d_1 g_1 + d_2 g_2 + d_3 g_3 +
  h' f` and `x = g_2 + q~ g_3 + r_6 f`.  Here `S <= ker a^4`, one
  functional is `t_1`, and the remaining two have rank 1 iff
  `d_1 = -r_3/r_6` with `h'` solving the `t_2`-entry; the `t_4`-entry
  is `r_4 = 0`, the branch hypothesis.
- **`r_4 = r_6 = 0`:** take `W = span(v_3, v_4, v_5, v_6) <= V`.  Then
  `aW = span(e_4, e_5, g_2, g_3)` contains both `v_4` and `v_6` (their
  `f`-components vanish), so `R W = W + aW` is a 6-dimensional
  submodule containing `W`: `dim(V cap R W) >= 4` directly.

All witness parameters are rational functions of the chart coordinates,
so the argument holds over every field.  QED.

Block types `J_5 + J_4` (non-isolated, `dim End_R = 17`) may well carry
`(6,9)`-stables, but the kill lemma of claim 80 already bars them from
any cocompact torsion-free class.

## Machine certificates

`experiments/brick-semibrick-bicompact/a5-69-isolated-type-exhaustive-python-qpa.py`
(GF(2), 24s): **all `2^18 = 262144` chart points** for type
`J_5 + J_3 + J_1` at class `(6,9)` swept; **zero bricks** (a stable must
be a brick; `V` meeting the socle is never stable, so the chart is
exhaustive).  A prior random sample of 2,247,326 chart points (seed
20260813, 220s) also found zero bricks.

## The odd isolation ladder

Blockwise enumeration of all types at classes `(2m, 3m)`, `m <= 8`
(exact, parts `<= 5`, at most `m` parts):

| m | class | isolated types (`dim End_R = 2m^2 + 1`) |
|---|-------|------------------------------------------|
| 1 | (2,3)   | `(3)` — realized, uniquely, by `B_3` |
| 2 | (4,6)   | none |
| 3 | (6,9)   | `(5,3,1)` — **empty** (this note) |
| 4 | (8,12)  | none |
| 5 | (10,15) | `(5,5,3,1,1)`, `(5,4,4,2)` — existence open |
| 6 | (12,18) | none |
| 7 | (14,21) | `(5,5,5,3,1,1,1)`, `(5,5,5,2,2,2)`, `(5,5,4,3,3,1)` — open |
| 8 | (16,24) | none |

Even `m` never carries isolated types; the family `(5^a, 3, 1^a)` at
`m = 2a + 1` satisfies the equality for every `a`
(`dim End_R = 8a^2 + 8a + 3 = 2m^2 + 1`), and sporadic types join from
`m = 5`.  Conjecture: `B_3` is the only isolated stable at slope 3/2
over `A_5` in every class, so the slope-3/2 edge trace of any bicompact
entangled pair is exactly `Filt(B_3)` — one-simple.  The `(6,9)` case is
the first rung; the borderline-incidence mechanism (submodule families
built triangularly from the chart coordinates of `V` itself) looks
uniform enough to chase for all `(5^a, 3, 1^a)`.

## Canonical implications

- Claim 81: nonexistence of `(6,9)`-stables of type `J_5 + J_3 + J_1`
  over every field, the exhaustive GF(2) certificate, and the isolated
  ladder table (`m <= 8`).
- Next gates: brick-sampling triage at `(10,15)` for the two isolated
  types (chart is 50-dimensional, `End = 1` is a fast necessary filter),
  and the structural question of what a one-simple edge trace implies
  for entangled bicompact candidates.
