# A coordinate realization blocks a tensor-only closure of P3109

Date: 2026-07-29T08:24:50+09:00

Agent: codex, with independent intersection audit by
`audit_dim3_canonical` and `coupled_product_e4`

Status: proved/agent

## Purpose

The live binary hunt reached

```text
D32-S026-(3,3)-P3109
(h1,...,h6)=((3,3),(4,4),(3,3),(2,2),(2,2),(0,2)).
```

The sharp backward saturation-gap theorem shows that both universal
quintic overlaps have dimension exactly two: dimension four would force
the cubic parent to have dimension at least four, contradicting
`h3=(3,3)`. The following construction shows that this exact equality
does not itself propagate to a contradiction.

## Coordinate flag

Let `X` and `Y` have bases `x0,x1,x2` and `y0,y1,y2`. Put

```text
A=span{x0y0,x1y1,x0y2,x2y0} <= X tensor Y,
C=span{y0x1,y1x0,y2x1,y1x2} <= Y tensor X.
```

The rotation of `C` is spanned by

```text
x1y0,x0y1,x1y2,x2y1,
```

so `A intersect tau(C)=0`. Choose actual cubic spaces

```text
E=span{x0y0x1,x1y1x0,x0y2x1},
F=span{y0x1y1,y1x0y0,y1x2y0}.
```

They lie in the two five-dimensional universal cubic spaces. Their exact
mutual quartic overlaps are

```text
W_X=span{x0y0x1y1,x1y1x0y0},
W_Y=span{y0x1y1x0,y1x0y0x1}.
```

The exact mutual quintic overlaps are

```text
G_X=span{x0y0x1y1x0,x1y1x0y0x1},
G_Y=span{y0x1y1x0y0,y1x0y0x1y1}.
```

Their exact sextic universal overlaps are

```text
K_X=span{x0y0x1y1x0y0,x1y1x0y0x1y1},
K_Y=span{y0x1y1x0y0x1,y1x0y0x1y1x0}.
```

Take the actual sextic spaces to be

```text
H6_X=0,       H6_Y=K_Y.
```

Both degree-seven universal overlaps then vanish because each contains a
tensor factor `H6_X=0`.

Every displayed space is spanned by coordinate words. Consequently each
claimed intersection is exactly the span of the literal common words,
over every field. The universal-capacity and actual-dimension table is

| Degree | Universal capacity | Actual layer |
|---:|:---:|:---:|
| 1 | `(3,3)` | `(3,3)` |
| 2 | `(9,9)` | `(4,4)` |
| 3 | `(5,5)` | `(3,3)` |
| 4 | `(2,2)` | `(2,2)` |
| 5 | `(2,2)` | `(2,2)` |
| 6 | `(2,2)` | `(0,2)` |
| 7 | `(0,0)` | `(0,0)` |

The recursive left- and right-window inclusions imply all split
subproduct inclusions. Orthogonal complements therefore define a
homogeneous monomial ideal and a finite-dimensional quotient over every
field with exactly the P3109 radical-layer profile. Its Cartan matrix,
up to the repository vertex convention, is

```text
[[7,8],[8,9]],
```

which has determinant `-1` and entry sum `32`.

This algebra is not a counterexample: it is path-length graded (indeed
monomial), so Claim 5 forces its global dimension to be infinite.

## Consequence for the search

Quadratic transversality, homogeneous subproduct inclusions, the exact
one-step tensor capacities, and the coupled product bounds cannot by
themselves close P3109. In particular, two consecutive exact `(2,2)`
universal overlaps do not force both sextic components positive,
simultaneous sextic vanishing, or indefinite continuation.

Any closure of this profile must use information absent from the
coordinate flag, such as finite-global-dimension syzygies, cyclic traces,
filtered-tail constraints, or a justified minimal-counterexample premise.
The construction does not assert that every realization of P3109 has
infinite global dimension; it only rules out the indicated tensor-only
route.

## Canonical implications

- Record P3109 as realizable by a transverse homogeneous monomial
  subproduct flag over every field.
- Do not spend further effort on a profile-only continuation theorem for
  its two consecutive `(2,2)` equality layers.
- Direct the live-profile attack toward filtered `HH_0`, tail geometry, or
  homological recurrence.
