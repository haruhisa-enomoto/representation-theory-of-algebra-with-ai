# Dimension-sixteen high graded-kernel closure

Date: 2026-07-23T12:21:17+09:00
Agent: codex
Status: proved/agent
Independent audits: `dim16_syzygy_theory` audited the `(3,1)` proof;
`dim16_22_quadratic_classifier` audited the `(3,2)` proof.

## Outcome and scope

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix

```text
[[3,4],[4,5]]
```

and two arrows in each direction. Label the vertices so that the diagonal
radical dimensions at vertices 0 and 1 are respectively 2 and 4. For chosen
arrow lifts, write `R_i^gr` for the quadratic kernel in the radical-graded
algebra, as in claim 38.

If

```text
(dim R0^gr,dim R1^gr)=(3,1) or (3,2),
```

then `A` has infinite global dimension. This is an arbitrary-field,
tail-aware statement. It does not identify `R_i^gr` with the kernel of actual
quadratic multiplication: every quadratic-to-quartic or
quadratic-to-sextic tail allowed by the relevant Peirce spaces is retained.

Together with claim 38, this leaves exactly three numerical
actual/graded-kernel cells for the `(2,2)` arrow pair:

| graded kernel `G` | actual kernel `Aker` | tail rank `G-Aker` |
|---|---|---|
| `(2,1)` | `(2,0)` | `(0,1)` |
| `(2,2)` | `(2,0)` | `(0,2)` |
| `(2,2)` | `(2,1)` | `(0,1)` |

All three have `J^5=0`. Thus any surviving candidate has no small-corner
quadratic tail, and its only possible inhomogeneity is a nonzero
large-corner quadratic-to-quartic tail.

Paths below are multiplied from left to right. Syzygy arguments are written
for right modules when not otherwise stated; finite global dimension for a
finite-dimensional algebra is left-right symmetric.

## The graded-kernel `(3,1)` stratum

Choose arrows

```text
a,b:0->1,       c,d:1->0.
```

The four possible Peirce profiles have

```text
(g3^0,g3^1)=(1,1),(1,2),(2,1),(2,2),
g4^0=g4^1=1,
g5^i=2-g3^i,
J^6=0.
```

The small quadratic quotient is one-dimensional. Let its multiplication
functional be a nonzero matrix `B:X tensor Y->k`. If `S in Y tensor X` spans
`R1^gr`, associativity in degree four gives

```text
B S B=0,                                                   (1)
```

because the small degree-four class is nonzero. If `B` were invertible,
(1) would force `S=0`. Hence `rank B=1`. Normalize

```text
B=E11,              z=bd.
```

Equation (1) says that the `d tensor b` coefficient of `S` is zero. The
stabilizer of `B` is upper triangular in the bases `(a,b)` and `(c,d)`.
Its nonzero orbits in this hyperplane, over every field including
characteristic two, are

```text
cb+da,        cb,        da,        ca.                    (2)
```

These are respectively the cross, two one-sided, and double-kernel orbits.

### Cross orbit

Put `w=db`. The profile is forced to
`(g3^0,g3^1)=(1,1)`, and the complete filtered presentation data are

```text
ac = alpha z^2,
ad = beta  z^2,
bc = gamma z^2,
cb+da = delta w^2,
z^3=w^3=0.                                                (3)
```

There are no cubic or quartic initial relations, hence no missing tails.
Using (3) and `J^6=0` gives `z^2a=aw^2=0`. Associativity at
`(ac)b=a(cb)` then gives

```text
alpha z^2b=0.
```

The quintic `z^2b` is required to be nonzero, so `alpha=0`. All relations in
(3) are homogeneous for the strictly positive arrow weights

```text
(wt(a),wt(b),wt(c),wt(d))=(3,1,3,1).
```

Wilson's graded determinant theorem contradicts determinant `-1` at finite
global dimension.

### One-sided orbits

It suffices to treat `S=cb`; `S=da` is its opposite. Put `w=db`. The
universal cubics are

```text
p=bda, q=bdb:0->1,       v=dbd:1->0,
```

the universal large quartics are `dbda` and `w^2`, and the required large
quintic is `t=dbdbd`. Every filtered lift has

```text
ac = alpha z^2,
ad = beta  z^2,
bc = gamma z^2,
cb = delta w^2,
dbda = epsilon w^2,
z^3=w^3=0.                                                (4)
```

Multiplying the quartic relation by `d` gives
`epsilon t=0`; hence `epsilon=0`.

For profile `(g3^0,g3^1)=(1,1)`, the only further tail is

```text
p=phi z^2b.
```

The overlaps `(ac)b=a(cb)` and `(bc)b=b(cb)` give
`alpha=0` and `gamma=delta`. The weights `(3,1,3,1)` make the resulting
presentation homogeneous, so Wilson applies.

For profile `(2,1)`, both `p,q` survive and the small quintics vanish. Set

```text
c'=c-delta dbd.
```

