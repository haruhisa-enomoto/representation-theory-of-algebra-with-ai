# Dimension-sixteen actual and graded quadratic kernels

Date: 2026-07-23T11:46:46+09:00
Agent: codex
Status: proved/agent

## Scope and correction

Consider the dimension-16 rank-two target

```text
C=[[3,4],[4,5]]
```

with two arrows in each direction. Label the vertices 0 and 1 so that their
diagonal radical dimensions are respectively 2 and 4. Choose arrow lifts

```text
X subset e0 J e1,    Y subset e1 J e0,    dim X=dim Y=2.
```

There are two different quadratic kernels:

```text
R0^act = ker(X tensor Y -> e0 J^2 e0),
R1^act = ker(Y tensor X -> e1 J^2 e1),

R0^gr  = ker(X tensor Y -> e0 J^2 e0/e0 J^3 e0),
R1^gr  = ker(Y tensor X -> e1 J^2 e1/e1 J^3 e1).
```

An element of `R_i^act` is an exact pure quadratic zero-relation. An element
of `R_i^gr` may instead lift to a filtered relation `r2+t4(+t6)=0`. Thus
`R_i^act` is contained in `R_i^gr`, but the four quadratic top-summand tests
from the opposite-side correction apply directly only to `R_i^act`.

This distinction corrects an overbroad scratch argument caught before any of
its new conclusions entered canonical state. The `R_i` in the earlier
opposite-side correction note are the actual kernels `R_i^act`.

## Exact dimension identities

Put

```text
D_i = e_i J^4 e_i = e_i J^3 e_i,
d_i = dim D_i,
V_i = image of actual quadratic multiplication,
s_i = dim(V_i intersect D_i).
```

The equality defining `D_i` follows from bipartite parity. Products of arrow
classes span the degree-two radical layer, so, with `c0=2`, `c1=4`, and
`N=dim(X tensor Y)=4`,

```text
dim G2^i = c_i-d_i,
dim R_i^gr  = N-c_i+d_i,
dim R_i^gr  = dim R_i^act+s_i,
dim R_i^act = N-c_i+d_i-s_i.                 (1)
```

Claim 14 gives `J^4!=0`, hence `d0+d1>=1`. Consequently

```text
dim R0^gr+dim R1^gr >= 3.                    (2)
```

For the actual kernels, (1) gives only the already allowed lower bound 2;
higher diagonal directions may lie in the span of actual quadratic products.

## The twelve necessary associated-graded profiles

Write `g_n^i` for the dimension of the degree-`n` radical-graded paths
starting at vertex `i`; the endpoint is determined by parity. The associated
graded algebra is generated in degree one. Every even path based at vertex
`i` factors into degree-two blocks, so multiplication

```text
(G2^i)^(tensor m) -> G_(2m)^i
```

is surjective. Therefore `G2^0` cannot vanish. If `dim G2^1=1`, then both
`dim G4^1` and `dim G6^1` are at most one; since `J^7=0`, the large diagonal
radical would have dimension at most three rather than four. Hence

```text
dim R0^gr in {2,3},    dim R1^gr in {0,1,2}.
```

The diagonal and off-diagonal budgets are

```text
g2^0+g4^0+g6^0=2,    g2^1+g4^1+g6^1=4,
g3^0+g5^0=2,         g3^1+g5^1=2.
```

A nonzero degree-five class requires both degree-four diagonal layers to be
nonzero, and a nonzero degree-six class requires both degree-five layers to
be nonzero. Together with `J^4!=0`, these constraints leave exactly the
following twelve necessary profiles. A row records

```text
(r0,r1): (g2^0,g2^1 | g3^0,g3^1 | g4^0,g4^1 |
          g5^0,g5^1 | g6^0,g6^1),
```

where here `r_i=dim R_i^gr`.

