# An opposite cubic line bounds both quartic layers

Date: 2026-07-28T05:24:58+09:00

Agent: codex, with an independent proof audit by `opposite_line_proof` and
an independent finite falsification and benchmark audit by
`opposite_line_falsify`

Status: proved/agent; verified-computationally for the stated finite checks
and benchmarks

## Statement

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field, let

```text
A subset X tensor Y,       C subset Y tensor X,
A intersect tau(C)=0,
```

and let

```text
E subset (A tensor X) intersect (X tensor C),
F subset (C tensor Y) intersect (Y tensor A).
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

If `p=dim X>=1` and `dim F=1`, then

```text
dim W0<=p-1,       dim W1<=p-1.
```

There is no restriction on `dim E`. In fact, the two compatibility
inclusions displayed for `F` are unnecessary for this conclusion: only the
fact that `F` is a line is used.

Consequently, for the quotient-dual radical layers of a split-basic
rank-two algebra of finite global dimension,

```text
h1(s)=p>=1,       h3(1-s)=1
```

forces

```text
h4(0),h4(1)<=p-1.
```

The statement is characteristic-free.

## First quartic component

Write `F=k f`. Since `W0 subset X tensor F`, its dimension is at most `p`.
Suppose equality held. Then

```text
X tensor F=W0 subset E tensor Y.
```

Choose a functional on the last `Y` factor whose contraction of `f` is a
nonzero tensor `g in Y tensor X`. Contracting the displayed inclusion gives

```text
X tensor g subset E.
```

The inclusion `E subset X tensor C` gives `g in C`. Write

```text
g=sum_i y_i tensor x_i
```

in an `X` basis. From `X tensor g subset E subset A tensor X`, contraction
on the final `X` factor gives `X tensor y_i subset A` for every `i`.
Therefore

```text
tau(g)=sum_i x_i tensor y_i in A.
```

This produces the nonzero tensor `tau(g)` in `A intersect tau(C)`, a
contradiction. Hence `dim W0<=p-1`.

## Second quartic component

Similarly, `W1 subset F tensor X` has dimension at most `p`. Equality would
give

```text
F tensor X subset Y tensor E.
```

Since `E subset A tensor X`, contraction on the final factor first gives
`f in Y tensor A`. Contract the first `Y` factor of `f` to a nonzero
`g in X tensor Y`. Then `g in A`, while the equality above and
`E subset X tensor C` give

```text
g tensor X subset X tensor C.
```

Writing `g=sum_i x_i tensor y_i` and contracting the first `X` factor shows
`y_i tensor X subset C` for every `i`; hence `tau(g) in C`. Thus
`0!=g in A intersect tau(C)`, again a contradiction. Therefore
`dim W1<=p-1`.

The proof uses no division, sign, scalar extension, or algebraic-closure
assumption. The transversality hypothesis is essential.

## Filtered-algebra bridge

For a split-basic loopless rank-two algebra, the quotient-dual radical
layers in the radical associated graded algebra are actual child subspaces:

```text
E subset (A tensor X) intersect (X tensor C),
F subset (C tensor Y) intersect (Y tensor A),
H4(0) subset W0,       H4(1) subset W1.
```

Claim 46 supplies `A intersect tau(C)=0` directly from finite global
dimension. This does not assume that the associated graded algebra itself
has finite global dimension, and filtered relation tails do not alter the
child inclusions.

## Exact runner impact

The new certificate is evaluated after the first Claim-53 contraction
screen and before the Claim-52-specific quartic screens. On the complete
binary D28/G6 one/two-arrow fixture, the paired result is:

| Quantity | Pre-line control | Production |
|---|---:|---:|
| profile screen | 21.161 s | 14.758 s |
| opposite-line closures | 0 | 154 |
| survivors | 158 | 122 |
| prescreen calls | 2,374 | 1,700 |
| solver calls | 1,809 | 1,305 |
| exact infeasibility audits | 680 | 476 |

The stage removes 36 numerical survivors and avoids 674 prescreens, 504
solver calls, and 204 exact audits. Its 154 interceptions replace 43
generic Route-1 closures, 23 overlap-infeasible outcomes, 52
uniform-Loewy closures, and 36 survivors. Exactly 153 use `p=2`; the sole
higher-arrow interception is `D28-S011-(2,3)-P192`, where `p=3` bounds a
quartic component by two instead of its prescribed dimension three.

The arbitrary-field profile frontier is unchanged. D24 `S04/P1` attains
the cap one, D24 `S05/P93` has no cubic line, and D25 `S15/P79` attains the
cap two at its three-arrow source.

The current D29/G6 fixture remains the operational benchmark. With the new
stage it has 6,004 profiles, takes 55.340 seconds in screening after an
18.263-second census, makes 7,345 prescreens, 5,694 solver calls, and 2,219
exact audits, and leaves 337 survivors. The new stage intercepts 69
profiles there.

## Falsification and sharpness

The proof is load-bearing. Independent exact binary checks found no
exception in:

- all 6 compatible flags over the 15 transverse `(1,2)` quadratic parents;
- all 2,010 compatible flags over the 1,983 transverse `(2,2)` parents;
- 52 maintained flag orbits representing 38,304 raw flags in each of the
  mutually reversed cases `(2,3);(3,1)` and `(3,2);(1,3)`;
- 892 maintained `(3,2)` flag orbits representing 868,896 raw flags with
  target `(3,1)`;
- the four exact P79 prefix orbits representing 2,688 raw flags.

Nontransverse examples do violate the bound. The componentwise estimate is
also sharp over every field. For bases `x0,x1` of `X` and `y0,y1` of `Y`,
take

```text
A=span{x1 tensor y0, x0 tensor y1},
C=span{y0 tensor x0, y1 tensor x1},
E=span{x1 tensor y0 tensor x0, x0 tensor y1 tensor x1},
F=span{y0 tensor x0 tensor y1}.
```

These spaces are transverse and compatible, while

```text
W0=span{x1 tensor y0 tensor x0 tensor y1},
W1=span{y0 tensor x0 tensor y1 tensor x1}.
```

Thus `dim W0=dim W1=1`, and no general bound
`dim W0+dim W1<=1` is available.

## Canonical implications

- Strengthen Claim 53 by the opposite-line bound for arbitrary positive
  arrow dimension.
- Add the exact screen before the Claim-52 quartic stages and apply it to
  parked artifacts and cached candidate guards.
- Reduce the D28/G6 residual from 158 to 122 profiles.
- Retain D29/G6 as the Profile/Route-1 benchmark with the new 337-survivor
  baseline.
