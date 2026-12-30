# Rank-two Betti capacities, corrected Route-1 sides, and flag fibers

Date: 2026-07-27T13:45:33+09:00

Agent: codex

Status: proved/agent; benchmark comparisons verified-computationally over the
stated binary finite covers

## Result

The strict second-syzygy filtration gives upper as well as lower bounds on
degree-two Betti multiplicities.  These upper bounds add four exact closures
to the complete dimension-27, `G<=7`, one/two-arrow Route-1 cover.  The audit
also exposed and corrected an old module-side attachment error: a Route-1
`left` matrix system uses the strict-kernel certificate computed on right
modules, and a Route-1 `right` system uses the left-module certificate.

Independently, the homogeneous quotient-flag enumerator now takes diagonal
product orbits by an exact primary-orbit/stabilizer-fiber decomposition and
uses rank-only formulas when only minimal-relation dimensions are needed.
Both changes preserve the complete P25 orbit census.

## Filtered outgoing-arrow capacity

Fix one module side and put `K_s=Omega^2(S_s)`.  For a vertex `j`, write

```text
d_n(s,j) = dim gr_n(K_s e_j),
t_n(s,j) = a_j dim gr_n(K_s e_(1-j)),
```

where `a_j` is the number of arrows leaving `j`.  Multiplication by all
arrows leaving `j` is a strict filtered map from `K_s e_j` to the sum of the
opposite vertex components.  Hence its rank is at most

```text
kappa(s,j)
  = min_l [
      sum_(n<l) d_n(s,j)
      + sum_(m>=l+1) t_m(s,j)
    ].
```

Its kernel is the `j`-part of the socle of `K_s`.  If
`beta_2(s,j)>kappa(s,j)`, this kernel cannot be contained in
`rad(K_s)e_j`; therefore `S_j` is a direct summand of `K_s`.

Finite projective dimension consequently requires

```text
beta_2(s,s) <= kappa(s,s)                         (s=0,1)
```

and, separately on each fixed module side,

```text
beta_2(0,1) <= kappa(0,1)
or
beta_2(1,0) <= kappa(1,0).
```

Indeed, violating a self bound gives a loop
`S_s | Omega^2(S_s)`, while violating both cross bounds gives the same-side
two-cycle
`S_1 | Omega^2(S_0)` and `S_0 | Omega^2(S_1)`.

The runner adds the two self bounds directly to the individual filtration
systems.  It encodes each cross alternative in the coupled system with one
binary selector.  A miss is only a necessary-condition miss and has no
closing force.

## Corrected side convention

The radical-layer profile is stored by source projectives, while Route 1's
matrix labels follow the Ext-transpose convention.  Thus the correct map is

```text
Route-1 left  <- strict-kernel right
Route-1 right <- strict-kernel left.
```

The same correction applies to the pre-existing degree-two Betti floors.
Their abstract theorem and numerical floor formulas remain valid, but the
Route-1 numerical conclusions in
[`2026-07-26-224822-rank-two-betti-floors-and-exact-prescreen.md`](2026-07-26-224822-rank-two-betti-floors-and-exact-prescreen.md)
were attached to the wrong systems and are superseded here.  Route-1 schema
v3 records the corrected capacities.  Numerical closures in schemas v1 and
v2 are regenerated; independently recomputable structural closures remain
reusable.

## Complete D27/G7 comparison

The fixed population is every one/two-arrow profile in the complete
dimension-27 census, over `GF(2)`, with global dimension bounded by seven:
`1,142` profiles.  Both measurements used

```text
/usr/bin/time -v tools/benchmark_cartan_route1_frontier.sh --output RUN.json
```

on Linux/WSL2 with an Intel i5-13500, Python 3.12.11, GLPK, and persistent
Z3 5.0.0 `QF_LIA` infeasibility audits.  The control additionally passed
`--pre-betti-capacity`.

| Measurement | Without `kappa` | With `kappa` |
|---|---:|---:|
| External wall | 51.28 s | 51.31 s |
| Route-1 screen | 46.232 s | 46.222 s |
| Prescreen calls | 4,046 | 4,035 |
| Prescreen infeasible | 1,003 | 1,051 |
| GLPK calls | 3,043 | 2,984 |
| Exact Z3 audits | 1,331 | 1,288 |
| Survivors | 157 | 153 |

The four new exact closures are

```text
D27-S005-(3,1)-P64
D27-S005-(3,1)-P67
D27-S007-(4,1)-P157
D27-S007-(4,1)-P171.
```

The cross disjunction adds no further closure on this cover.  The gain is
therefore mathematically real and solver-reducing, but wall-time neutral on
the present fixture.

## Exact flag-fiber enumeration

For a finite group `G` acting diagonally on `X_0 x X_1`, choose
representatives `x` of `G\X_0` and then representatives `y` of
`G_x\X_1`.  The pairs `(x,y)` are exactly one representative of each
`G`-orbit, and their stabilizer is `(G_x)_y`.  Applying this recursively to
the two endpoint subspace choices avoids materializing their Cartesian
product while retaining exact orbit weights and stabilizer generators.

The P25 regression recovers the historical census exactly:

| Degree | Orbits | Raw flags | Local choices inspected |
|---|---:|---:|---:|
| 2 | 590 | 423,801 | 423,801 |
| 3 | 906 | 391,125 | 5,637 |
| 4 | 1,387 | 834,939 | 5,043 |

When only the next universal dimension is needed, the implementation uses

```text
dim(R intersect L)=dim R+dim L-dim(R+L)
```

instead of constructing the intersection.  In the P25 parent-partition
micro-audit, that change reduced the partition step from about `0.498` to
`0.074` seconds and the small enclosing pipeline from about `1.139` to
`0.777` seconds.  These timings are diagnostic rather than a benchmark
frontier.

## Rejected higher-degree shortcut

A tempting transfer of higher-degree minimal-relation profiles through a
filtered arrow deletion is unsound.  Over `GF(2)`, take arrows
`a,x:0->1`, `b,y:1->0` and

```text
I=(ab+xyxy, ba+yxyx, R^6).
```

The degree-five combination
`ayxyx-xyxya` lies in `RI+IR`.  After setting `b=0`, its associated-graded
class survives although it is not generated by
`R gr(I)+gr(I) R`; new higher-degree minimal generators can appear.
Accordingly, only the proved degree-two transfer is used.  A tested
homogeneous-incidence lookahead strengthened 128 of 986 P25 component bounds
but produced no additional prefix closure, so it was not added to production.

## Validation

The capacity formulas, side conversion, selector disjunction, cache
reconstruction, fiber enumeration, exact P25 stage counts, and rank-only
dimension formulas are covered by the focused Python test suite.  The
corrected benchmark and its no-capacity control are preserved in the current
Route-1 benchmark record.

## Canonical implications

- Strengthen Claim 43 by adding the exact `kappa` self bounds and same-side
  cross disjunction.
- Use Route-1 schema v3 and invalidate old numerical Route-1 closures rather
  than reusing their wrong-side Betti data.
- Keep product-orbit fibers and rank-only parent calculations as the
  maintained homogeneous-cover implementation.
- Do not promote higher-degree filtered-profile transfer or the ineffective
  P25 incidence lookahead into the runner.