```text
(3,2): (1,2 | 1,1 | 1,1 | 1,1 | 0,1)
(3,2): (1,2 | 1,1 | 1,2 | 1,1 | 0,0)
(3,2): (1,2 | 1,2 | 1,2 | 1,0 | 0,0)
(3,2): (1,2 | 2,1 | 1,2 | 0,1 | 0,0)
(3,2): (1,2 | 2,2 | 1,2 | 0,0 | 0,0)

(3,1): (1,3 | 1,1 | 1,1 | 1,1 | 0,0)
(3,1): (1,3 | 1,2 | 1,1 | 1,0 | 0,0)
(3,1): (1,3 | 2,1 | 1,1 | 0,1 | 0,0)
(3,1): (1,3 | 2,2 | 1,1 | 0,0 | 0,0)

(3,0): (1,4 | 2,2 | 1,0 | 0,0 | 0,0)
(2,2): (2,2 | 2,2 | 0,2 | 0,0 | 0,0)
(2,1): (2,3 | 2,2 | 0,1 | 0,0 | 0,0)
```

These are necessary profiles, not asserted realizations.

## Exclusion of the graded-kernel `(3,0)` profile

Assume

```text
(dim R0^gr,dim R1^gr)=(3,0).
```

The profile is forced to be

```text
G2=(1,4),    G3=(2,2),    G4=(1,0),    J^5=0.
```

Let a nonzero bilinear form `B:X tensor Y->k` have kernel `R0^gr`, and choose
a quadratic path combination `z` with `B(z)=1`. The class of `z^2` spans the
small degree-four layer. The only filtered quadratic data are therefore a
functional

```text
lambda:R0^gr -> k z^2.
```

There are no initial cubic relations, and the four large-vertex quartic
paths `y z x` vanish because the large degree-four layer and `J^5` vanish.
Modulo consequences of `R0^gr`, these four paths form the full
four-dimensional large quartic space, so their minimal-relation classes are
independent. The absence of initial cubic relations also makes `zX` inject
into the cubic layer. Hence the vectors supported by `z x` in the two
different projective-component positions are independent modulo
`Omega^2 J`; no lower-filtration syzygy can generate them.

If `rank B=1`, choose nonzero `x` in the left radical of `B`. For a basis
`y1,y2` of `Y`, the relations `y1 z x=0` and `y2 z x=0` give two independent
top elements in the second syzygy of the large right simple. For every
outgoing `y'`, the filtered quadratic relation puts `x y'` in `J^4`, and

```text
z x y' lies in J^6=0.
```

The two top elements are killed by the radical and split, giving two copies
of the large simple as direct summands of its second syzygy. Its projective
dimension is infinite.

If `rank B=2`, every functional on `R0^gr` extends to a bilinear form
`D(x,y)=B(Ax,y)` for some `A in End(X)`. The unitriangular change of arrow
lifts

```text
x |-> x-z A(x),    y |-> y
```

removes `lambda`. Since `J^5=0`, all further correction terms vanish. The
remaining quadratic, quartic, and truncation relations are path-length
homogeneous. Wilson's theorem then forces determinant one at finite global
dimension, contradicting the target determinant `-1`.

Thus the entire associated-graded `(3,0)` profile is excluded over every
field. This does not by itself exclude actual-kernel `(3,0)`: such an algebra
may have `dim R1^gr=1` or 2 because quadratic combinations can lie in `J^4`
without vanishing in `A`.

## Exclusion of the actual-kernel `(3,2)` branch

Now assume instead

```text
(dim R0^act,dim R1^act)=(3,2).
```

These spaces consist of exact quadratic zero-relations. If any of the four
full-factor intersections from the opposite-side correction is nonzero, the
corresponding top-socle vector splits a simple from its second syzygy, giving
infinite projective dimension. It remains to consider the case where all
four intersections vanish.

Write `R0^act=ker(a)` for a nonzero bilinear form and define contraction

```text
F:X tensor R1^act -> X,
F(x tensor sum_j(y_j tensor x_j))
  = sum_j a(x,y_j) x_j.
```

If `a` is nonsingular, `F` cannot vanish because contraction identifies
`Y tensor X` with a space of endomorphisms. If `F` has proper image, its
image is therefore a line `L`, and dimension forces
`R1^act=Y tensor L`. The hyperplane `R0^act` then meets `L tensor Y`
nontrivially, contradicting a full-factor vanishing.

If `a=alpha tensor beta` has rank one, contraction by `beta` maps the
two-dimensional `R1^act` to `X`. Its kernel is the relevant full-factor
intersection with `ker(beta) tensor X`; the vanishing makes the contraction
injective and hence an isomorphism. Thus `F` is surjective in both cases.

