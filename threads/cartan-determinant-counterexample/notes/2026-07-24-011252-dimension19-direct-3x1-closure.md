# Dimension-19 direct-`(3,1)` closure

Date: 2026-07-24T01:12:52+09:00
Agent: codex, with characteristic-free audits by `dim19_3x1_theory`,
`dim19_p5_theory`, and `dim19_p9p11_second_audit`, and exact `GF(2)`
reconstruction by `gf2_dim18_recon`
Status: proved/agent; independently audited

## Outcome

Use the exact profile ordering in
`data/cartan-determinant-counterexample/rank-two-dimension19-profile-audit.json`.
The arguments below close all `23` direct-`(3,1)` profiles over an arbitrary
field.

The closure partition is:

| Mechanism | Exact profile indices |
|---|---|
| Cubic tensor capacity impossible | `P4,P5` |
| Quintic line-overlap impossible | `P2,P6,P8,P16,P19` |
| Direct unique-arrow filtered split in `Omega^2(S1)` | `P1,P3,P7,P14,P15,P20,P21` |
| Opposite unique-arrow filtered split | `P22` |
| Tail gauge followed by a positive grading | `P12,P18` |
| Explicit `S0 | Omega^2(S0)` relation-top split | `P13,P17` |
| Tail-free path-length grading | `P23` |
| Split-or-weighted-grading dichotomy | `P9,P10,P11` |

Every scope in this table is characteristic-free.

## Exact profile table

Successive pairs are the dimensions of paths starting at vertices `0,1`.

| Profile | Layers | Conclusion |
|---|---|---|
| P1 | `(3,1)|(1,2)|(2,1)|(1,1)|(1,1)|(1,1)|(1,0)` | direct filtered split |
| P2 | `(3,1)|(1,2)|(2,1)|(1,1)|(2,1)|(1,1)` | impossible |
| P3 | `(3,1)|(1,2)|(2,1)|(1,2)|(2,1)|(1,0)` | direct filtered split |
| P4 | `(3,1)|(1,2)|(3,1)|(1,1)|(1,1)|(1,1)` | impossible |
| P5 | `(3,1)|(1,2)|(3,1)|(1,2)|(1,1)|(1,0)` | impossible |
| P6 | `(3,1)|(1,3)|(2,1)|(1,1)|(2,1)|(1,0)` | impossible |
| P7 | `(3,1)|(1,3)|(3,1)|(1,1)|(1,1)|(1,0)` | direct filtered split |
| P8 | `(3,1)|(2,2)|(2,1)|(1,1)|(2,1)|(0,1)` | impossible |
| P9 | `(3,1)|(2,2)|(2,1)|(1,2)|(2,1)` | split or weighted grading |
| P10 | `(3,1)|(2,2)|(3,1)|(1,1)|(1,1)|(0,1)` | split or weighted grading |
| P11 | `(3,1)|(2,2)|(3,1)|(1,2)|(1,1)` | split or weighted grading |
| P12 | `(3,1)|(2,2)|(4,1)|(1,2)|(0,1)` | gauge/grading |
| P13 | `(3,1)|(2,2)|(2,2)|(1,2)|(2,0)` | `S0` split |
| P14 | `(3,1)|(2,2)|(3,2)|(1,2)|(1,0)` | direct filtered split |
| P15 | `(3,1)|(2,2)|(4,2)|(1,2)` | direct filtered split |
| P16 | `(3,1)|(2,3)|(2,1)|(1,1)|(2,1)` | impossible |
| P17 | `(3,1)|(2,3)|(3,1)|(1,1)|(1,1)` | `S0` split |
| P18 | `(3,1)|(2,3)|(4,1)|(1,1)|(0,1)` | gauge/grading |
| P19 | `(3,1)|(2,3)|(2,2)|(1,1)|(2,0)` | impossible |
| P20 | `(3,1)|(2,3)|(3,2)|(1,1)|(1,0)` | direct filtered split |
| P21 | `(3,1)|(2,3)|(4,2)|(1,1)` | direct filtered split |
| P22 | `(3,1)|(3,2)|(4,2)|(0,2)` | opposite filtered split |
| P23 | `(3,1)|(3,3)|(4,2)|(0,1)` | positive grading |

## Quotient-dual notation

Let `X=k^3:0->1`, let `y:1->0` be the unique reverse arrow, and put
`V=X^*`.  For the associated graded quotient write

```text
E=H2^0 <= V,        F=H2^1 <= V,
P=H3^0,             Q=H3^1 <= V,
W_i=H4^i,           Z_i=H5^i.
```

Ideal closure gives

```text
P <= (E tensor V) intersect (V tensor F) = E tensor F,
Q <= E intersect F.
```

