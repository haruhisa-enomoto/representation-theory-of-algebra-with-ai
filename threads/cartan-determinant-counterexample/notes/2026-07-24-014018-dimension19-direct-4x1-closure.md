# Dimension-19 direct-`(4,1)` closure

Date: 2026-07-24T01:40:18+09:00
Agent: codex, with characteristic-free audits by `dim19_3x1_theory` and
`dim19_p9p11_second_audit`, and exact `GF(2)` reconnaissance by
`gf2_dim18_recon`
Status: proved/agent; independently audited

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field,
with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and four arrows `0->1` and one arrow `1->0`. Then `A` has infinite global
dimension.

The exact layer audit has `19` direct-`(4,1)` profiles. Their closure
partition is:

| Mechanism | Profiles |
|---|---|
| Direct strict-filtered `S1 | Omega^2(S1)` | `P1,P2,P3,P5,P6,P7,P8,P9,P10,P15,P16,P17,P18` |
| Opposite strict-filtered simple split | `P4` |
| Quintic line-overlap impossible | `P11,P14` |
| Terminal repeated-factor `S0 | Omega^2(S0)` | `P12` |
| Incidence split or tail gauge and positive grading | `P13,P19` |

Every entry in this table is characteristic-free. The direct proof was
reconstructed independently twice for the three tail-sensitive profiles
`P12,P13,P19`, and the P12 terminal relation was separately audited with
the quotient-dual and primal-arrow conventions kept distinct.

## Exact profile table

Successive pairs are radical-layer dimensions for paths starting at vertices
`0,1`; trailing zero layers are omitted.

| Profile | Layers | Conclusion |
|---|---|---|
| P1 | `(4,1)|(1,2)|(1,1)|(1,1)|(1,1)|(1,1)|(1,0)` | direct split |
| P2 | `(4,1)|(1,2)|(2,1)|(1,1)|(1,1)|(1,1)` | direct split |
| P3 | `(4,1)|(1,2)|(2,1)|(1,2)|(1,1)|(1,0)` | direct split |
| P4 | `(4,1)|(1,3)|(2,1)|(1,1)|(1,1)|(1,0)` | opposite split |
| P5 | `(4,1)|(2,2)|(1,1)|(1,1)|(2,1)|(0,1)` | direct split |
| P6 | `(4,1)|(2,2)|(2,1)|(1,1)|(1,1)|(0,1)` | direct split |
| P7 | `(4,1)|(2,2)|(2,1)|(1,2)|(1,1)` | direct split |
| P8 | `(4,1)|(2,2)|(3,1)|(1,2)|(0,1)` | direct split |
| P9 | `(4,1)|(2,2)|(2,2)|(1,2)|(1,0)` | direct split |
| P10 | `(4,1)|(2,2)|(3,2)|(1,2)` | direct split |
| P11 | `(4,1)|(2,3)|(1,1)|(1,1)|(2,1)` | impossible |
| P12 | `(4,1)|(2,3)|(2,1)|(1,1)|(1,1)` | `S0` split |
| P13 | `(4,1)|(2,3)|(3,1)|(1,1)|(0,1)` | split or grading |
| P14 | `(4,1)|(2,3)|(1,2)|(1,1)|(2,0)` | impossible |
| P15 | `(4,1)|(2,3)|(2,2)|(1,1)|(1,0)` | direct split |
| P16 | `(4,1)|(2,3)|(3,2)|(1,1)` | direct split |
| P17 | `(4,1)|(2,4)|(3,2)|(1,0)` | direct split |
| P18 | `(4,1)|(3,2)|(3,2)|(0,2)` | direct split |
| P19 | `(4,1)|(3,3)|(3,2)|(0,1)` | split or grading |

## Quotient-dual notation

Write

```text
X=k^4:0->1,       y:1->0,       V=X^*.
```

For `J=rad(A)`, let

```text
H_n^i=(e_i J^n/e_i J^(n+1))^*
```

inside the dual raw path space, suppressing the one-dimensional factors
dual to occurrences of `y`. Put

```text
E=H2^0,       F=H2^1,       P=H3^0,       Q=H3^1,
W_i=H4^i,     Z_i=H5^i.
```

Ideal closure gives

```text
P <= E tensor F,                    Q <= E intersect F,
W0 <= P intersect (V tensor Q),     W1 <= P intersect (Q tensor V),
Z1 <= W0 intersect W1,
Z0 <= (W0 tensor V) intersect (V tensor W1).            (1)
```

A vector of `V` is a quotient-dual vector, not an arrow. When an actual path
is needed below, a paired primal arrow in `X` is chosen explicitly.

## The strict unique-arrow splits

Let `T=S1` be the right simple at the source of the unique arrow `y`.
Multiplication by `y` gives a strict filtered cover

```text
P0 -> rad(P1).
```

For

```text
K=Omega_A^2(T),             dim(K e0,K e1)=(1,3),
```

one has

```text
gr_n(K)=h_n^0-h_(n+1)^1.
```

If the sole `K e0` line has filtration `n0`, the part `U` of `K e1`
represented below filtration `n0+1` injects into `top(K)`, because

