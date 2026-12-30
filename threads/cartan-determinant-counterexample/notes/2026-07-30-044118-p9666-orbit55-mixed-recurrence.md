# P9666 homogeneous orbit 55 has a mixed-depth recurrence

Date: 2026-07-30T04:41:18+09:00

Agent: codex

Status: verified-computationally

## Exact scope and conclusion

Work over `GF(2)`, with left-to-right path multiplication and right modules.
Consider

```text
D36-S042-(2,4)-P9666
Cartan ((8,9),(9,10))
arrows (2,4)
layers ((2,4),(3,4),(3,2),(2,2),(2,2),(2,2),(2,1),(0,1)).
```

Fix the homogeneous arrow-change orbit whose exact quotient-dual signature is
`P9666_ORBIT55_HOMOGENEOUS_SIGNATURE` in
`lib/cartan_campaign/known.py`. It has 40 filtered-tail coordinates.
Exactly `2^22` of the `2^40` assignments preserve the prescribed
dimension-36 radical profile.

Let `M_x0` be the right module

```text
dim M_x0=(1,1),  x0=1, x1=0,  y0=y1=y2=y3=0.
```

For every flat completion `A`, there is a depth
`d=d(A) in {2,3}` such that

```text
M_x0 | Omega_A^d(M_x0).
```

Claim 44 therefore gives `pd_A(M_x0)=infinity`. Every raw assignment is
either outside the profile or defines an algebra of infinite global
dimension.

## Flat family and filtered-action cover

At degree seven, the 26-parameter input splits into a 16-dimensional active
core and a ten-dimensional inactive kernel. The exact residual-rank
distribution is

```text
rank 10:    256
rank 11:  4,352
rank 12: 16,896
rank 13: 44,032.
```

The 256 rank-10 states form an explicit quadratic graph on eight inputs,
giving `2^18` flat prefixes. Exact degree-eight and degree-nine rank cores
impose no further condition, and all four new top coordinates are free.
Thus the complete flat locus has `2^22` points.

The 28 filtered-action generators below degree seven have four components
of size `2^16`, represented by tails

```text
0, 24592, 67371008, 67395600.
```

The eight degree-seven lifts act on the four top coordinates by translations

```text
0, 0, 0, 8, 2, 8, 0, 1
```

of rank three. Each lower fiber therefore has two residual top classes, and
the eight representative tails are

```text
0, 274877906944,
24592, 274877931536,
67371008, 274945277952,
67395600, 274945302544.
```

Each set-theoretic cell has weight `2^19`, so these cells cover all
`2^22` flat tails. This does not assert that the eight points are distinct
under the complete filtered-arrow group. All 36 filtered-action generators
fix `M_x0`.

## Mixed-depth QPA recurrence

The first four representatives give

```text
dim Omega(M_x0)=(7,8)
dim Omega^2(M_x0)=(10,11)
Hom dimensions at Omega^2=(3,3)
coordinate rank triple=(7,8,17)
composition-pairing rank=2.
```

Thus `M_x0 | Omega^2(M_x0)` on their four cells. At the last four
representatives the depth-two Hom dimensions are `(1,2)` and the pairing
rank is zero. Continuing one step gives

```text
projective cover of Omega^2: (25,28)
dim Omega^3(M_x0)=(15,17)
Hom dimensions at Omega^3=(3,4)
composition-pairing rank=1.
```

Thus `M_x0 | Omega^3(M_x0)` on the remaining cells. The source-faithful
Rust QPA port through its Python binding checked both the composition
pairing and its direct-summand operation, including a fresh standardized
recurrence replay at every representative.

The good/bad lower-action split is the invariant tail `67371008`, which is
supported on two relation tails with the same degree-six path. It raises the
depth-two backward constraint rank by one for the `x1`-coordinate module
used in Claim 58. This is the sharp orbit-55 case of that theorem: its
depth-two coordinate recurrence is genuinely destroyed on half the family.
The `x0`-coordinate module used for the complete certificate likewise loses
its depth-two recurrence there, but reappears one syzygy later.

The maintained program, exact commands, software versions, and local output
manifest are recorded in
[`p9666-orbit55-mixed-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit55-mixed-recurrence.md).

## Canonical implications

- Strengthen Claim 56 by adding this exact mixed-depth homogeneous orbit.
- Register the orbit-55 closure in presentation schema `v19`.
- Use the invariant-tail depth shift as the next discriminator for related
  P9666 homogeneous orbits.
