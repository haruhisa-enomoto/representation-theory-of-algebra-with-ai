Date: 2026-07-29T07:54:09+09:00
Agent: Codex
Type: exact computation and exchange proof
Strand: universal OP / Problem C
Status: verified-computationally for the complete stated finite scope
Campaign: universal OP resolution

# The first exact coupled exchange atom

## Result

Consider the two-chain core shape

```text
(2,3)|(),
tau(1)=0, tau(3)=2, tau(4)=3,
Z=(1,3,4).
```

Number the relevant `psi`-orbits as in `build_model((2,3),())`:

```text
O_0={(0,3),(1,4),(2,0),(3,1)},
O_1={(0,4),(3,0),(4,1)},
O_2={(0,2),(1,3),(2,1)},
O_3={(2,4),(3,2),(4,3)}.
```

For each of the genuinely coupled choices

```text
b=3: O_0 union O_1,
b=5: O_0 union O_2,
```

the exact Problem-C door identity holds:

```text
N_M(U,s)=N_(M^rev)(U,s)
```

for every one of the eight doors `U subseteq Z` and all
`s=0,...,5`.

This is the first exact upgrade of a coupled cell for which the earlier
exhaustion ruled out every vertex-relabeling explanation.  It does not prove
the unrestricted coupled-block Problem C.

## Exact trajectory certificate

The artifact

```text
experiments/op-invariance/tq_problem_c_first_exact_exchange.py
```

enumerates all `32` core occupancies.  For every occupied nonprojective
source it evolves the defining all-fail recurrence over the integers.  Its
state is the ordered pair of consecutive vectors.  The run ends only upon:

1. a projective hit;
2. the zero vector; or
3. exact repetition of the ordered state pair, which certifies a genuinely
   nonterminating periodic run.

There is no iteration cutoff.  In each orientation and b-cell there are
`48` source/occupancy trajectories.  Their complete outcome counts are

| b | orientation | exits | deaths | cycles | largest terminal/repeat step | periods |
|---:|---|---:|---:|---:|---:|---|
| 3 | forward | 18 | 20 | 10 | 5 | 2 |
| 3 | reverse | 20 | 20 | 8 | 5 | 2 |
| 5 | forward | 20 | 20 | 8 | 5 | 2 |
| 5 | reverse | 18 | 20 | 10 | 5 | 2 |

Thus every trajectory in the stated scope is resolved exactly, including
the nonterminating ones.

## The aggregate exchange

Index subsets of `Z` by three-bit masks.  Put

```text
f_X(U)=[X cap U != empty].
```

For an occupancy `D`, remove shadows belonging to exiting sources, retain
the inclusion-minimal shadows of the remaining sources, and write

```text
g_(X_1,...,X_r)=product_i f_(X_i)
```

for its door-hit function.  The forward and reverse profile counters agree
termwise in occupancies `s=0,1,2,5`.

For each of `s=3,4`, their signed difference at `b=3` is exactly

```text
g_(3)+g_(2,5)-g_(2)-g_(3,5)
  = f_3+f_2 f_5-f_2-f_3 f_5
  = (f_3-f_2)(1-f_5).
```

Now `3 triangle 2=1 subseteq 5`.  If `f_5(U)=0`, then `U` is disjoint
from mask `5`, hence it cannot distinguish masks `3` and `2`; therefore
`f_3(U)=f_2(U)`.  The displayed difference vanishes for every door.

Similarly, for each of `s=3,4`, the signed difference at `b=5` is

```text
g_(4)+g_(3,5)-g_(5)-g_(3,4)
  = f_4+f_3 f_5-f_5-f_3 f_4
  = (f_4-f_5)(1-f_3).
```

Here `4 triangle 5=1 subseteq 3`, so this also vanishes for every door.
These are single generators of the exchange ideal proposed in Problem C,
not merely arbitrary cancellations among the eight evaluated door values.

## Artifacts and scope

- machine-readable exact tables:
  `data/op-invariance/tq_problem_c_first_exact_exchange.json`;
- human-readable summary:
  `results/op-invariance/tq_problem_c_first_exact_exchange.md`;
- verifier:
  `experiments/op-invariance/tq_problem_c_first_exact_exchange.py`.

The verifier asserts the complete profile counters, the two signed
four-term differences, the symmetric-difference containments, and zero
door-count difference at all `2 * 6 * 8=96` `(b,s,U)` cells.

## Canonical implications

- The two minimal no-relabeling coupled cells are now exact, uncapped
  `verified-computationally` results rather than consequences of the earlier
  cap-600 census.
- In both cells the entire orientation discrepancy is one exchange-ideal
  generator, providing a precise local target for a uniform dynamical
  exchange theorem.
- General Problem C remains open.
