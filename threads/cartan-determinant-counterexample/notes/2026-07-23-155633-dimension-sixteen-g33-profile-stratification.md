# Dimension-sixteen `(3,3)` profile stratification

Date: 2026-07-23T15:56:33+09:00
Agent: codex
Status: proved/agent
Enumeration and structural audit: `dim16_22_quadratic_classifier`; checked
against the maintained layer enumerator and audited by the lead

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with

```text
C(A)=[[3,4],[4,5]],       det C(A)=-1,
```

and three arrows in each direction. Under the established necessary
conditions for a finite-global-dimension candidate, its radical-graded
Peirce layers have exactly five possible profiles. They give five graded
quadratic-kernel pairs and seventeen compatible actual/graded quadratic
cells.

Every profile has

```text
G3=(1,1),       J^5=0.
```

Thus the only possible filtered correction is a quadratic-to-quartic tail.
The five zero-tail cells are path-length graded and Wilson-excluded. Exactly
twelve numerical cells remain. Peirce arithmetic and the universal
top-summand tests alone exclude none of those twelve; relation-subspace
geometry, associativity, tail gauge, or syzygies must supply the next split.

## Parity budgets and the radical cap

Label the diagonal-3 vertex by `0` and choose arrow spaces

```text
X<=e0Je1,       Y<=e1Je0,       dim X=dim Y=3.
```

Write `g_n^i` for the dimension of the degree-`n` radical layer starting at
vertex `i`. The diagonal radical dimensions are `(2,4)`. Each off-diagonal
Cartan corner has dimension four and already contains three arrows. Bipartite
parity and the inherited `J^7=0` bound give

```text
g2^0+g4^0+g6^0=2,       g2^1+g4^1+g6^1=4,
g3^0+g5^0=1,            g3^1+g5^1=1.            (1)
```

Because `J^4!=0`, some generated degree-four path is nonzero. Its
degree-three prefix and suffix start in the two opposite orientations, so
both cubic layers are nonzero. Equation (1) forces

```text
g3^0=g3^1=1,       g5^0=g5^1=0.                 (2)
```

A nonzero degree-six path would have nonzero degree-five prefixes and
suffixes, contradicting (2). Hence `g6^0=g6^1=0`, and

```text
J^5=0.                                            (3)
```

Degree-one generation and all product-splitting dimension bounds leave

```text
g2^0 in {1,2},       g2^1 in {2,3,4}.
```

The pair `(2,4)` makes both quartic corners zero and contradicts `J^4!=0`.
The other five pairs satisfy every splitting bound.

## Five necessary profiles

Let

```text
G=(dim R0^gr,dim R1^gr)=(9-g2^0,9-g2^1).
```

The exact list is

```text
G=(8,7): (1,2 | 1,1 | 1,2 | 0,0 | 0,0)
G=(8,6): (1,3 | 1,1 | 1,1 | 0,0 | 0,0)
G=(8,5): (1,4 | 1,1 | 1,0 | 0,0 | 0,0)
G=(7,7): (2,2 | 1,1 | 0,2 | 0,0 | 0,0)
G=(7,6): (2,3 | 1,1 | 0,1 | 0,0 | 0,0),       (4)
```

where each row displays the degree-two through degree-six layer pairs. No
graded pair repeats with a different odd-layer allocation.

## Actual kernels and the seventeen cells

Actual quadratic multiplication lands in diagonal radical spaces of
dimensions two and four. Since the two quadratic tensor spaces have
dimension nine,

```text
dim R0^act in {7,8},       dim R1^act in {5,6,7}.
```

Put `D_i=e_iJ^4e_i`. By (3), `dim D_i=g4^i`, and restriction of actual
multiplication to the graded quadratic kernel is precisely a tail map

```text
tau_i:R_i^gr->D_i,       ker tau_i=R_i^act.
```

Thus the tail rank is `s=G-Aker`. The compatible cells are

| `G` | compatible `Aker` | tail rank `s` |
|---|---|---|
| `(8,7)` | `(7,5)`, `(7,6)`, `(7,7)`, `(8,5)`, `(8,6)`, `(8,7)` | `(1,2)`, `(1,1)`, `(1,0)`, `(0,2)`, `(0,1)`, `(0,0)` |
| `(8,6)` | `(7,5)`, `(7,6)`, `(8,5)`, `(8,6)` | `(1,1)`, `(1,0)`, `(0,1)`, `(0,0)` |
| `(8,5)` | `(7,5)`, `(8,5)` | `(1,0)`, `(0,0)` |
| `(7,7)` | `(7,5)`, `(7,6)`, `(7,7)` | `(0,2)`, `(0,1)`, `(0,0)` |
| `(7,6)` | `(7,5)`, `(7,6)` | `(0,1)`, `(0,0)` |

The tail-rank distribution is

```text
(1,2):1,       (1,1):2,       (1,0):3,
(0,2):2,       (0,1):4,       (0,0):5.          (5)
```

There is no cubic-to-quintic or quadratic-to-sextic correction by (3). In
each of the five `s=(0,0)` cells, every relation can be chosen homogeneous in
path length. Wilson's theorem excludes determinant `-1` at finite global
dimension, leaving twelve cells with a genuinely nonzero quartic tail.

Among those twelve, three have tails in both corners, three only at the
diagonal-3 vertex, and six only at the diagonal-5 vertex.

## Exact and tail-valid top-summand bounds

The four exact-kernel tests require the vanishing of

```text
R0^act intersect (X tensor L_Y(R1^act)),
R1^act intersect (Y tensor L_X(R0^act)),
R0^act intersect (R_X(R1^act) tensor Y),
R1^act intersect (R_Y(R0^act) tensor X).        (6)
```

Dimension in the nine-dimensional tensor spaces gives

```text
L_Y(R1^act)=R_X(R1^act)=0,
dim L_X(R0^act),dim R_Y(R0^act)<=1,             (7)
```

and the last two spaces vanish when `dim R1^act=7`.

A quadratic relation with a quartic tail can replace its actual kernel by
its graded kernel in the corresponding test when the opposite quartic corner
is zero: the cubic coordinate obtained by splitting the tail is then killed
by the next arrow. Consequently the first and third tests extend to
`R0^gr` for `G=(8,5)`, while the second and fourth extend to `R1^gr` for
`G=(7,7)` and `(7,6)`. In the `(7,7)` profile this sharpens (7) to

```text
L_X(R0^act)=R_Y(R0^act)=0.                     (8)
```

No complete cell is removed merely by (6)--(8). For every relation dimension
`d in {5,6,7,8}` and every field, choose a `d`-plane whose annihilator
contains a nonsingular `3 x 3` bilinear form. Any full left or right tensor
factor in the relation space would lie in the radical of that form, so both
factor spaces are zero. These relation spaces make all applicable tests
vanish in every numerical row. This proves only that the tests do not force a
dimension-level exclusion; it is not an associative-algebra realization.

## Verification and next boundary

An independent enumeration of the four parity budgets and every
product-splitting inequality agrees exactly with
`necessary_bipartite_layer_profiles`. The maintained test suite now records
the five rows in (4).

The live frontier is the twelve nonzero-tail cells, all with `G3=(1,1)` and
`J^5=0`. The useful first split is by tail support:

```text
both corners:        3 cells,
diagonal-3 only:     3 cells,
diagonal-5 only:     6 cells.
```

## Canonical implications

- Replace the coarse `(3,3)` arrow-pair frontier by the five profiles and
  seventeen cells above.
- Exclude the five zero-tail cells and retain twelve quartic-tail cells.
- Use `J^5=0`; no cubic-to-quintic or higher filtered parameter survives.
