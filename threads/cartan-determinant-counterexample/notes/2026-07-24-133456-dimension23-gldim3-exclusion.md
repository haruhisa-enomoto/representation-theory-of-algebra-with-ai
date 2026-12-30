# Dimension-23 exclusion at global dimension at most three

Date: 2026-07-24T13:34:56+09:00
Agent: codex, with independent arithmetic audits by `dim16_residual_cost`
and `dim21_independent_math`
Status: proved/agent, with exact Cartan arithmetic verified computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `23`, Cartan determinant `-1`, and global
dimension at most three. Equivalently, every such algebra has

```text
gldim(A)>3.
```

This does not assert infinite global dimension.

## Complete Cartan and arrow frontier

For

```text
C=[[a,b],[c,d]],       a+b+c+d=23,       ad-bc=-1,
```

put `r=a+b` and `t=c+d=23-r`. The determinant equation becomes

```text
at-rc=-1.
```

Because `23` is prime, this has one positive-entry solution for every
`r=2,...,21`: twenty labeled matrices. They form five orbits under
opposition and simultaneous vertex interchange, represented by

```text
[[1,1],[11,10]], [[1,2],[7,13]], [[1,3],[5,14]],
[[3,2],[11,7]],  [[3,4],[7,9]].
```

The three representatives with diagonal entry one admit no Claim-14 arrow
pair. The remaining normalized frontiers are

```text
C=[[3,2],[11,7]]: (m,n)=(4,1),(5,1),...,(10,1);

C=[[3,4],[7,9]]:  m in {3,4,5,6}, n in {2,3}.
```

There are fifteen arrow pairs in total.

## Uniform coarse Betti contradiction

Both surviving Cartan matrices have minimum diagonal entry three, so their
common even radical-layer budget is

```text
mu=min(a-1,d-1)=2.
```

Consider either orientation. Let `s` be its off-diagonal Cartan budget and
`u` its arrow count. Claim 14's `J^4!=0` consequence gives

```text
u<s.                                                    (1)
```

Since `det C=-1`, the corresponding off-diagonal entry of `C^(-T)` is
exactly `s`. The left-simple Euler identity at `gldim<=3` therefore requires

```text
B2_off>=u+s.                                            (2)
```

The higher odd layers have total dimension `s-u`. Summed first/last
deletion capacity gives

```text
B2_off<=u*mu-(s-u)=3u-s.                               (3)
```

Compatibility of (2) and (3) would imply `u>=s`, contradicting (1). Thus
all fifteen arrow pairs force global dimension greater than three. No
radical-layer profile enumeration is needed.

## Exact arithmetic record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim3-frontier.py > data/cartan-determinant-counterexample/rank-two-dimension23-gldim3-frontier.json
```

The run used Python `3.12.11` and the maintained Cartan-frontier and coarse
Betti libraries. It checks the twenty labeled matrices, five full symmetry
orbits, two Claim-14 orbits, all fifteen arrow pairs, and every strict Betti
deficit. No QPA or field-specific computation is used.

Evidence:

- `rank-two-dimension23-gldim3-frontier.json`
- [`rank-two-dimension23-gldim3-frontier.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension23-gldim3-frontier.py)
- [`frontier.py`](../../../lib/cartan_rank_two/frontier.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- Close the complete split-basic rank-two dimension-23 frontier at
  `gldim<=3` over every field.
- Do not enumerate its radical-layer profiles or finite-field
  presentations; the profile-free contradiction is exhaustive.
- Dimension 24 is the next arithmetic pilot and the first currently known
  dimension with a nonempty coarse remainder.
