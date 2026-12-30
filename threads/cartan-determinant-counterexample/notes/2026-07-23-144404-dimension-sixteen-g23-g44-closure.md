# Dimension-sixteen `(2,3)` graded `(4,4)` closure

Date: 2026-07-23T14:44:04+09:00
Agent: codex
Status: proved/agent
Structural proof: `dim16_22_quadratic_classifier`; audited by the lead

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix `[[3,4],[4,5]]`, opposite arrow counts `(2,3)`, and
radical-graded quadratic-kernel pair

```text
G=(4,4).
```

Then `A` has infinite global dimension. The profile is

```text
(g2^0,g2^1 | g3^0,g3^1 | g4^0,g4^1)
  =(2,2 | 2,1 | 0,2),       J^5=0.
```

The tail-free actual-kernel cell was already Wilson-excluded. The two
remaining cells, with large actual-kernel dimensions two and three, have one
common arbitrary-field initial-kernel normal form. Every rank-two or rank-one
quadratic-to-quartic tail on that form is homogeneous for the positive
weights

```text
wt(a)=wt(b)=wt(d)=1,       wt(c)=wt(e)=3.
```

Thus the whole graded `(4,4)` profile is impossible at finite global
dimension. This removes two of claim 44's eight live incidences and leaves
six.

## Setup and two tail-valid tests

Write

```text
X=<a,b>:0->1,       Y=<c,d,e>:1->0,
R=R0^act=R0^gr <= X tensor Y,       dim R=4,
S=R1^act <= T=R1^gr <= Y tensor X,  dim T=4.
```

The ordinary four top-summand tests apply to `R,S`. Two, and only the two
needed below, extend to the larger initial kernel `T`:

```text
T intersect (Y tensor L_X(R))=0,
T intersect (R_Y(R) tensor X)=0.                    (1)
```

For the first, suppose `0!=t` lies in the displayed intersection. A filtered
minimal relation has the form

```text
rho=t-h4,
t=sum_i y_i x_i,       h4=sum_i y_i h_i,
```

with every `x_i in L_X(R)` and every `h_i` a small-to-large cubic path. The
associated second-syzygy relation vector has coordinates `x_i-h_i`. For
every `y in Y`, exactness of `R` gives `x_i y=0`, while

```text
h_i y in e0 J^4 e0=0
```

because `g4^0=0` and `J^5=0`. The nonzero top vector is radical-killed and
splits the vertex simple from its second syzygy. The second test in (1) is
the same argument in `A^op`. No other test is enlarged from `S` to `T`.

Put

```text
l=dim L_X(R),       r=dim R_Y(R).
```

Dimension in the six-dimensional tensor spaces and (1) give

```text
4+3l<=6,       4+2r<=6,
l=0,           r<=1.                              (2)
```

If `D=R_Y(R)` were one-dimensional, (1) would identify `T` by projection
with `(Y/D) tensor X`. Since multiplication `X tensor(Y/D)->(X tensor Y)/R`
is onto, the resulting `X-Y-X` cubic relations would fill its whole
four-dimensional target. The universal small cubic quotient would be zero,
contrary to `g3^0=2`. Hence

```text
L_X(R)=R_Y(R)=0.                                  (3)
```

## Slice-dimension lemma

Put `H=(X tensor Y)/R`, so `dim X=dim H=2`, and let

```text
mu:Y -> Hom(X,H),       mu_y(x)=[x tensor y].
```

Equation (3) says that `mu` is injective and has no common kernel. Define the
cubic-consequence map

```text
F:X tensor T -> H tensor X,
F(x0 tensor sum_j(y_j tensor x_j))
  =sum_j mu_(y_j)(x0) tensor x_j.                  (4)
```

The following arbitrary-field lemma supplies the entire tensor
classification.

**Lemma.** If `T<=Y tensor X` has dimension four and
`dim coker(F)>=2`, then there are a plane `L<Y` and a line `H0<H` such that

```text
T=L tensor X,
mu(X,L)=H0,
mu|_L:L -> Hom(X,H0) is an isomorphism.            (5)
```

**Proof.** Choose a basis `a,b` of `X`. For nonzero `x in X`, let