```text
(KJ)e1=(K e0)X <= Fil_(n0+1)(K e1).
```

The unique outgoing arrow maps `U` into the one-dimensional `K e0`. Thus
`dim U>=2` gives a nonzero top vector killed by the radical, so
`S1 | K`.

For `P1,P2,P3,P5,P6,P7,P8,P9,P10`, the filtration-one part of `K e1`
already consists of two independent quadratic relation tops, while
`dim K e0=1`. This closes those nine profiles with every filtered tail
retained.

For the four later profiles, the exact filtration data are:

| Profile | `gr(K e0)` | `gr(K e1)` | `dim U` |
|---|---|---|---:|
| P15 | `4:1` | `1:1,3:1,5:1` | 2 |
| P16 | `4:1` | `1:1,3:2` | 3 |
| P17 | `4:1` | `3:3` | 3 |
| P18 | `2:1` | `1:2,3:1` | 2 |

The same argument therefore closes `P15`--`P18`.

For `P4`, pass to `A^op`. The analogous second syzygy has dimension vector
`(4,2)` and associated-graded pieces

```text
source of the unique arrow: filtration 1:3, filtration 3:1;
other vertex:               filtration 2:2.
```

The filtration-one three-space is top and maps by the unique arrow into a
two-space. Its nonzero kernel splits a simple. Hence `A^op`, and therefore
`A`, has infinite global dimension.

## P11 and P14 are empty over every field

In each profile, `W0,W1` are nonzero lines in `V tensor V`, while `Z0`
is required to have dimension two. For arbitrary nonzero lines `L0,L1`,

```text
dim((L0 tensor V) intersect (V tensor L1)) <= 1.         (2)
```

Indeed, a nonzero tensor in the intersection is pure for the two
bipartitions `(V tensor V)|V` and `V|(V tensor V)`. Uniqueness of pure
tensor factors forces compatible decompositions of `L0,L1`, and then fixes
the remaining factor up to scalar. Equation (2) contradicts (1), so neither
profile is realizable over any field.

## P12: a terminal repeated-factor split

For P12,

```text
dim(E,F,P,Q)=(2,3,2,1),
dim(W0,W1,Z0,Z1)=(1,1,1,1),       H_n^i=0 for n>=6.
```

Choose `0!=q in Q`. From (1),

```text
W0 <= V tensor kq,       W1 <= kq tensor V,
0!=Z1 <= W0 intersect W1.
```

Consequently

```text
W0=W1=Z1=k(q tensor q),       q tensor q in P,
Z0=k(q tensor q tensor q).                           (3)
```

Choose a primal arrow `a in X` paired with `q`, and set

```text
p=y a y a y.
```

The functional `q tensor q` takes value one on `p`, so `p` spans the
nonzero start-one fifth layer. The raw degree-six path

```text
a p=a y a y a y
```

is a new minimal relation, not a consequence of lower relations. To see
this without assuming homogeneity, first impose only the initial relations
through degree five. Its start-zero universal degree-six quotient dual is

```text
U6^0 =
  (V tensor Z1)
  intersect (E tensor W0)
  intersect (P tensor Q)
  intersect (W0 tensor E)
  intersect Z0.
```

Every membership in

```text
q tensor q tensor q in U6^0
```

follows from (3), so this universal class is nonzero. The actual degree-six
quotient vanishes; hence `ap=0` supplies a genuinely new minimal relation.

The projective cover

```text
phi:P1^4 -> rad(P0)
```

is strict for the shifted radical filtration. Put `p` in the coordinate
indexed by `a`. Minimality of `ap` says that the resulting vector
`v in Omega^2(S0)` is not in `Omega^2(S0)J`, while

```text
vJ=0
```

because `pX<=J^6=0` and no other arrow is composable on its right.
Therefore `kv` is a top-socle copy of `S0`, and

```text
S0 | Omega_A^2(S0).
```

Strictness makes this argument valid for every permitted lower filtered
tail.

## P13 and P19: incidence split or grading

For P13, let `R0<=X` be the two-dimensional leading relation space for
relations `R0 y`, and let `R1` be the leading line for the relation from
vertex one.

If `R1<=R0`, the strict second syzygy has

```text
gr(K e0)=2:1,       gr(K e1)=1:1,3:2.
```

All of `K e1` is socle, while `(KJ)e1` has dimension at most two, so a
top-socle `S1` splits.

Otherwise normalize the quadratic relations to

```text
c y,       d y,       y b.
```

The survival of the sole start-one quintic path `y a y a y` forces the
quartic relation spaces

```text
<b y a y>,       <y a y c, y a y d>.
```

The complete tail list is

```text
c y -> a y a y,       d y -> a y a y,       y b -> y a y a.
```

The unitriangular lifts

```text
c -> c-alpha a y a,
d -> d-beta  a y a,
b -> b-gamma a y a
```

remove the tails. Their cubic side effects land in the zero start-zero
fifth layer and all later effects lie in `J^6=0`. The resulting
presentation is homogeneous in path length.

For P19, the two quadratic relation lines either coincide or are distinct.
In the coincident case, the same filtration

