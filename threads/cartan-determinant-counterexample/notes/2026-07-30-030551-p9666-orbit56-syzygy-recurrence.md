# P9666 homogeneous orbit 56 is recurrence-closed

Date: 2026-07-30T03:05:51+09:00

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
`P9666_ORBIT56_HOMOGENEOUS_SIGNATURE` in
`lib/cartan_campaign/known.py`. Its minimal homogeneous relation dimensions
are

```text
((0,0),(5,4),(0,0),(0,0),(0,0),(0,0),(0,1),(1,0),(0,0)),
```

and it has 40 filtered-tail coordinates. Exactly `2^21` of the `2^40`
assignments preserve the prescribed dimension-36 radical profile.

For every flat completion `A`, the right module

```text
dim M=(1,1),  x0=0, x1=1,  y0=y1=y2=y3=0
```

is a direct summand of `Omega_A^2(M)`. Hence Claim 44 gives
`pd_A(M)=infinity`; every raw assignment is either outside the profile or
defines an algebra of infinite global dimension.

## Flat family

Flatness is linear through degree six. The degree-seven residual depends on
17 active parameters and has rank distribution

```text
rank 10:    256
rank 11:  6,656
rank 12: 38,656
rank 13: 85,504.
```

The 256 rank-10 points form an explicit quadratic graph on eight inputs.
Its inactive kernel has dimension nine, giving exactly `2^17` lower flat
tails. Exact polynomial rank cores in degrees eight and nine both have
constant target rank on all 256 assignments that they see; all four new
degree-eight tail coordinates are free. Thus the complete flat family has
dimension `8+9+4=21`.

## Exact filtered-action cover

The homogeneous stabilizer and all degree-three and degree-five arrow lifts
give 28 exact generators on the lower `2^17` chart. Their action has two
components, each of size `65,536`, with representative tails `0` and
`66052`.

The eight degree-seven lifts act uniformly on the four top coordinates by
translations

```text
4, 0, 0, 0, 8, 0, 4, 2.
```

Their translation span has rank three, hence two residual top classes. The
same translations and two size-eight top components were checked over both
lower representatives. Consequently

```text
0, 2^36, 66052, 66052 xor 2^36
```

form an exact four-point over-transversal. Each cell has set-theoretic weight
`2^19`, and the four cells cover all `2^21` flat tails. This is a coverage
statement: it does not assert that the four points are distinct under the
full filtered-arrow group.

All 36 filtered-action generators—two homogeneous, 14 degree-three, 12
degree-five, and eight degree-seven—fix the displayed coordinate module.
Thus recurrence on the over-transversal transports to the whole flat family.

## QPA recurrence calculation

The source-faithful Rust QPA port, through its Python binding, computed the
first two syzygies and the composition pairing

```text
Hom_A(M,Omega_A^2(M)) x Hom_A(Omega_A^2(M),M) -> End_A(M)
```

at all four points. Every quotient had dimension 36, and every point gave

```text
dim Omega(M)=(7,8)
dim Omega^2(M)=(10,11)
Hom dimensions=(1,2)
coordinate rank triple=(9,9,19)
composition-pairing rank=1.
```

Since `End_A(M)=GF(2)`, the nonzero composite is the identity and splits
`M` off `Omega_A^2(M)`.

The maintained program, exact command, software versions, and local output
manifest are recorded in
[`p9666-orbit56-syzygy-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit56-syzygy-recurrence.md).

## Implementation consequence

The public minimal-relation reconstruction formerly materialized large
ambient path-space nullspaces before selecting a small quotient complement.
The equivalent dual-coordinate construction works directly in the universal
quotient-dual layer and reproduced all 18 degree/start components exactly.
Presentation schema `v19` uses the new reconstruction and admits the exact
orbit fingerprint before ideal-template or tail work.

## Canonical implications

- Strengthen Claim 56 from the first P9666 orbit to these two exact
  homogeneous orbits.
- Register the orbit-56 closure in presentation schema `v19`.
- Keep the other 73 P9666 homogeneous orbits and the rest of the
  dimension-36 box open.