```text
K_x={y:y tensor x in T},
H_x=sum_(y in K_x) image(mu_y).
```

The dimension-four space `T` meets each three-dimensional slice
`Y tensor kx`, so `K_x` and, by injectivity of `mu`, `H_x` are nonzero.
Writing `W=image(F)`, formula (4) gives

```text
H_a tensor ka <= W,       H_b tensor kb <= W.
```

The two subspaces have disjoint last tensor factors, while
`dim W<=2`; hence each `H_a,H_b` is a line and

```text
W=(H_a tensor ka) direct-sum (H_b tensor kb).       (6)
```

Let `L_a={y:image(mu_y)<=H_a}` and define `L_b` similarly. Applying (4) to
an arbitrary `y_a tensor a+y_b tensor b in T` and projecting (6) shows

```text
T <= (L_a tensor ka) direct-sum (L_b tensor kb).
```

Injectivity of `mu` bounds each `L_a,L_b` by dimension two; equality of
dimensions forces both to be planes. Now take a nonzero
`y tensor(a+b) in T`, which exists by the same slice dimension argument.
Then `y in L_a intersect L_b`, so the nonzero image of `mu_y` lies in
`H_a intersect H_b`. Thus `H_a=H_b=H0`, including in characteristic two.
The two preimage planes coincide, giving (5). `mu|_L` is an injective map
between two-dimensional spaces and hence an isomorphism. This proves the
lemma.

The universal small cubic quotient is `coker(F)` and surjects onto the
two-dimensional `G3^0`, so the lemma applies.

## Unique initial-kernel normal form

Choose a basis `u,v` of `H` with `H0=ku`, take `d in Y-L`, and subtract an
element of `L` so that the `H0` component of `mu_d` vanishes. Choose
`a,b in X` so that `mu_d(a)=0` and `mu_d(b)=v`. Since
`mu|_L:L~=Hom(X,H0)`, choose `c,e in L` with

```text
mu_c(b)=u,       mu_e(a)=u
```

and the other basis values zero. Then, over the original field,

```text
R=<ac,ad,ae-bc,be>,
T=<ca,cb,ea,eb>.                                  (7)
```

No algebraic closure, eigenvalue, or root extraction enters this reduction.

Modulo (7), the universal cubic quotients are

```text
Q_X=<bda,bdb>,
Q_Y=<dae=dbc, dbd>.                               (8)
```

Both have dimension two. The first already equals `G3^0`. The second needs
one cubic relation. Put `r=dae=dbc` and `s=dbd`. Then

```text
ra=rb=0,
sa=U=dbda,       sb=V=dbdb.                       (9)
```

Because `g4^1=2`, `U,V` must remain independent; therefore the cubic
relation has no `s` component and is exactly

```text
r=0.                                               (10)
```

The large quartic layer is `<U,V>`. The sole remaining small quartic class
is `bdbd`, and `g4^0=0` forces the homogeneous relation `bdbd=0`.

## All tails are positively homogeneous

The filtered large quadratic data are an arbitrary tail map

```text
tau:T -> <U,V>,       ker tau=S.                    (11)
```

Its rank is two in the `Aker=(4,2)` cell and one in the
`Aker=(4,3)` cell. Under

```text
wt(a)=wt(b)=wt(d)=1,
wt(c)=wt(e)=3,                                      (12)
```

every vector in both the source and target of (11) has weight four. The
mixed relation `ae-bc`, the forced cubic relation (10), the small quartic
relation, and every length-five truncation relation are homogeneous as well.
Thus every tail map of either rank gives a positive grading. Wilson's
theorem contradicts determinant `-1` at finite global dimension.

The zero-tail `Aker=(4,4)` cell is path-length graded, so (12) also closes
that already excluded scope. Therefore the complete graded `(4,4)` profile
has infinite global dimension over every field.

## Canonical implications

- Remove both live `G=(4,4)` incidences from the dimension-16 `(2,3)`
  frontier.
- Reduce the live count from eight to six: the five long `G0=5` incidences
  and the single short `G=(4,3), Aker=(4,2)` incidence.