Then `c'b=0`, `c'a=ca`, and `ca` is killed by both outgoing arrows. Leading
filtration classes give the direct sum

```text
rad(e1 A)=c'A direct-sum dA.                              (5)
```

Multiplication by `d` is a projective cover `e0A->dA`. On the target basis
`e0,a,b,z,p,q,z^2` its images are independent except for `p=bda`, since
`dbda=0`. Thus

```text
ker(e0A->dA)=k p isomorphic to S1.
```

Equation (5) yields the syzygy-summand cycle

```text
S1 -> dA -> S1,
```

so `S1` has infinite projective dimension. Passage to the opposite algebra
handles `S=da`.

### Double-kernel orbit

Here `S=ca` and the graded quadratic relations are

```text
ac=ad=bc=ca=0.                                            (6)
```

Before cubic relations the cubic spaces are

```text
<za,zb>:0->1,             <cz,dz>:1->0,
```

and the universal large quartic space is

```text
<cza,czb,dza,dzb>.                                        (7)
```

Write `gX=g3^0` and `gY=g3^1`. If `gX=1`, multiplication by `d` aligns the
unique cubic relation with `za` and leaves `zb`; if `gY=1`, the mirror
alignment makes `cz` the relation and leaves `dz`. Let `T` be the nonzero
functional on (7) defining the surviving quartic line. The required
quintics force the line to be

```text
k w^2,              w=db,                                 (8)
```

whenever either cubic dimension is one. Multiplication of a possible
quadratic tail `ca=theta w^2` by `b` or `d` then gives a nonzero required
quintic times `theta`. Hence

```text
ca=0.                                                      (9)
```

The complete remaining cubic tails are

```text
za=mu z^2b       if gX=1,
cz=nu dz^2       if gY=1.                                 (10)
```

There are no omitted tails: quadratic relations tail only into the
one-dimensional degree-four corner, cubic relations only into the
one-dimensional degree-five corner, quartic relations have no degree-six
tail, and `J^6=0`.

If `gY=1`, set

```text
c'=c-nu dz,             n=cb-nu w^2.
```

Then `c'a=0`, `c'b=n`, and `nc=nd=0`. Leading classes give

```text
rad(e1A)=c'A direct-sum dA,
```

while the cover `e0A->dA` has simple kernel

```text
k z^2b    if gX=1,       or       k za    if gX=2.
```

This is a right-module two-cycle for profiles `(1,1)` and `(2,1)`. Profile
`(1,2)` follows by the left-module mirror.

It remains to treat `(gX,gY)=(2,2)`. All four cubics survive, all quintics
vanish, and `T` may be arbitrary. For the minimal cover of
`rad(e1A)=Omega(S1)`, put

```text
Phi:(e0A)^2 -> rad(e1A),       Phi(u,v)=cu+dv,
K=ker Phi=Omega^2(S1).
```

The dimension vector is

```text
dim K = 2(3,4)-(4,4)=(2,4).
```

Choose a nonzero `(rho,sigma)` annihilating the `a`-column of the quartic
functional `T`. Because `e1J^6e1=0`, the corresponding quartic relation is
exact, and

```text
kappa=(rho za,sigma za) in K
```

is nonzero. It is killed by `c,d`: the products reduce through the small
quadratic tails to multiples of `z^3=0`. Moreover,

```text
K_0=<(z^2,0),(0,z^2)>,
```

and `gX=2` makes this whole space killed by `a,b`. For any vector-space
complement `W_1` to `k kappa` in `K_1`, take `W_0=K_0`. Then
`W_0<a,b>=0` and `W_1<c,d>` lies in `K_0`, so `W=(W_0,W_1)` is a submodule.
Consequently

```text
Omega^2(S1)=S1 direct-sum W.
```

Thus every profile and every orbit in the `(3,1)` stratum has infinite
global dimension.

## The graded-kernel `(3,2)` stratum

Choose arrows

```text
X=<x0,x1>:0->1,          Y=<y0,y1>:1->0.
```

Let `B:X tensor Y->k` define the one-dimensional small quadratic image and
let `P=R1^gr` be a two-plane in `Y tensor X`. For every `S in P`,
associativity gives `B S B=0`. Hence `rank B=1`. Normalize

```text
B=E00,                  z=x0 y0,
R0^gr=<x0y1,x1y0,x1y1>,
P <= W=<A0,B0,C0>,
```

where

```text
A0=y0x1,        B0=y1x0,        C0=y1x1.
```

Let `a` and `b` record whether the projections of `P` to the `A0` and `B0`
coordinates are nonzero. Quadratic prolongation gives

```text
dim Q3^0=2-a,          dim Q3^1=2-b,

dim Q4^1=1 if a=b=1,
dim Q4^1=2 if exactly one of a,b is 1.                    (11)
```

The five profiles are