It also gives

```text
H5^0 <= (W0 tensor V) intersect (V tensor W1).
```

If `W0,W1` are nonzero lines in `V tensor V`, then

```text
dim((W0 tensor V) intersect (V tensor W1)) <= 1.
```

Indeed a nonzero tensor in the intersection is pure for both the
`(V tensor V)|V` and `V|(V tensor V)` bipartitions.  Uniqueness of pure
tensor factors forces compatible decompositions of both fixed lines, and
then fixes the third factor up to scalar.

For `P4,P5`, `dim E=1`, `dim F=2`, but `dim P=3`, contradicting
`P<=E tensor F`.  For `P2,P6,P8,P16,P19`, both quartic spaces are lines
while the required `H5^0` has dimension two, contradicting the line-overlap
bound.  These seven profiles therefore do not occur over any field.

## The direct unique-arrow filtered split

Let `T=S1` be the right simple at the source of `y`.  Since `y` is the
unique outgoing arrow from vertex `1`, left multiplication by `y` gives a
strict filtered cover

```text
P0 -> rad(P1).
```

Thus

```text
K=Omega^2(T),             dim(K e0,K e1)=(1,3),
gr_n(K)=h_n^0-h_{n+1}^1,
```

with the nonzero piece lying at vertex `n mod 2`.  Suppose the sole
`K e0` line has filtration `n0`.  Every element of `(K e0)X` has
filtration at least `n0+1`.  Hence any subspace of `K e1` represented by
pieces below `n0+1` injects into `top(K)` at vertex `1`.  If that subspace
has dimension at least two, multiplication by the unique arrow `y` maps it
to the one-dimensional `K e0`; a nonzero kernel vector is simultaneously a
top and socle vector.  Therefore `S1|K`.

The exact pieces needed here are:

| Profile | `gr(K e0)` | `gr(K e1)` | dimension below `n0+1` |
|---|---|---|---:|
| P1 | `6:1` | `1:1,3:1,7:1` | 2 |
| P3 | `6:1` | `1:1,5:2` | 3 |
| P7 | `6:1` | `3:2,5:1` | 3 |
| P14 | `4:1` | `1:1,3:1,5:1` | 2 |
| P15 | `4:1` | `1:1,3:2` | 3 |
| P20 | `4:1` | `3:2,5:1` | 2 |
| P21 | `4:1` | `3:3` | 3 |

This proves infinite projective dimension in all seven profiles, with all
filtered tails retained.

For `P22`, apply the same construction to `A^op` at the source of its
unique arrow.  The resulting second syzygy has dimension vector `(4,2)`,
and its associated graded pieces are

```text
filtration 3: four copies at the unique-arrow source,
filtration 4: two copies at the other vertex.
```

The other-vertex part times the three arrows back to the source has
filtration at least five, while the source part is concentrated in
filtration three.  It is therefore zero.  All four source vectors are top,
and the unique outgoing arrow maps them to a two-space.  A nonzero
top-socle source simple splits.  By opposition this closes `P22`.

## Profile P13

Here

```text
dim E=dim F=dim Q=2,   dim P=2,
dim W0=1, dim W1=2,   dim Z0=2.
```

Thus `E=F=Q=L`, a plane.  The two-dimensional intersection

```text
Z0 <= (W0 tensor V) intersect (V tensor W1)
```

forces, after choosing `q in L` and a complement `c`, the repeated-factor
normal form

```text
P=W1=q tensor L,
W0=k(q tensor q),
Z0=q tensor q tensor L.
```

Let

```text
p = y c y.
```

This is a nonzero degree-three path because `c in Q`.  Since
`W1=q tensor L`, every path `p x=y c y x`, `x in X`, is zero: its leading
quartic tensor has first factor `c`, outside `W1`, and `H6^1=0` leaves no
filtered tail.  On the other hand

```text
q p = q y c y
```

is the unique new minimal quartic relation based at vertex zero.  Its
degree-three prefix lies in `P=q tensor L`, its degree-three suffix lies in
`Q=L`, but its quartic tensor `q tensor c` lies outside
`W0=k q^2`.  Again `H6^0=0`, so it is an exact zero relation.

In the cover `P1^3 -> rad(P0)`, place `p` in the coordinate indexed by
`q`.  The relation `q p=0` makes this a top vector of
`Omega^2(S0)`, and `pX=0` makes it a socle vector.  Hence

```text
S0 | Omega^2(S0).
```

This proof is independent of every permitted quadratic-to-quartic and
cubic-to-quintic tail.

## Profile P17

Here `Q=kq`, both quartic spaces and both quintic spaces are lines.
The inclusions

