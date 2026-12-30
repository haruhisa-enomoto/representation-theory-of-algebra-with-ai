# Dimension-sixteen `(2,3)` profile stratification

Date: 2026-07-23T14:03:01+09:00
Agent: codex
Status: proved/agent
Independent audit: `dim16_22_seed_deformations` and
`dim16_22_quadratic_classifier`.

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix

```text
[[3,4],[4,5]]
```

and opposite arrow counts `(2,3)`. Under the necessary finite-global-
dimension conditions already established for this target, its associated
graded algebra has exactly seven possible Peirce-layer profiles. In every
one,

```text
J^6=0.
```

The seven profiles support exactly 17 coarse graded/actual quadratic-kernel
cells, or 27 incidences after the two repeated odd-layer allocations are
distinguished. Five incidences are tail-free short profiles and hence
Wilson-excluded immediately, leaving 22 numerical incidences before
relation-subspace classification.

Five profiles have `J^5=0` and can carry only quadratic-to-quartic tails.
Two profiles have a one-dimensional degree-five `0->1` corner and can also
carry cubic-to-quintic tails.

Up to passage to the opposite algebra and exchange of vertices, orient the
notation so the diagonal-3 vertex is `0` and

```text
X=e0(J/J^2)e1,       dim X=2,
Y=e1(J/J^2)e0,       dim Y=3.
```

## Radical-layer budgets

Write

```text
G_n^i=e_i J^n e_(i+n mod 2) / e_i J^(n+1) e_(i+n mod 2),
g_n^i=dim G_n^i.
```

The two diagonal radical dimensions are two and four. The off-diagonal
Cartan entries are both four, while their arrow layers have dimensions two
and three. Bipartite parity and the inherited cap `J^7=0` give

```text
g2^0+g4^0+g6^0=2,       g2^1+g4^1+g6^1=4,
g3^0+g5^0=2,            g3^1+g5^1=1.                    (1)
```

The radical-graded algebra is generated in degree one. Every even path based
at a vertex factors into degree-two blocks. Hence `g2^0` is nonzero. If
`g2^1=1`, its powers give `g4^1<=1` and `g6^1<=1`, making the second
diagonal sum at most three. Therefore

```text
g2^0 in {1,2},       g2^1 in {2,3,4}.                    (2)
```

Let `R_i^gr` be the quadratic kernels in `gr_J A`. Since both quadratic
tensor spaces have dimension six,

```text
(dim R0^gr,dim R1^gr)=(6-g2^0,6-g2^1).                  (3)
```

## Degree six vanishes

Claim 14 gives `J^4!=0`. Equivalently, `G4!=0`: if `J^4/J^5` vanished,
nilpotence and `J^4=J^5` would force `J^4=0`.

Splitting a generated degree-four product at its first and last arrows shows
that nonzero `G4` requires both `G3^0` and `G3^1` to be nonzero. The last
budget in (1) then forces

```text
g3^1=1,       g5^1=0.                                   (4)
```

A nonzero degree-six product would similarly require nonzero degree-five
spaces in both orientations. Equation (4) rules this out:

```text
g6^0=g6^1=0,       J^6=0.                               (5)
```

The diagonal budgets now fix

```text
(g4^0,g4^1)=(2-g2^0,4-g2^1).                            (6)
```

The other odd budget has two possibilities:

```text
(g3^0,g5^0)=(1,1) or (2,0).                             (7)
```

The first requires both degree-four corners to be nonzero; the second only
requires `G4!=0`.

## Seven Peirce profiles

A row records

```text
G=(dim R0^gr,dim R1^gr):
  (g2^0,g2^1 | g3^0,g3^1 | g4^0,g4^1 |
   g5^0,g5^1 | g6^0,g6^1).
```

Equations (1)--(7) give exactly

