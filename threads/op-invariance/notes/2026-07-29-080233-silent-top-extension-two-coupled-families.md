Date: 2026-07-29T08:02:33+09:00
Agent: Codex
Type: theorem with exact computer-assisted bases
Strand: universal OP / Problem C
Status: proved/agent
Campaign: universal OP resolution

# Silent-top extension proves two all-length coupled families

## 1. Statement

For `L>=3`, take the core shape consisting of chains of lengths `2` and
`L`.  Label their vertices

```text
a_0=0, a_1=1,
c_0=2, c_1=3, ..., c_(L-1)=L+1,
```

with translations `tau(a_1)=a_0` and `tau(c_j)=c_(j-1)`.  Consider the
inter-block `psi`-orbits

```text
O_0 = {a_0->c_1, a_1->c_2, c_0->a_0, c_1->a_1},

O_1 = {a_0->c_2, a_1->c_3, c_1->a_0, c_2->a_1},

F   = {a_0->c_0, a_1->c_1, c_0->a_1}.
```

At `L=3`, omit the nonexistent arrow `a_1->c_3` from `O_1`.

**Theorem.**  Exact Problem C holds for every `L>=3` for each of the two
genuinely coupled b-choices

```text
E_near = O_0 union O_1,
E_foot = O_0 union F.
```

Thus for every door `U` and occupancy `s`,

```text
N_(M_L,E)(U,s)=N_(M_L,E)^rev(U,s)
```

in both families, with the index-preserving door identification.  In the
model's bitmask numbering, `E_near` has b-mask `3`; `E_foot` has b-mask
`1+2^(L-1)`.

These are two all-length subfamilies of Problem C.  They do not prove
arbitrary coupled b-choices.

## 2. Silent-top extension lemma

Let a selected core-arrow set on a chain shape be unchanged when one new
vertex `q` is added above the old top `t`.  Assume that `t` is incident to no
selected arrow.  Put

```text
P_M(U;x)=sum_s N_M(U,s)x^s.
```

Let `u` be the indicator that the new singleton door—corresponding to
`q` forward and to `t` after reversal—is contained in `U`.  Then

```text
P_(M+q)(U;x)=(1+xu)P_M(U_without_q;x)                  (1)
```

in both orientations.

### Forward proof

The new vertex `q` has no incident selected arrow.  No old trajectory can
reach it, and the old guards and recurrence are unchanged.  If `q` itself
is selected, its run dies after `V_0=e_q` and has shadow `{q}`.  It is
door-grounded exactly when `u=1`.  Choosing or omitting `q` therefore
contributes `1+xu`, proving (1).

### Reverse proof

In the old reversed model, `t` is an isolated projective and contributes a
free factor `1+x`.  After extension, `t` becomes an isolated
nonprojective with `tau^rev(t)=q`, while `q` is the new isolated
projective.  Selecting `t` imposes exactly the new singleton-door condition
`u`; selecting `q` is free.  Hence the combined old/new-top contribution
changes from

```text
1+x
```

to

```text
(1+x)(1+xu).
```

All other runs are unchanged.  Dividing out the old free factor gives (1)
on the reverse side as well.

Consequently, if the door identity holds before a silent-top extension, it
holds after it coefficientwise.

## 3. Application to the two families

For `E_near`, the arrow set is stable from `L=4` onward and is supported on
vertices `0,...,5`.  At `L=5` the top is vertex `6`, hence is
arrow-isolated.  The lemma propagates the `L=5` identity through every
`L>=5`; the exceptional bases `L=3,4` are checked separately.

For `E_foot`, the arrow set is stable for all `L>=3` and supported on
vertices `0,...,4`.  At `L=4` the top is vertex `5`, hence is
arrow-isolated.  The lemma propagates the `L=4` identity through every
`L>=4`; `L=3` is checked separately.

## 4. Exact base certificates

The base verifier is

```text
experiments/op-invariance/tq_problem_c_silent_top_families.py.
```

It evolves every base trajectory with exact integer arithmetic and stops
only at a projective hit, death, or exact repetition of the ordered pair of
consecutive vectors.  Every nonterminating base run reaches a period-two
state; there is no iteration cutoff.

| family | L | b-mask | trajectories per orientation | largest terminal/repeat step |
|---|---:|---:|---:|---:|
| near | 3 | 3 | 48 | 5 |
| near | 4 | 3 | 128 | 5 |
| near | 5 | 3 | 320 | 5 |
| foot | 3 | 5 | 48 | 5 |
| foot | 4 | 9 | 128 | 5 |

For every base, the verifier constructs all exact minimal-shadow profile
counters and checks equality of the resulting door counts at every
occupancy and every door.

As an independent regression of formula (1), it checks the full
coefficient/door factorization on both orientations at the first stable
extension:

```text
near: L=5 -> 6,    1,152 coefficient/door/orientation cells;
foot: L=4 -> 5,      512 coefficient/door/orientation cells.
```

All checks pass.

## 5. Artifacts

- verifier:
  `experiments/op-invariance/tq_problem_c_silent_top_families.py`;
- exact tables:
  `data/op-invariance/tq_problem_c_silent_top_families.json`;
- summary:
  `results/op-invariance/tq_problem_c_silent_top_families.md`;
- shared uncapped trajectory engine and unit tests:
  `lib/python/subcat/tq_exact_allfail.py`,
  `lib/python/subcat/test_tq_exact_allfail.py`.

The earlier exact atom
`2026-07-29-075409-first-exact-coupled-exchange-atom.md` identifies the
single exchange-ideal generator behind each of the two `L=3` cells.  The
present theorem propagates the resulting door equality by a structural
factorization; it does not claim that every higher profile difference is a
single generator.

## Canonical implications

- Problem C is proved for two genuinely coupled, all-length two-chain
  families.
- The silent-top lemma is a reusable stabilization theorem: any coupled
  family whose selected arrows eventually avoid a growing chain top reduces
  to finitely many exact base cells.
- The remaining coupled problem concerns orbit choices whose support moves
  with the growing boundary, simultaneous unbounded orbit sets, and general
  multi-block interactions.
