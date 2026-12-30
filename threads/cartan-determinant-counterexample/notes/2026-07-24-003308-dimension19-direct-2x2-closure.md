# Dimension-19 direct-`(2,2)` closure

Date: 2026-07-24T00:33:08+09:00
Agent: codex, with structural audit by `dim17_4x2_theory_audit`,
exact reconstruction by `gf2_dim18_recon`, and residual audit by
`dim19_p5_theory`
Status: proved/agent for `P1`--`P4` over arbitrary fields;
verified-computationally for the complete stratum over `GF(2)`

## Outcome

The five-profile branch now has the following exact theory boundary:

| profile | arbitrary-field result |
|---|---|
| `P1` | closed by `T_2^2 | Omega^2_(A^op)(T_2)` |
| `P2` | closed by a positive weighted grading |
| `P3` | impossible by a quintic tensor-overlap bound |
| `P4` | closed by a positive weighted grading |
| `P5` | reduced to one explicit tail-incidence locus |

Over `GF(2)`, the remaining `P5` locus is also closed: grading, arrow-lift
gauge, and a single QPA syzygy recurrence cover all `78` exact records.
Thus the whole direct-`(2,2)` branch is closed over `GF(2)`, while only the
specified `P5` tail-incidence locus remains for an arbitrary field.

## Exact numerical profiles

Write the radical layers from degree one onward.  The five necessary
profiles are

```text
P1 (2,2)|(2,2)|(3,1)|(1,2)|(2,0)
P2 (2,2)|(2,2)|(4,1)|(1,2)|(1,0)
P3 (2,2)|(2,3)|(3,1)|(1,1)|(2,0)
P4 (2,2)|(2,3)|(4,1)|(1,1)|(1,0)
P5 (2,2)|(3,3)|(5,1)|(0,1)|(0,0).
```

For the two right simples,

```text
dim Omega^2(S_0)=(3,3),
dim Omega^2(S_1)=(5,10).
```

The smaller useful kernel is on the opposite side:

```text
K=Omega^2_(A^op)(T_2),        dim K=(1,2),
```

where `T_2` denotes the simple whose component in `K` has dimension two.
Its nonzero associated filtered pieces, written as
`filtration:vertex-component`, are

```text
P1: 1:T_2^2, 2:T_1
P2: 1:T_2^2, 4:T_1
P3: 1:T_2,   2:T_1, 3:T_2
P4: 1:T_2,   3:T_2, 4:T_1
P5: 1:T_2,   2:T_1, 3:T_2.
```

These follow by strict layer subtraction from the opposite projective
cover; they are independent of presentations and tails.

## Tensor lemma used for `P1` and `P2`

Let `X,Y` be two-dimensional and let

```text
E <= X* tensor Y*,       F <= Y* tensor X*,
dim E=dim F=2.
```

If

```text
dim((E tensor X*) intersect (X* tensor F)) >= 3,          (1)
```

then in fact the intersection has dimension four and there is a line
`L<=Y*` with

```text
E=X* tensor L,           F=L tensor X*.                  (2)
```

Here is a field-independent proof.  If the intersection in (1) were a
three-space, it would meet `e tensor X*` nontrivially for every nonzero
`e in E`.  If some `e` had tensor rank two, a nonzero
`e tensor u` in the intersection would force
`F=Y* tensor u`; the whole intersection would then be only
`E tensor u`, of dimension two.  Thus every element of `E` has tensor rank
at most one.  A two-space of `2 by 2` matrices consisting entirely of
rank-at-most-one matrices has a common factor.  A common first factor again
gives intersection dimension at most two.  Therefore `E=X* tensor L`.
Now the intersection dimension is twice
`dim(F intersect (L tensor X*))`, proving (2).

Both `P1` and `P2` require the left cubic intersection to have dimension at
least three, so (2) applies.  Choose arrows `c,d in Y` with
`L(c)!=0` and `d in ker L`.  In the associated graded algebra the only
quadratic relations are

```text
X d=0,                  d X=0.                            (3)
```

## `P1`: opposite simple split

