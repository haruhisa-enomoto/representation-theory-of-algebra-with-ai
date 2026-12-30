# Injective cubic contractions bound both quartic layers

Date: 2026-07-28T04:51:13+09:00

Agent: codex, with independent proof audits by `two_by_three_proof` and
`two_by_three_structure`, and an independent finite falsification campaign
by `two_by_three_falsify`

Status: proved/agent; verified-computationally for the stated finite checks
and benchmark

## Statement

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field, let

```text
A subset X tensor Y,       C subset Y tensor X,
A intersect tau(C)=0,
```

and let the actual cubic quotient-dual children satisfy

```text
E subset (A tensor X) intersect (X tensor C),
F subset (C tensor Y) intersect (Y tensor A).
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

If `E=0`, then `W0=W1=0`. If `dim X=2` and `0<dim E<=2`, then

```text
dim W0<=dim F,       dim W1<=dim F.
```

The line case does not require `dim X=2`: if `dim E=1`, the same two bounds
hold for arbitrary `X`.

Consequently, in a split-basic rank-two algebra of finite global dimension,
for either source `s`, `h3(s)=0` forces `h4=(0,0)`, while

```text
h3(s)=1
```

or

```text
h1(s)=h3(s)=2
```

implies

```text
h4(0),h4(1)<=h3(1-s).
```

The statement is characteristic-free and places no restriction on `dim Y`,
`dim A`, or `dim C`.

## Injective-slice lemma

Let `P,Q,R` be vector spaces, let `L subset P tensor Q`, let
`M subset Q tensor R`, and put

```text
K=(L tensor R) intersect (P tensor M).
```

If contraction by some `alpha in P*` is injective on `L`, then contraction
of the first tensor factor embeds `K` into `M`. Hence

```text
dim K<=dim M.
```

For `dim P=dim L=2`, either such an injective contraction exists or

```text
L=P tensor ell
```

for a line `ell subset Q`.

Indeed, if every contraction `L->Q` has rank at most one, the resulting
linear space of rank-at-most-one maps has either a common kernel or a common
image line. A common kernel would be annihilated by every contraction and
would therefore be the zero tensor. Thus all contraction images lie in one
line `ell`, and equality follows from the dimensions. This argument uses
only ranks and addition and is valid over every field, including `GF(2)`.

For `dim L=1`, any nonzero contraction is injective. The zero case is
immediate.

## Excluding the rectangular pencil

Apply the lemma with

```text
P=X,       Q=Y tensor X,       R=Y,
L=E,       M=F.
```

If `dim X=dim E=2` and no contraction is injective, then

```text
E=X tensor ell
```

for a nonzero line `ell subset Y tensor X`. The inclusion
`E subset X tensor C` gives `ell subset C`.

Let `S subset Y` be the left support of `ell`. Contracting the last `X`
factor in

```text
X tensor ell subset A tensor X
```

gives `X tensor S subset A`. But `tau(ell) subset X tensor S`, so

```text
0!=tau(ell) subset A intersect tau(C),
```

contradicting quadratic transversality. Therefore an injective contraction
exists and the lemma gives `dim W0<=dim F`.

Reverse all tensor factors and use

```text
A'=tau(C),       C'=tau(A),
E'=rev(E),       F'=rev(F).
```

Then `A' intersect tau(C')=0`, the reversed cubic children have the same
compatibility, and reversal identifies `W1` with the first quartic overlap
for `(A',C',E',F')`. This gives the second bound.

For a filtered algebra the quotient-dual layers of the associated graded
algebra are actual child subspaces of the corresponding universal overlaps.
Claim 46 supplies quadratic transversality, so the tensor argument applies
without assuming that the original algebra is graded.

## Exact D28/G6 impact

The production certificate considers every source having a zero or
one-dimensional cubic child, and every source whose arrow and cubic child
are both two-dimensional. On the complete binary D28/G6 one/two-arrow
fixture it intercepts 354 profiles before the Claim-52-specific quartic
screens.

The paired result is:

| Quantity | Pre-contraction control | Production |
|---|---:|---:|
| profile screen | 32.582 s | 20.371 s |
| new contraction closures | 0 | 354 |
| survivors | 258 | 158 |
| prescreen calls | 3,551 | 2,374 |
| solver calls | 2,720 | 1,809 |
| exact infeasibility audits | 975 | 680 |

Thus the new stage removes 100 numerical survivors and avoids 1,177
prescreens, 911 solver calls, and 295 exact audits. It subsumes 39 former
saturated-capacity closures and all 11 former nonsaturated component-cap
closures on this fixture; Claim 52 remains necessary for its cyclic-trace,
one-by-one total-dimension, and higher propagation conclusions.

The remaining arbitrary-field D24 profiles are unchanged. `S04/P1` has
`h3=(1,1)` and satisfies the component bounds, while `S05/P93` has
`h3=(2,2)` and `h4=(1,2)`.
The sole D25 profile `S15/P79` is also unchanged: in the orientation with a
two-dimensional arrow space its cubic child is a line, and its quartic
dimensions `(1,2)` lie below the opposite cubic dimension four.

Because D28 now takes only about twenty seconds, the operational
Profile/Route-1 benchmark advances to the next natural complete cover:
dimension 29 with the same bound six and one/two-arrow scope. Its current
baseline has 6,004 profiles, takes 63.436 seconds in profile screening
(18.293 seconds for the census), and leaves 353 numerical survivors.

## Falsification and verification

The proof is load-bearing. The following finite calculations were
non-load-bearing attempts to find an exception:

- all 637 maintained `GF(2)` cubic-flag orbits in the five original
  `(2,3)` quadratic strata;
- all 22,785 abstract `GF(2)` pairs in the basic pencil lemma with
  two-dimensional `E,F`, where the only overlaps above dimension two were
  exactly 21 predicted nontransverse rectangular products;
- analogous exhaustive small checks with `dim F=1` and `dim F=3`;
- 33,100 eligible random cubic flags over `GF(3)` and 4,850 over `GF(5)`;
- 3,523,520 targeted three-dimensional-overlap tests over `GF(3)`,
  240,000 over `GF(5)`, and 777,240 in the `(2,4)` binary arrow case.

No transverse-compatible counterexample occurred. The maintained tests
cover the zero, line, two-dimensional, reversed-source, exact-boundary,
Route-1 ordering, disabled control, artifact validation, parked-artifact
requeue, and cached-candidate rejection cases.