It follows that

```text
(R0^act tensor X)+(X tensor R1^act)=X tensor Y tensor X.
```

Every cubic path in one off-diagonal corner is therefore exactly zero, and
so is every longer odd path in that corner. Only its two arrows remain,
contradicting the required Cartan corner dimension four. The actual-kernel
`(3,2)` branch is therefore impossible at finite global dimension over every
field.

This argument does not exclude the larger graded-kernel `(3,2)` profile:
graded quadratic relations can have degree-four tails, so its full-factor
intersections need not be radical-killed.

## Actual/graded compatibility and genuine-tail necessity

Write `A=(dim R0^act,dim R1^act)`, `G=(dim R0^gr,dim R1^gr)`, and
`s=G-A`. Equation (1), the exact kernel ranges, and `J^4!=0` give exactly
seventeen numerical cells:

| `G` | compatible `A` | tail rank `s` |
|---|---|---|
| `(3,0)` | `(2,0)`, `(3,0)` | `(1,0)`, `(0,0)` |
| `(3,1)` | `(2,0)`, `(2,1)`, `(3,0)`, `(3,1)` | `(1,1)`, `(1,0)`, `(0,1)`, `(0,0)` |
| `(3,2)` | `(2,0)`, `(2,1)`, `(2,2)`, `(3,0)`, `(3,1)`, `(3,2)` | `(1,2)`, `(1,1)`, `(1,0)`, `(0,2)`, `(0,1)`, `(0,0)` |
| `(2,1)` | `(2,0)`, `(2,1)` | `(0,1)`, `(0,0)` |
| `(2,2)` | `(2,0)`, `(2,1)`, `(2,2)` | `(0,2)`, `(0,1)`, `(0,0)` |

The table records necessary numerical compatibility, not realizability.

Every cell with `s=(0,0)` is excluded. The cases `G=(3,0)` and
`A=G=(3,2)` were handled above. For `A=G=(2,1)` or `(2,2)`, the corresponding
profile has `J^5=0`. Equality of the actual and graded kernels separates all
quadratic initial relations from possible quartic terms. Cubic relations
cannot have quintic tails, and quartic relations cannot have higher surviving
tails, so the defining ideal is path-length homogeneous. Wilson excludes
both cells.

For `A=G=(3,1)`, a nonzero actual full-factor intersection again splits a
simple. Otherwise, quotienting cubic tensors by the exact quadratic
relations gives one-dimensional universal cubic spaces in both orientations.
To see this, write `R0=ker(a)` and `R1=k s`. If `s` has tensor rank one, the
two relevant full-factor vanishings make both contraction maps nonzero, and
their rank is automatically one. If `s` has rank two, both contraction ranks
equal `rank(a)`. Rank two would annihilate all cubic paths and contradict the
off-diagonal Cartan dimension, so again both ranks are one.

The unique universal cubic class in either orientation cannot lie in `J^5`:
then every quintic path, factored through a cubic prefix, would lie in
`J^7=0`, leaving only one longer odd-dimensional direction instead of the
required two. Therefore `g3^0=g3^1=1`, the remaining off-diagonal budgets
give `g5^0=g5^1=1`, and there is no cubic initial relation. Nonzero quintics
force `g4^0=g4^1=1`, exhausting both higher diagonal budgets, so `J^6=0`.
Equality `A=G` separates quadratic and quartic terms, while `J^6=0` removes
quartic/sextic tails. The algebra is positively graded and Wilson excludes
it.

Consequently every finite-global-dimension candidate in this `(2,2)` target
must satisfy

```text
s0+s1>0.
```

At least one nonzero quadratic combination must therefore survive in `A` but
land in `J^4`: a genuine quadratic-to-higher-filtration tail is necessary.
Together with the full graded `(3,0)` exclusion, eleven of the seventeen
numerical compatibility cells remain.

## Canonical implications

- Add the exact twelve-profile associated-graded frontier for the `(2,2)`
  arrow pair.
- Exclude the graded-kernel `(3,0)` profile and the actual-kernel `(3,2)`
  branch over every field.
- Record that every remaining candidate needs a genuine quadratic-to-higher
  filtration tail.
- Make the actual-versus-graded kernel distinction explicit in the current
  dimension-16 opportunity.