```text
gr(K e0)=2:1,       gr(K e1)=1:1,3:2
```

splits `S1`. In the distinct case normalize the leading relations to

```text
d y,       y c.
```

The first relation has no tail. The sole possible tail on `yc` is a
quartic path `y u`; the lift `c->c-u` removes it. Its effects on cubic
relations lie in `J^5=0`. Hence this branch is also homogeneous in path
length.

Claim 10 applies to the positive gradings in the independent branches and
contradicts determinant `-1` at finite global dimension.

## Exact `GF(2)` reconnaissance

The modified finite-field-first stage entered only the eight profiles marked
structurally residual by the initial audit:

```text
P11,P12,P13,P14,P15,P16,P17,P19.
```

Exact homogeneous flag counts are:

| Profile | Successive raw counts | Final flags |
|---|---|---:|
| P11 | `1,525,46305,735,0` | 0 |
| P12 | `1,525,478485,37485,22785` | 22,785 |
| P13 | `1,525,1025325,334425,113925` | 113,925 |
| P14 | `1,525,6615,1575,0` | 0 |
| P15 | `1,525,68355,146475,16065` | 16,065 |
| P16 | `1,525,146475,1708875` | 1,708,875 |
| P17 | `1,35,3400425,1400175` | 1,400,175 |
| P19 | `1,225,248231025,649481175` | 649,481,175 |

Thus P11 and P14 are also exactly empty over `GF(2)`. The `GL(4,2)` orbit
pilot on P15 checked the group order `20,160` and reduced `16,065` flags to
`16` orbits in 3.15 seconds after enumeration. Scaling that measured
traversal predicted about `35.4` hours for P19 even before materialization,
so the P19 orbit batch was deliberately not launched.

The cheap exact stages were completed:

| Profile | Raw flags | `GL(4,2)` orbits | Projected tails |
|---|---:|---:|---:|
| P12 | 22,785 | 15 | 3,200 |
| P13 | 113,925 | 51 | 696 |

P13 was removed from computational scope as soon as the all-field argument
closed it. On P12, support grading removes `1,315` assignments and the
Saorin guard alone removes `15`. The full linear cubic-arrow action has
rank three in every homogeneous orbit and additionally covers `574`
assignments. It leaves `162` gauge cosets (`1,296` assignments)
computationally unresolved. No inference is drawn from those residuals:
the independent terminal-syzygy proof closes P12 over all fields. No QPA
run was needed.

The compact certificate records the exact orbit-size, tail-box, support, and
gauge totals. Its verifier checks that the orbit sizes exhaust all flags,
the tail boxes exhaust all assignments, and the rank-three cosets reconcile
all category counts.

The programs use Python `3.12.11`, `GF(2)`, right-module path conventions,
left-to-right path multiplication, and the repository quotient-dual
encoding. No QPA algebra or module computation occurs in this stage.

## Reproduction

The larger deterministic intermediates need not be retained in Git. From
the repository root, choose a scratch directory and run:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-direct-4x1-flag-counts-gf2.py \
  > <scratch>/rank-two-dimension19-direct-4x1-flag-counts-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-direct-4x1-flag-counts-gf2.py \
  --orbit-pilot 12 \
  > <scratch>/rank-two-dimension19-direct-4x1-p12-orbits-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-direct-4x1-flag-counts-gf2.py \
  --orbit-pilot 13 \
  > <scratch>/rank-two-dimension19-direct-4x1-p13-orbits-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-direct-4x1-tail-boxes-gf2.py \
  --orbits-12 <scratch>/rank-two-dimension19-direct-4x1-p12-orbits-gf2.json \
  --orbits-13 <scratch>/rank-two-dimension19-direct-4x1-p13-orbits-gf2.json \
  > <scratch>/rank-two-dimension19-direct-4x1-tail-boxes-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-direct-4x1-tail-gradings-gf2.py \
  --orbits-12 <scratch>/rank-two-dimension19-direct-4x1-p12-orbits-gf2.json \
  --orbits-13 <scratch>/rank-two-dimension19-direct-4x1-p13-orbits-gf2.json \
  > <scratch>/rank-two-dimension19-direct-4x1-tail-gradings-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension19-direct-4x1-p12-arrow-gauge-gf2.py \
  --orbits <scratch>/rank-two-dimension19-direct-4x1-p12-orbits-gf2.json \
  --gradings <scratch>/rank-two-dimension19-direct-4x1-tail-gradings-gf2.json \
  > <scratch>/rank-two-dimension19-direct-4x1-p12-arrow-gauge-gf2.json

uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-two-dimension19-direct-4x1-p12-gf2.py
```

## Canonical implications

- Close the complete dimension-19 direct-`(4,1)` stratum over every field.
- Reduce the arbitrary-field dimension-19 residual frontier from `39` to
  `31` profiles.
- Reduce the `GF(2)` frontier from `38` to `30` profiles.
- The remaining dimension-19 frontier has two arrows in the reverse
  direction, apart from the arbitrary-field direct-`(2,2)` P5 locus.
- Continue the modified strategy with the nine direct-`(3,2)` profiles,
  beginning with exact binary flag counts and an orbit-cost pilot.