For `P1`, the opposite kernel `K` has only filtration-one and
filtration-two pieces.  Its two filtration-one self-relation generators
come from one side of (3).  Multiplying either by an outgoing arrow gives
the reverse side of (3), so the associated-graded action into filtration
two is zero.  Any filtered correction would have filtration at least three,
but `F^3K=0`.  Thus the whole two-dimensional `T_2` component is both top
and socle, and

```text
T_2^2 | Omega^2_(A^op)(T_2).
```

This closes `P1` over every field.  The possible cubic-to-quintic tail does
not enter the argument.

## `P2`: positive weighted grading

For `P2`, (2) again holds.  Give the arrow lifts the weights

```text
wt(X)=wt(c)=1,           wt(d)=3.                         (4)
```

The relations in (3) have weight four.  Their only possible filtered tails
are in the quartic layers, which consist of paths using only `X,c`; those
tails also have weight four.

There are no other escaping tails:

- the full start-zero cubic space is `X c X`;
- the sole new cubic relation is in `c X c`, and its possible quintic
  target is zero in `P2`;
- quartic relations have no degree-six tails;
- every higher path containing `d` contains `Xd` or `dX` and is generated
  by (3).

Thus every filtered `P2` presentation has a positive grading with (4).
Wilson's determinant-one theorem excludes finite global dimension because
the target Cartan determinant is `-1`.  This closes `P2` over every field;
the running `GF(2)` census is only a check.

## Remaining profiles

### `P4`: the same weighted grading

Now `dim E=2`, `dim F=3`, and the four-dimensional start-zero cubic layer
equals the full `E tensor X*`.  The same contraction argument gives a line
`L<=Y*` and a line `ell<=X*` with

```text
E=X* tensor L,
F=(L tensor X*) + k(m tensor ell),
```

where `m` represents the complementary line `Y*/L`.  The universal
start-one cubic space is the direct sum

```text
(L tensor X* tensor L) + k(m tensor ell tensor L).       (5)
```

The actual start-one cubic is a line.  Its `m`-component must vanish:
otherwise

```text
(X* tensor H_3^1) intersect (H_3^0 tensor Y*)=0,
```

contrary to the nonzero start-zero quartic layer.  Hence the actual cubic
line lies in the first, core summand of (5).  Successive product
containments then put every layer from degree three onward in the core
generated by `X` and the arrow `c` dual to `L`.

Let `d` be the complementary `Y` arrow and again set

```text
wt(X)=wt(c)=1,           wt(d)=3.
```

All quadratic relations involving `d` and their quartic core tails have
weight four.  The one possible surviving `dX` direction has weight four;
all of its cubic products are homogeneous relations of weight five.  The
remaining core relations are path-length homogeneous, and there are no
start-one quintic or degree-six tails.  Thus every `P4` presentation is
positively weighted and Wilson closes it over every field.

As a check, all `112` exact `GF(2)` homogeneous-flag/tail records in the
neighboring support audit admit positive integral arrow weights.

### `P3`: field-independent quintic overlap obstruction

Let the two one-dimensional quartic quotient-dual spaces be

```text
W_0=H_4^0,               W_1=H_4^1.
```

Every start-zero quintic quotient-dual class lies in

```text
(W_0 tensor X*) intersect (X* tensor W_1).               (6)
```

For nonzero lines `kw<=A tensor B` and `kv<=B tensor C`, with the two outer
spaces nontrivial,

```text
dim((kw tensor C) intersect (A tensor kv)) <= 1.          (7)
```

Indeed a nonzero equality `w tensor c=a tensor v` forces an overlap
factorization

```text
w=a tensor b,             v=b tensor c.
```

Two independent vectors in the intersection would apply this twice to the
same `w,v` and force their last factors to be proportional, a contradiction.

By (6)--(7), the universal start-zero quintic dimension is at most one,
whereas `P3` requires two.  Thus `P3` is numerically impossible over every
field.  The exact `GF(2)` flag recursion independently finds `1,989`
degree-four partial flags and universal degree-five dimensions only `(1,0)`
or `(1,1)`, so this is exactly the field-independent explanation of its
empty terminal stage.

### `P5`: sharp arbitrary-field reduction and exact `GF(2)` closure

The exact homogeneous `GF(2)` data for `P5` give

```text
P5: 39 homogeneous orbits and 78 one-tail records,
```