```text
A  (1,2 | 1,1 | 1,1 | 1,1 | 0,1)
B  (1,2 | 1,1 | 1,2 | 1,1 | 0,0)
C  (1,2 | 1,2 | 1,2 | 1,0 | 0,0)
D  (1,2 | 2,1 | 1,2 | 0,1 | 0,0)
E  (1,2 | 2,2 | 1,2 | 0,0 | 0,0),
```

where the successive pairs are the dimensions in degrees two through six.

### Two impossible associated-graded profiles

Profile E requires `a=b=0`, but no two-plane in the three-space `W` has both
coordinate projections zero.

For profile B, if `a=b=1` then (11) already gives large degree-four
dimension one instead of the required two. If, say, `a=0,b=1`, then

```text
P=<B0,C0>=y1 tensor X.
```

Before a new cubic relation, left multiplication by `y0` is an isomorphism
from the two-dimensional start-zero cubic quotient
`<zx0,zx1>` to the large quartic quotient
`<y0zx0,y0zx1>`. The cubic relation required by profile B therefore lowers
the latter dimension to at most one, again a contradiction. The remaining
case is the mirror.

### Profiles C and D

Profile C forces

```text
P=<A0,C0>=Y tensor x1.
```

Put `w=z^2` and `k_i=y_i z x0`. The complete minimal initial ideal consists
of the five quadratic relations and

```text
y0w=0,             y1w=0.
```

There are no cubic or quartic initial relations, and the quintics have no
higher tails because `J^7=0`. Every filtered lift therefore has

```text
x0y1=A w,
x1y0=B w,
x1y1=C w,
y_i x1=sum_j T_ij k_j,
y_i w=0.                                                   (12)
```

The arrow changes

```text
x1 -> x1-B z x0,          y1 -> y1-A y0 z
```

kill the first two scalars. New terms in the third relation lie in the zero
small degree-six space. The weights

```text
wt(x0,x1,y0,y1)=(1,3,1,1)
```

make (12) homogeneous. Its initial forms generate the full associated-graded
ideal, so dimension comparison identifies the resulting graded quotient
with `A`. Wilson excludes finite global dimension. Profile D is the
opposite presentation.

### Profile A

For `a=b=1`, the quadratic quotient already has the required dimensions
through degree six. There are no minimal initial relations in degrees three,
four, or five; the only new initial relation is `z^3=0`. Put

```text
u=zx0,       p=y0z,       v=wx0,       q=y0w,
k=y0zx0,                         ell=y0wx0.
```

The full filtered spaces, not merely their degree-three quotients, are

```text
e0J4e0=<w>,              e0J6e0=0,
e1J4e1=<k,ell>,          e1J6e1=<ell>,
e0J3e1=<u,v>,            e0J5e1=<v>,
e1J3e0=<p,q>,            e1J5e0=<q>.                     (13)
```

Thus the complete possible filtered data are three small quadratic tails in
`<w>`, two large quadratic tails in `<k,ell>`, and the exact relation
`z^3=0`. Degree-three arrow changes kill the tails in `x0y1` and `x1y0`
and only alter the remaining coefficients.

Project `P` to `<A0,B0>`. Its rank is two or one.

In projection rank two, choose a basis

```text
r=A0+alpha C0,          s=B0+beta C0
```

and write, after the first gauge,

```text
r=U k+V ell,            s=U' k+V' ell.
```

Associativity gives

```text
r y1=C q       => C=0,
r y0=U q       => U=0,
x0 s=U' v      => U'=0.                                  (14)
```

The classes `q,v` are nonzero. The vanishings used in (14) are exact:
the graded cubic relations put `y1z,zx1` in `J^5`, hence
`y1w,wx1` lie in `J^7=0`, and then `y1v,qx1` vanish as well. Finally,

```text
x1 -> x1-V v,           y1 -> y1-V' q
```

remove the two sextic tails. The presentation is homogeneous in path length.

In projection rank one, choose

```text
r=A0+gamma B0,          s=C0,          gamma != 0,
r=U k+V ell,            s=U_s k+V_s ell.
```

Associativity at `x0s` and `x1r` gives `U_s=C=0`. A
degree-five change of `x1` removes `V ell` from `r`. The strictly positive
weights

```text
wt(x0,x1,y0,y1)=(1,3,1,3)
```

make every remaining relation homogeneous: the terms in `r` have weight
four, and those in `s` have weight six. Again the initial forms give the full
associated-graded ideal, so the weighted quotient is `A` and Wilson applies.

Profiles A--E are exhausted. Hence the entire graded-kernel `(3,2)` stratum
is impossible at finite global dimension over every field.

## Canonical implications

- Exclude every `(3,1)` and `(3,2)` associated-graded quadratic-kernel
  profile for the dimension-16 `(2,2)` arrow pair.
- Reduce that arrow pair to the three displayed `(2,1)` and `(2,2)`
  actual/graded cells.
- Record that all remaining `(2,2)`-arrow candidates have `J^5=0` and a
  nonzero large-corner quadratic-to-quartic tail.
