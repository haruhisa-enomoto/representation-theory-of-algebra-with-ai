# Rank-two terminal-Loewy support

Date: 2026-07-26T23:02:01+09:00
Agent: codex
Status: proved/agent; fixed-cover implementation benchmark verified

## Outcome

For a nonsemisimple rank-two algebra of finite global dimension, the two
projective Loewy lengths are strict on each module side. The shorter
projectives determine the unique possible support of the top Ext matrix.
This fixes which simple attains the global dimension on each side, forces
the other two projective dimensions to be smaller, and forces every
terminal Betti vector to avoid the longer projective.

On the current dimension-27 Profile/Route-1 fixture, the theorem reduces the
raw terminal-degree cover from `74` to `13` tuples per numerical profile,
the constructed integer systems from `4,081` to `2,202`, and wall time from
`37.191` to `27.460` seconds without changing the `59` survivors.

## Terminal projectives avoid a Loewy maximum

Let

```text
0 -> Q_d -> Q_(d-1) -> ... -> Q_0 -> M -> 0
```

be a finite minimal projective resolution with `d>0`. The last differential
is injective and its image lies in `rad Q_(d-1)`.

Let `L` be the maximum Loewy length of an indecomposable projective on this
module side. If a projective `P` of Loewy length `L` occurred in `Q_d`, the
restriction

```text
P -> rad Q_(d-1)
```

would be injective. But

```text
J^(L-1)P != 0,
J^(L-1)rad Q_(d-1) subset J^L Q_(d-1)=0,
```

a contradiction. Thus every terminal Betti vector is supported only on
projectives of nonmaximal Loewy length.

## Unique top Ext support in rank two

Let `A` be nonsemisimple with two simples and finite global dimension `g`.
Claim 8 applied to `A` and `A^op` shows that neither module side can have
equal projective Loewy lengths. Let

```text
l = index of the shorter left projective,
r = index of the shorter right projective.
```

Write `B_g^L` and `B_g^R` for the two terminal Betti matrices. The preceding
argument gives

```text
supp B_g^L subset {0,1} x {l},
supp B_g^R subset {0,1} x {r}.
```

Ext transpose says

```text
B_g^L=(B_g^R)^T.
```

Since `g` is the global dimension, this matrix is nonzero. Therefore

```text
supp Ext_A^g(-,-)=supp B_g^L={(r,l)}.              (1)
```

Consequently the left simple `S_r` and the right simple `T_l` have
projective dimension exactly `g`; the other simple on each side has
projective dimension strictly below `g`.

## Exact terminal-degree cover

In the determinant-minus-one rank-two branch, Claim 10 gives projective
dimension at least three for every left and right simple. If the global
dimension is `g`, equation (1) fixes two entries of the four-entry terminal
tuple at `g`; the remaining two entries independently range from `3` to
`g-1`. Hence, for a certified global-dimension floor `g_0` and search bound
`G`, the exact tuple count is

```text
sum_(g=g_0)^G (g-3)^2.                              (2)
```

For the current dimension-27 fixture, `g_0=5` and `G=6`, so (2) gives

```text
84 Claim-10/common-maximum tuples
 -> 74 after the dimension-wide global-dimension floor
 -> 13 terminal-Loewy-supported tuples.
```

Only ten individual side/simple/degree systems can occur: degrees `5,6`
for each forced-maximum simple and degrees `3,4,5` for each other simple.
The implementation also records the explicit zero bound on the longer
projective in every terminal Betti vector. This bound is already a
consequence of the all-tail terminal injection constraints, but stating it
directly makes the exact prescreen cheaper.

## Fixed-cover benchmark

Scope:

```text
field GF(2), rank 2, algebra dimension 27, gldim<=6,
all 1,142 profiles with a one- or two-arrow direction.
```

| Measure | Before terminal support | After |
|---|---:|---:|
| Constructed numerical systems | 4,081 | 2,202 |
| Exact interval/gcd rejections | 1,810 | 607 |
| GLPK calls | 2,271 | 1,595 |
| CBC audits | 1,234 | 894 |
| Route-1 survivors | 59 | 59 |
| Wall time | 37.191 s | 27.460 s |

The unchanged outcome partition is

```text
153 solver-closed,
248 overlap-infeasible,
44 general filtered-rank splits,
35 Betti-floor/overlap closures,
59 survivors,
319 uniform-Loewy closures,
284 unique-arrow top-window closures.
```

Only the Profile/Route-1 lane was run. No presentation or QPA stage changed.

## Implementation

- `lib/cartan_rank_two/gldim_four.py` exposes the rank-two terminal-Loewy
  support certificate; despite the historical module name, the certificate
  applies at arbitrary finite global dimension.
- `lib/cartan_campaign/route1.py` constructs only terminal degrees appearing
  in (2), filters coupled tuples by the forced maximum locations, and adds
  the terminal longer-projective zero bound.
- Cached uniform-Loewy closures now validate both module-side Loewy orders.

## Canonical implications

- Add the arbitrary-global-dimension support theorem as Claim 44.
- Make terminal-Loewy support a standard pre-solver Route-1 restriction.
- Retain the same fixed dimension-27 benchmark cover; it still exercises
  individual and Ext-coupled numerical feasibility.