There is already a useful arbitrary-field reduction.  Let the quadratic
quotient-dual hyperplanes be `E,F`, and write their annihilator lines as

```text
E^perp=kr <= X tensor Y,       F^perp=ks <= Y tensor X.
```

The universal start-zero cubic dimension is

```text
4 + dim((r tensor X) intersect (X tensor s)).
```

Since `P5` requires dimension five, the last intersection is nonzero.
Overlap factorization therefore forces rank-one tensors with a shared
`Y` factor:

```text
r=p tensor d,             s=d tensor q.                  (8)
```

Thus, after choosing arrows, the quadratic relations are

```text
p d=0,                    d q=t_4,                       (9)
```

where the first relation has no tail and `t_4` lies in the sole
one-dimensional start-one quartic layer.  This is the only possible
filtered tail in `P5`.

Cubic arrow lifts change `t_4` by

```text
d A_3^0 + A_3^1 q <= A_4^1.                              (10)
```

Whenever (10) is nonzero it is the whole line, the tail is removable, and
the algebra is path-length graded.  The residual arbitrary-field locus is
therefore the sharply defined case in which (10) vanishes and `t_4!=0`.

The exact `GF(2)` checks refine this as follows:

- cubic arrow lifts remove the tail in `30` of the `39` homogeneous orbits;
- positive weights or the recorded Saorin guard close all remaining
  one-tail forms except orbit `31`;
- QPA verifies on orbit `31` that
  `Omega^3(S_0) | Omega^5(S_0)`.

Consequently `P5` is closed over `GF(2)`.  The deep recurrence in the final
orbit is computational evidence only; a characteristic-free proof for the
vanishing locus (10) is not supplied by this audit.

## Exact binary certificate

The quotient-dual recursion for `P5` has

```text
927 fixed-label homogeneous flags,
39 GL(2,2) x GL(2,2) arrow-change orbits,
78 normalized tail records.
```

Each homogeneous orbit has one binary quadratic-to-quartic tail coordinate.
Among the `78` records, `67` have a positive integral arrow-weight grading
and seven more have a recursive Saorin guard.  The four remaining nonzero
tails occur at graded-orbit indices `20,31,37,39`.  Exact cubic arrow-lift
gauge has rank one at `20,37,39`, identifying each nonzero tail with its
graded zero-tail form.  At orbit `31` the gauge rank is zero.

With arrows

```text
a,b: 0 -> 1,       y,z: 1 -> 0
```

and left-to-right path multiplication, the final algebra is

```text
kQ / <bz, za+yazb, zby, yaz+yby, yay, byby, ayby>.
```

QPA verifies that it is admissible of dimension `19`, Loewy length five,
and repository Cartan matrix `[[4,3],[7,5]]`.  For the right simple `S0`,

```text
dim Omega^i(S0):
i=0 (1,0), i=1 (3,7), i=2 (3,3),
i=3 (9,18), i=4 (12,18), i=5 (36,66),
```

and the QPA direct-summand test certifies

```text
Omega^3(S0) | Omega^5(S0).
```

Thus this final form has infinite global dimension.  The same integral
presentation and recurrence were reproduced over `GF(3)`, `GF(5)`, and
the rationals.  Those extra field checks motivate a uniform splitting
argument but do not classify or close the full arbitrary-field locus.

## Reproduction

From the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-homogeneous-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-homogeneous-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-tail-gradings-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-tail-gradings-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-arrow-lift-gauge-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-2x2-p5-orbit31-gf2-python-qpa.json

uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-two-dimension19-2x2-p5-gf2.py
```

The QPA run records `qpa-rust 0.1.0`, `GF(2)`, right modules,
left-to-right path multiplication, and the repository Cartan transpose
convention.  The four integral-normal-form artifacts record the additional
`GF(2)`, `GF(3)`, `GF(5)`, and rational probes.

## Canonical implications

- Close profiles `P1`--`P4` over every field.
- Close `P5`, and hence the complete dimension-19 direct-`(2,2)` stratum,
  over `GF(2)`.
- Retain only the explicit shared-factor, vanishing-arrow-lift `P5` locus
  as the arbitrary-field residual in this arrow stratum.
- Advance the finite-field-first frontier to direct `(3,1)`.