```text
W0 <= V tensor Q,
W1 <= Q tensor V,
Z1 <= W0 intersect W1
```

force

```text
W0=W1=Z1=k q^2.
```

Then

```text
Z0 <= (W0 tensor V) intersect (V tensor W1)=k q^3
```

and `dim Z0=1`, so `Z0=kq^3`.

Let

```text
p = y q y q y
```

span `Z1`.  Since both degree-six quotient spaces vanish, `p x=0` for
every `x in X`.  Meanwhile

```text
q p = q y q y q y
```

is the unique new minimal degree-six relation at vertex zero: its
length-five prefix spans `Z0`, its length-five suffix spans `Z1`, and the
degree-six quotient is zero.  Placing `p` in the `q` coordinate of
`P1^3 -> rad(P0)` therefore gives a top-socle copy of `S0` in
`Omega^2(S0)`.  This closes `P17` over every field.

## Gauge and grading closures

### P12

Here `E,F` are planes, `Q=kq`, `dim P=4`, `dim W0=1`,
`dim W1=2`, and `dim Z1=1`.  Hence

```text
P=E tensor F,
W0=kq^2,
W1=q tensor F,
Z1=kq^2.
```

If `E!=F`, their two quadratic relation lines are independent.  Cubic
arrow corrections can therefore be prescribed independently on them:
corrections in `q^2` and `q tensor F` remove all quadratic tails.  There is
no extra start-one cubic relation because `E intersect F=Q`.

If `E=F=<q,c>`, write `d` for the complementary arrow.  One correction of
`d` removes the `q tensor c` component of the `y d` tail; its effect on the
other quadratic relation changes only the `q^2` coefficient.  A correction
`c -> c + lambda q y q` removes the possible cubic-to-quintic tail.  The
remaining tails, if nonzero, are all multiples of `q^2`.  The weights

```text
wt(q)=wt(y)=1,       wt(c)=wt(d)=3
```

make the resulting presentation homogeneous.  All induced higher
corrections land in zero quotient layers.  Wilson's theorem closes `P12`.

### P18

Here `E` is a plane, `F=V`, and `Q=kq`.  The three nonzero lines
`W0,W1,Z1`, together with `Z1<=W0 intersect W1`, force

```text
W0=W1=Z1=kq^2.
```

There are only two possible tails: the sole start-zero quadratic relation
may have a `q^2` quartic tail, and the sole new start-one cubic relation
may have a `q^2` quintic tail.  If `d` complements `E` and `c` complements
`kq` inside `E`, the triangular lifts

```text
d -> d + alpha q y q,
c -> c + beta  q y q
```

remove those two tails.  Their other effects land in `H5^0=0` or in
degree six, which is zero.  The resulting presentation is homogeneous in
path length, so Wilson's theorem closes `P18`.

Finally, `P23` has no possible relation tail into a later parallel quotient
layer.  Giving every arrow weight one is already a positive grading.

## Profiles P9--P11

For each of these three profiles, the strict filtered syzygy

```text
K=Omega^2(S1),             dim(K e0,K e1)=(1,3)
```

has filtration pieces

```text
P9:  K e0 at 2;  K e1 at 1,5,5
P10: K e0 at 2;  K e1 at 1,3,3
P11: K e0 at 2;  K e1 at 1,3,5.
```

Write the two quadratic relation lines as `p y` and `y q`, up to their
permitted higher tails.

### Coincident quadratic lines

If `kp=kq`, let `t in K e1` be the filtration-one kernel vector.  The
quadratic relation cancels the leading term of `t y`, so `t y` has
filtration at least four.  The sole `K e0` line occurs in filtration two,
so `t y=0`.  Every other vector of `K e1` has filtration at least three
and is killed by `y` for the same reason.  Hence `K e1` lies in the socle.

Moreover

```text
(KJ)e1=(K e0)X
```

lies in a total two-dimensional later part of `K e1`.  Since
`dim K e1=3`, a socle vector survives outside `KJ` and splits:

```text
S1 | Omega^2(S1).
```

This branch is tail-valid over every field.

### Independent quadratic lines

Normalize distinct lines to the relations `c y` and `y b`, and put

```text
u=a y a,   v=a y c,   w=b y a,   z=b y c.
```

The degree-three normal space is the `2 x 2` matrix space

```text
N3=<u,v,w,z>=<a,b> y <a,c>.
```

The stabilizer acts by upper-triangular row and column operations.  The
unipotents `a -> a+s b` and `a -> a+t c` change a cubic relation
`A v+B w+C z` by

```text
C -> C+s A+t B.
```

This gives a field-independent finite classification:

- In `P9`, the later layer dimensions force the cubic quotient to be
  `<u,v>`, so the relation plane is exactly `<w,z>`.
- In `P10`, the six rook forms for the cubic relation line are
  `u,v,w,z,u+z,v+w`.  The required start-one quintic line excludes `u`
  and `u+z`, leaving exactly `z,w,v,v+w`; every later line is forced.
- In `P11`, the cubic relation is exactly `z` or `w`.  The later quintic
  line has two stabilizer orbits in the `z` case and three in the `w`
  case.  The apparent nonzero parameter in the last type can be normalized
  to one, although retaining it does not affect the weight argument.

Two independent audits reconstructed these lists without using the binary
census.

The complete quadratic tail boxes are removed by unitriangular arrow lifts:

```text
P9:  c -> c-A a y a,       b -> b-B a y c
P10: c -> c-A a y a,       b -> b-B a y a-C a y a y a
P11: c -> c-A a y a,       b -> b-B a y c-C a y a.
```

Their only nonzero side effects change the already listed later tail
coefficients; all other effects lie beyond the first zero radical layer.
Every residual presentation is homogeneous for one of the following
positive arrow weights `(a,b,c,y)`:

| Profile/type | Positive weights |
|---|---|
| P9 | `(1,3,1,1)` |
| P10 I, III | `(1,1,3,1)` |
| P10 II, IV | `(1,3,3,1)` |
| P11 I | `(1,2,2,1)` |
| P11 II--V | `(1,3,1,1)` |

Thus the independent-line branch is positively graded, and Wilson excludes
finite global dimension because the target determinant is `-1`.  Together
with the coincident-line split, this closes `P9`, `P10`, and `P11`.

## Independent exact `GF(2)` audit

The finite-field-first screen treated exactly the `20` profiles that
survived the first structural audit.  Five have no homogeneous
quotient-dual flag:

```text
P2, P6, P8, P16, P19.
```

For the `15` realized profiles, the exact counts are:

| Profile | Fixed-label flags | Arrow-change orbits | Projected tail box |
|---|---:|---:|---:|
| P1 | 21 | 1 | 128 |
| P3 | 21 | 1 | 64 |
| P7 | 7 | 1 | 16 |
| P9 | 63 | 2 | 384 |
| P10 | 441 | 9 | 320 |
| P11 | 567 | 10 | 240 |
| P12 | 63 | 2 | 24 |
| P13 | 21 | 1 | 128 |
| P14 | 2,079 | 53 | 848 |
| P15 | 3,675 | 100 | 800 |
| P17 | 3,255 | 36 | 1,152 |
| P18 | 3,255 | 36 | 144 |
| P20 | 9,555 | 96 | 1,536 |
| P21 | 244,125 | 1,843 | 3,686 |
| P22 | 8,575 | 114 | 456 |

The tail boxes are exhaustive normalized covers before filtered-arrow gauge
and residual stabilizers; they are not claimed to be isomorphism classes.
On the six profiles `P9,P10,P11,P13,P17,P22`, support grading gives

```text
1,259 positive-weight,
32 recursive-guard-only,
1,389 initially unresolved
```

among `2,680` records.  Exact arrow gauge on the five short profiles
`P9,P11,P13,P17,P22` additionally covers `482`; it covers every `P22`
record.

As a deliberately narrow QPA check, the remaining `20` P9 cosets and the
two P11 plus eight P13 cosets were run in fresh processes.  Of these `30`
presentations, `19` target algebras have a certified simple-syzygy
recurrence and `11` fail the target dimension or Cartan matrix.  No case is
bounded unresolved.  These computations independently check the theory;
they do not set its arbitrary-field scope.

The QPA records use `qpa-rust 0.1.0`, `GF(2)`, right modules,
left-to-right path multiplication, and the repository Cartan transpose
convention.

## Reproduction

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-3x1-homogeneous-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-3x1-homogeneous-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-3x1-six-profile-gradings-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-3x1-six-profile-gradings-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.py \
  > data/cartan-determinant-counterexample/rank-two-dimension19-3x1-five-short-arrow-gauge-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-two-dimension19-3x1-gf2.py
```

The targeted QPA runner takes one explicitly authorized profile/orbit/tail
triple; the two aggregate JSON files retain every exact invocation and
trace.

## Canonical implications

- Close the complete dimension-19 direct-`(3,1)` arrow stratum over every
  field.
- Reduce the arbitrary-field dimension-19 structural frontier from `59`
  to `39` profiles.
- Together with the extra `GF(2)` direct-`(2,2)` closure, retain `38`
  profiles in the binary dimension-19 frontier.
- Advance the finite-field-first screen to direct `(4,1)`.