```text
(5,4): (1,2 | 1,1 | 1,2 | 1,0 | 0,0)   [long]
(5,4): (1,2 | 2,1 | 1,2 | 0,0 | 0,0)

(5,3): (1,3 | 1,1 | 1,1 | 1,0 | 0,0)   [long]
(5,3): (1,3 | 2,1 | 1,1 | 0,0 | 0,0)

(5,2): (1,4 | 2,1 | 1,0 | 0,0 | 0,0)
(4,4): (2,2 | 2,1 | 0,2 | 0,0 | 0,0)
(4,3): (2,3 | 2,1 | 0,1 | 0,0 | 0,0).                  (8)
```

The missing pair `(4,2)` would have `G2=(2,4)` and hence `G4=G6=0`,
contrary to `J^4!=0`. The two marked profiles have `dim J^5=1` in the
`0->1` corner. The other five have `J^5=0`.

## Actual versus graded quadratic kernels

For chosen arrow lifts, let `R_i^act` be the kernels of actual quadratic
multiplication into `A`. Put

```text
D_i=e_i J^4 e_i,
V_i=image of actual quadratic multiplication,
s_i=dim(V_i intersect D_i).
```

Because the quiver is bipartite and `J^6=0`,

```text
dim D_i=g4^i.
```

The restriction of actual multiplication to `R_i^gr` is the exact
quadratic-to-quartic tail map

```text
tau_i:R_i^gr -> D_i,
```

with kernel `R_i^act`. Consequently

```text
s_i=rank tau_i=dim R_i^gr-dim R_i^act.                  (9)
```

Using the known actual-kernel ranges

```text
dim R0^act in {4,5},       dim R1^act in {2,3,4},
```

gives exactly the following 17 coarse cells:

| `G=(dim R0^gr,dim R1^gr)` | compatible `Aker=(dim R0^act,dim R1^act)` | tail rank `s=G-Aker` |
|---|---|---|
| `(5,4)` | `(4,2)`, `(4,3)`, `(4,4)`, `(5,2)`, `(5,3)`, `(5,4)` | `(1,2)`, `(1,1)`, `(1,0)`, `(0,2)`, `(0,1)`, `(0,0)` |
| `(5,3)` | `(4,2)`, `(4,3)`, `(5,2)`, `(5,3)` | `(1,1)`, `(1,0)`, `(0,1)`, `(0,0)` |
| `(5,2)` | `(4,2)`, `(5,2)` | `(1,0)`, `(0,0)` |
| `(4,4)` | `(4,2)`, `(4,3)`, `(4,4)` | `(0,2)`, `(0,1)`, `(0,0)` |
| `(4,3)` | `(4,2)`, `(4,3)` | `(0,1)`, `(0,0)` |

The graded pairs `(5,4)` and `(5,3)` each occur in two Peirce profiles, so
the expanded table has

```text
2*6+2*4+2+3+2=27
```

Peirce/cell incidences.

## Filtered degrees and first exclusions

The complete list of possible filtered corrections is:

1. In every profile, a graded quadratic relation can have a quartic tail,
   with ranks `(s0,s1)` in the table.
2. In the two long profiles, a cubic relation at the `0->1` corner can also
   have a tail in the one-dimensional `G5^0`.
3. No quadratic-to-sextic, reverse-corner cubic tail, or higher tail can
   survive.

On a `J^5=0` profile, equality `R^act=R^gr` removes every filtered
correction. The presentation is path-length homogeneous, so Wilson excludes
determinant `-1` at finite global dimension. This removes five of the 27
incidences.

On a long profile, a cell with `s=(0,0)` can still be inhomogeneous, but only
through a genuine cubic-to-quintic tail. Such a nonzero cubic tail is
necessary to evade Wilson.

Thus 22 Peirce/cell incidences remain before imposing relation-subspace
geometry and exact cubic/quartic associativity.

## Canonical implications

- Replace the coarse `(2,3)` kernel ranges by the seven exact necessary
  Peirce profiles and 17 graded/actual quadratic cells above.
- Use `J^6=0`, not merely `J^7=0`, throughout the `(2,3)` structural attack.
- Treat the five short rows as a quadratic-to-quartic problem with a nonzero
  tail required.
- Treat the two long rows separately, retaining the possible one-dimensional
  cubic-to-quintic correction.
