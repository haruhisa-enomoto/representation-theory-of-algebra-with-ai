# Dimension-21 exclusion at global dimension at most three

Date: 2026-07-24T13:07:21+09:00
Agent: codex, with independent audits by `dim21_arithmetic_pilot` and
`dim21_independent_math`
Status: proved/agent, with exact Cartan arithmetic verified computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `21`, Cartan determinant `-1`, and global
dimension at most three. Equivalently, every such algebra has

```text
gldim(A)>3.
```

This does not assert infinite global dimension.

## Complete Cartan frontier

Write the repository Cartan matrix as

```text
C=[[a,b],[c,d]],       a+b+c+d=21,       ad-bc=-1.
```

All four entries are positive. Put `r=a+b` and `t=c+d=21-r`. Then

```text
at-rc=-1.
```

Thus `gcd(r,t)=gcd(r,21)=1`. Conversely, for every
`r in {2,...,19}` coprime to `21`, this equation has exactly one solution
with `1<=a<r` and `1<=c<t`. There are ten labeled matrices. Under opposition
and simultaneous vertex interchange they form the three orbits represented
by

```text
[[1,1],[10,9]],       [[3,1],[13,4]],       [[3,5],[5,8]].
```

Claim 14 forces both arrow counts to be positive and strictly smaller than
the corresponding off-diagonal Cartan entries. The strictness follows from
`J^4!=0`: if one arrow layer exhausted its off-diagonal corner, the
corresponding degree-three layer would vanish, and the `1+3` and `3+1`
factorizations would make both degree-four layers vanish. The first two
Cartan orbits therefore admit no arrow pair.

For the remaining representative

```text
C=[[3,5],[5,8]],
```

the eight left/right second-syzygy inequalities of claim 14 give

```text
m,n in {2,3,4}.
```

Up to opposition, the six arrow pairs are

```text
(2,2), (3,2), (4,2), (3,3), (4,3), (4,4).
```

## Betti lower bounds

Use left-simple resolutions, with `B_r(i,j)` the multiplicity of
projective `P_j` in homological degree `r` for simple `S_i`. Here

```text
C^(-T)=[[-8,5],[5,-3]],       B_1=[[0,m],[n,0]].
```

If `gldim(A)<=3`, the Euler identity

```text
(I-B_1+B_2-B_3) C^T=I
```

gives

```text
B_2-B_3=[[-9,m+5],[n+5,-4]].
```

Since `B_3` is entrywise nonnegative,

```text
B2_01>=m+5,       B2_10>=n+5.                 (1)
```

## Coarse minimal-relation capacity

Let `h_(e,i)` be the source-indexed degree-`e` radical-layer dimension. The
two diagonal radical budgets are

```text
sum_(even e>=2) h_(e,0)=2,
sum_(even e>=2) h_(e,1)=7,
```

and both off-diagonal totals are five. Initial-degree filtration of the
minimal-relation space and first/last deletion give, for an orientation with
`r` arrows,

```text
B2_off
 <= sum_(even e>=2) (r min(h_(e,0),h_(e,1))-h_(e+1,i)).
```

The common even-layer sum is at most `min(2,7)=2`, while the higher odd
layers in that orientation have total dimension `5-r`. Hence

```text
B2_off <= 2r-(5-r)=3r-5.                      (2)
```

Combining (1) and (2) would require

```text
r+5 <= 3r-5,
```

so `r>=5`. This contradicts `r in {2,3,4}` in both orientations. Therefore
every dimension-21 case has global dimension greater than three.

## Exact arithmetic record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension21-gldim3-frontier.py > data/cartan-determinant-counterexample/rank-two-dimension21-gldim3-frontier.json
```

The run used Python `3.12.11`. It verifies the ten labeled matrices, their
three orbits, the unique Claim-14 orbit, its six normalized arrow pairs, and
the strict coarse Betti deficit for every pair. No field-specific or QPA
computation is used.

Evidence:

- `rank-two-dimension21-gldim3-frontier.json`
- [`rank-two-dimension21-gldim3-frontier.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension21-gldim3-frontier.py)
- [`frontier.py`](../../../lib/cartan_rank_two/frontier.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- Close the complete split-basic rank-two dimension-21 frontier at
  `gldim<=3` over every field.
- Do not enumerate its radical-layer profiles or finite-field presentations;
  the Cartan/Betti argument is already exhaustive.
- Reuse the maintained Cartan-frontier helper for subsequent dimensions.
