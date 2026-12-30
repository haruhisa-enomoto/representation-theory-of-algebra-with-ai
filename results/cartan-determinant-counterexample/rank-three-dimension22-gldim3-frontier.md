# Rank-three dimension-22 global-dimension-three exclusion

Date: 2026-07-24T22:11:47+09:00
Agent: codex, with independent arithmetic, census, symmetry, convention,
Betti-box, and implementation audit by `rank3_d22_theory_forecast`
Status: proved/agent (terminal-relay reduction);
verified-computationally (exact dimension-22 census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly three simple modules,

```text
dim_k A=22,       det C(A)=-1.
```

Then

```text
gldim(A)>3.
```

Together with Claims 96, 104, 107, and 109, this makes the
exactly-three-simple `gldim<=3` lane empty through dimension 22 over every
field. This is a strict bounded-global-dimension result, not a proof of
infinite global dimension or a nonsplit analogue.

## All-depth terminal relay

For a projective `P_v`, put

```text
T_p(t,v)=[J^p P_v:S_t],       T_0=C.
```

Suppose the simple `S_s` had a minimal resolution of length at most three,

```text
0 -> Q_3 -> Q_2 -> Q_1 -> Q_0 -> S_s -> 0,
Q_i=direct-sum_v P_v^b_i(v).
```

Euler gives

```text
b_3=b_2+sigma_s,       sigma=I-R-C^(-T).
```

Minimality and injectivity of the terminal differential give, for every
radical power `p` and target simple `t`,

```text
sum_v b_3(v)T_p(t,v)
  <= sum_v b_2(v)T_(p+1)(t,v).                  (1)
```

Indeed, the terminal map restricts to an injection
`J^pQ_3 -> J^(p+1)Q_2`. If `b_3=0`, exactness makes the preceding
differential injective and similarly gives

```text
sum_v b_2(v)T_p(t,v)
  <= sum_v R(s,v)T_(p+1)(t,v).                  (2)
```

The maintained base screen supplies an entrywise Betti box
`lower<=b_2<=upper`. The slack in (1) is

```text
F_(p,t)(b_2)
 =-sum_v b_2(v)(T_p-T_(p+1))(t,v)
  -sum_v sigma_s(v)T_p(t,v).
```

Since `T_p-T_(p+1)` is a radical-layer matrix with nonnegative entries,
every slack is coordinatewise nonincreasing in `b_2`. Consequently:

- if the lower vector fails (1), every candidate fails;
- if the lower vector passes and its `b_3` is nonzero, it is a remaining
  terminal candidate;
- if its `b_3` is zero, a nonzero terminal candidate exists exactly when
  some allowed one-coordinate increment of the lower vector passes (1);
- if no unit increment passes, the lower vector is the sole remaining
  candidate and (2) decides it.

Thus the lower-plus-unit algorithm is an exact feasibility decision for
these necessary injections over the complete Betti box. It is rank-generic
and field-independent.

## Exact pair census

The exact loopless strongly connected arithmetic stage gives

```text
Cartan weak compositions                              2,220,075
labeled determinant-minus-one Cartans                    16,146
labeled strongly connected Cartan/arrow pairs          3,664,848
two-sided nonnegative second-syzygy pairs              1,097,046
pairs with length-three radical capacity                 943,206
Cartan orbits                                                743
pair orbits                                               78,782.
```

The pair-orbit distribution is

```text
363*6 + 78,419*12 = 943,206,
```

so the canonical representatives recover the complete labeled pair set.

## Exact profile census

The 78,782 canonical pairs were divided by sorted index modulo eight. Pair
orbits are disjoint across strata, so their profile-orbit counts are
additive.

| Residue | Pairs | Fixed profiles | Profile orbits | Old survivors |
|---:|---:|---:|---:|---:|
| 0 | 9,848 | 81,558 | 81,337 | 208 |
| 1 | 9,848 | 79,367 | 79,235 | 212 |
| 2 | 9,848 | 81,582 | 81,153 | 224 |
| 3 | 9,848 | 84,163 | 84,055 | 152 |
| 4 | 9,848 | 80,771 | 80,627 | 218 |
| 5 | 9,848 | 81,224 | 81,118 | 153 |
| 6 | 9,847 | 80,768 | 80,639 | 193 |
| 7 | 9,847 | 82,104 | 81,956 | 138 |
| **Total** | **78,782** | **651,537** | **650,120** | **1,498** |

The fixed-pair screen partition is

```text
left Betti capacity failure                          640,556
left maximal-Loewy failure                            8,795
right maximal-Loewy failure                             681
not excluded                                           1,505.
```

The 1,505 fixed-pair occurrences collapse to 1,498 profile orbits on 506
pair orbits. Their full orbit checksum is

```text
3,107*6 + 647,013*12 = 7,782,798.
```

The previous depth-one terminal screen excludes 1,223 on the left and 124
on the right, leaving 151 profiles. The all-depth relay excludes every one
of the 1,498 old survivors already on the left:

```text
terminal all-depth failure                           1,297
zero-Q_3 Q_2-to-Q_1 relay failure                      201
survivors                                                0.
```

Among the former 151 depth-one survivors, the partition is `42+109`.

## Verification and implementation

The maintained program regenerates the pair frontier, processes the profile
frontier in eight bounded-memory strata, stores all 1,498 old survivors
with compact failure witnesses, and asserts every census and relay
partition.

- Program:
  [`rank-three-dimension22-gldim3-frontier.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension22-gldim3-frontier.py)
- Machine-readable result:
  `rank-three-dimension22-gldim3-frontier.json`
- Reusable relay:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension22-gldim3-frontier.py \
  --strata 8 \
  --output data/cartan-determinant-counterexample/rank-three-dimension22-gldim3-frontier.json
```

The canonical run took 1,167.33 seconds and peaked at 235,184 KiB RSS. A
standalone C++17 implementation independently reproduced every pair-stage
count and the full 78,782-representative set. Independent profile
regeneration reproduced all eight chunks, the 1,505-to-1,498 orbit
reduction, and the depth-one partition. Exhaustive enumeration of every
Betti box agreed per simple with the optimized relay on all 1,498 profiles.
Twelve focused library tests cover depth one, deeper radical powers, the
zero-third-Betti relay, and the passing-unit branch.

## Canonical implications

- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 22.
- Any exactly-three-simple split-basic determinant-minus-one algebra of
  global dimension at most three has dimension at least 23.
- Reuse the all-depth terminal relay before any presentation-level search.
- Dimension 23 is the next rank-three bounded-global-dimension-three target.
