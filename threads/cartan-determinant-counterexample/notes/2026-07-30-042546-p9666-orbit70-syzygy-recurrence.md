# P9666 homogeneous orbit 70 is recurrence-closed

Date: 2026-07-30T04:25:46+09:00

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
`P9666_ORBIT70_HOMOGENEOUS_SIGNATURE` in
`lib/cartan_campaign/known.py`. It has 40 filtered-tail coordinates.
Exactly `2^21` of the `2^40` assignments preserve the prescribed
dimension-36 radical profile.

For every flat completion `A`, the right module

```text
dim M=(1,1),  x0=0, x1=1,  y0=y1=y2=y3=0
```

is a direct summand of `Omega_A^2(M)`. Hence Claim 44 gives
`pd_A(M)=infinity`; every raw assignment is either outside the profile or
defines an algebra of infinite global dimension.

## Flat family and filtered-action cover

The degree-seven flatness residual has the same exact rank distribution as
orbit 56:

```text
rank 10:    256
rank 11:  6,656
rank 12: 38,656
rank 13: 85,504.
```

Its 256 rank-10 points form an explicit quadratic graph on eight inputs.
Nine inactive parameters and four free degree-eight parameters give the
complete `2^21`-point flat family; exact degree-eight and degree-nine rank
cores add no further equation.

The 27 lower filtered-action generators have two components of size
`65,536`, represented by tails `0` and `16900`. The eight degree-seven
lifts induce top translations

```text
2, 0, 0, 0, 4, 0, 2, 1
```

of rank three on four top coordinates. Their action has two size-eight
components over each lower representative. A degree argument shows that
these translations are independent of the lower tail: only degree-two
leaders contribute in degree eight, while every higher leader or tail moves
above the degree-nine cutoff. Consequently

```text
0, 2^39, 16900, 16900 xor 2^39
```

form an exact four-point over-transversal, with set-theoretic cell weight
`2^19`. This is a coverage statement, not a claim that the four points are
distinct under the complete filtered-arrow group.

All 35 filtered-action generators—one homogeneous, 14 degree-three, 12
degree-five, and eight degree-seven—fix the displayed coordinate module.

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
`M` off `Omega_A^2(M)`. Module preservation transports the splitting to
the complete flat family.

The maintained program, exact command, software versions, and local output
manifest are recorded in
[`p9666-orbit70-syzygy-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit70-syzygy-recurrence.md).

## Canonical implications

- Strengthen Claim 56 by adding this exact homogeneous orbit.
- Register the orbit-70 closure in presentation schema `v19`.
- Retain a four-point over-transversal in the certificate without claiming a
  minimal full-action orbit count.
