# Correction: the first top-exact `D=4` frontier starts in dimension 108

Date: 2026-08-19T01:33:24+09:00

Agent: codex, with independent audits by `rank2_overlap_rigidity` and
`rank2_d4_realization`

Status: proved/agent

## Correction

The preceding note
[`2026-08-19-012530-the-first-top-exact-d4-delta-zero-frontier-starts-in-dimension-100.md`](2026-08-19-012530-the-first-top-exact-d4-delta-zero-frontier-starts-in-dimension-100.md)
correctly proves its selected-multiplication isomorphism and the exclusion
through dimension `96`.  Its assertion that dimension `100` is the first
remaining numerical frontier is false: it stopped before imposing a later
radical-power restriction of the same terminal injection.  That restriction
closes dimension `100`.  A separate filtered cubic-relation capacity closes
dimension `104`.

Thus the corrected first numerical frontier for this exact canonical branch
is dimension `108`, not dimension `100`.

## Standing notation

Retain all hypotheses and notation of the preceding note.  In particular,

```text
C(A)=C_n=[[n,n+1],[n+1,n+2]],       N=n+1,
p=2,       r=s=1,       Delta=0,
u>=q+2,    z=q-2,
lambda:e_dE^2e_a ~= e_aE^3e_a.
```

For the opposite terminal injection, let

```text
x_i = the active source radical layer in degree i,
X_t = sum_(j>=t, j congruent t mod 2) x_j,
z'  = dim e_dE^2e_d.
```

The quadratic floor is

```text
z'>=2q-v.                                             (1)
```

At every odd radical power `t`, the corresponding simple-coordinate
restriction of the terminal injection is

```text
N X_t+z' x_t <= (N+q)X_(t+1).                         (2)
```

The earlier depth-three inequality is the case `t=3`.

## Dimension 100 closes at radical power five

At `N=25`, the preceding note left exactly

```text
(q,u,v)=(9,11,10..12),(10,12,10..13),(11,13,12..14).
```

It also proved

```text
u=q+2,                 x_3=1.                         (3)
```

The remaining even and odd radical budgets are positive.  Since the radical
layers are generated in degree one, there can be no gap before a later
nonzero layer; hence

```text
x_4>=1,                 x_5>=1.                       (4)
```

The relevant tails consequently satisfy

```text
X_5=N-q-1,              X_6<=N-q-5.                  (5)
```

Apply (2) at `t=5` and use (4)--(5):

```text
z'
 <=(N+q)(N-q-5)-N(N-q-1)
 =N(q-4)-q(q+5).                                      (6)
```

For `N=25` and `q=9,10,11`, the right side is respectively

```text
-1,0,-1.
```

This contradicts (1), which is strictly positive in every listed prefix.
Therefore no dimension-`100` prefix is realizable.

## Filtered cubic-relation capacity

The appropriate off-diagonal space of raw length-three paths has dimension

```text
2q^2.
```

The two initial quadratic relation spaces have dimensions

```text
kappa_a=2q-u,                 kappa_d=2q-v.
```

Multiplication by the relevant outer-arrow spaces makes their combined
degree-three closure have dimension at most

```text
q(kappa_a+kappa_d).
```

There are `N+q` minimal off-diagonal relation classes in total.  Their new
cubic initial components can therefore remove at most another `N+q`
dimensions.  Passing to the cubic radical layer gives the characteristic-free
capacity inequality

```text
x_3 >= 2q^2-q[(2q-u)+(2q-v)]-(N+q).                  (7)
```

This uses only initial homogeneous components.  Arbitrary higher terms in the
relations are retained.

## Dimension 104 closes

At `N=26`, the depth-two, depth-three, selected-isomorphism, quadratic-floor,
and `t=5` inequalities leave only the following five integral rows:

| `q` | `u` | `v` | `z'` | forced `x_3` | lower bound from (7) |
|---:|---:|---:|---:|---:|---:|
| 9 | 11 | 12 | 6 | 2 | 10 |
| 10 | 12 | 12 | 8 | 2 | 4 |
| 10 | 12 | 13 | 7 | 2 | 14 |
| 10 | 12 | 13 | 8 | 2 | 14 |
| 11 | 13 | 14 | 8 | 2 | 18 |

Every row contradicts (7).  The integer classification and every entry of
the table were independently recomputed.  Hence dimension `104` is also
impossible.

## Correct first numerical boundary

The first solutions of the combined package occur at

```text
N=27,             n=26,             dim A=4N=108.    (8)
```

After forgetting `z'` and `x_3`, the ten coarse prefixes are

```text
(q,u,v)=
(8,10,10),
(9,11,9),(9,11,10),(9,11,11),
(10,12,10),(10,12,11),
(11,13,11),(11,13,12),
(12,14,12),(12,14,13).
```

There are `31` exact integral `(q,u,v,z',x_3)` prefixes.  These remain only
numerical necessary data.  The selected map `lambda` is still an isomorphism,
and `x_3` is either one or two.  The next realization attack should use the
full later-tail recurrence (2) together with the actual relation-overlap maps,
not enlarge a coefficient box.

The boundary is not an isolated small-number accident.  The fixed prefix

```text
(q,u,v,z,z',x_3)=(9,11,9,7,9,1)
```

passes every inequality used here for every `N>=27`.  Thus the scalar,
capacity, and first two active tail restrictions cannot by themselves close
the unbounded family.

## Evidence and audit

The `t=5` argument, orientation of (2), no-gap step, cubic capacity (7), the
five-row `N=26` classification, and the `N=27` boundary were independently
audited.  The finite arithmetic has exact counts

```text
N=25: 22 pre-t5 rows, 0 after t5;
N=26: 65 pre-t5/capacity rows, 5 pass t5, 24 pass (7), 0 pass both;
N=27: 31 pass the combined package.
```

The counts are audits of the displayed inequalities; the exclusions of
`N=25,26` are the cap-free proofs above.

## Canonical implications

- Correct Claim 57: exclude this branch through dimension `104` and place
  its first numerical frontier at dimension `108`.
- Retain the preceding note as evidence for the selected Yoneda isomorphism
  and the dimension-`96` exclusion, but not for its obsolete first-frontier
  sentence.
