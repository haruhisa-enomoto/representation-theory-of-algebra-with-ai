# Dimension-sixteen `(2,3)` long-profile closure

Date: 2026-07-23T15:24:45+09:00
Agent: codex
Status: proved/agent
Structural proofs: `dim16_22_quadratic_classifier` and
`dim16_22_seed_deformations`; rank-one branch independently audited by
`dim16_22_quadratic_classifier` and synthesized by the lead

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix `[[3,4],[4,5]]` and opposite arrow counts `(2,3)`. None of
the five still-live incidences in the two long Peirce profiles can have finite
global dimension:

```text
G=(5,4), Aker=(4,2),(4,3),(4,4),
  layers (1,2 | 1,1 | 1,2 | 1,0),

G=(5,3), Aker=(4,2),(4,3),
  layers (1,3 | 1,1 | 1,1 | 1,0).
```

Here `G` records the radical-graded quadratic-kernel dimensions and `Aker`
the actual quadratic zero-relation dimensions. In both profiles `J^6=0` and
the one-dimensional fifth layer allows a cubic-to-quintic correction. The
proof below keeps that correction, as well as every quadratic-to-quartic
tail. It uses only arbitrary-field linear algebra and characteristic-free
arrow changes.

The rank-two small quadratic multiplication is impossible. In rank one,
every surviving filtered presentation either triggers an exact-kernel
second-syzygy test or is homogeneous for positive arrow weights. Wilson's
theorem then excludes determinant `-1` at finite global dimension.

Consequently the sole unresolved `(2,3)` incidence is the short cell

```text
G=(4,3),       Aker=(4,2),
layers (2,3 | 2,1 | 0,1),       J^5=0.
```

## Rank-two small multiplication

Write

```text
X=<a,b>:0->1,       Y=<c,d,e>:1->0,
R=R0^gr <= X tensor Y,       T=R1^gr <= Y tensor X.
```

If the surviving small quadratic form has rank two, choose bases over the
original field so that

```text
R=<ad,ae,bc,be,ac-bd>,       R_Y(R)=k e.          (1)
```

For `r=sum y_j tensor x_j` in `T`, set

```text
Theta_r(x)=sum_j B(x,y_j)x_j.
```

The universal `X-Y-X` cubic quotient is

```text
Q_X=X / sum_(r in T) image(Theta_r).             (2)
```

Its required one-dimensional quotient forces all images in (2) into a
common line. After a change of `X`-basis, this gives

```text
T <= P=<ca,da,ea,eb>.                            (3)
```

For `G=(5,4)`, dimension makes `T=P`. Its reverse cubic consequences span
all of `Y`, so the universal `Y-X-Y` quotient is zero, contradicting the
required one-dimensional layer. This closes all three rank-two `(5,4)`
incidences before filtered tails enter.

For `G=(5,3)`, the nonzero reverse quotient leaves exactly two
arbitrary-field planes:

```text
N=<ea,eb,ca>,       O=<ea,eb,da>.                (4)
```

Put `z=ac=bd`, `p=zb`, `u=z^2`, and `w=ub`. In type `N`, put `q=dz` and
`v=qb`; in type `O`, put `q=cz` and `v=qb`. These elements span the forced
cubic, quartic, and quintic layers. Their multiplication tables retain all
quadratic-tail consequences, so there is no independent omitted
cubic-to-quintic parameter.

The general small tail `R->ku` and large tail `T->kv` have eight scalar
coordinates. Cubic arrow changes remove all but four invariants in type `N`
and five in type `O`. Associativity kills every invariant in type `N`, so the
presentation becomes path-length graded. In type `O`, associativity reduces
the data to

```text
bc=lambda u,
ad=ae=be=0,       ac=bd,
ea=eb=da=0.                                      (5)
```

If `lambda=0`, this is graded. If `lambda!=0`, the actual kernels in these
arrow lifts satisfy

```text
R_Y(R0^act)=k e,
R1^act contains e tensor X,
```

so the fourth exact-kernel top-summand intersection is nonzero. Thus both
planes in (4), for both possible large-tail ranks, have infinite global
dimension.

## Rank-one normalization retains the fifth layer

Now normalize the rank-one small multiplication by `B(a,c)=1` and put

```text
D=<d,e>.
```

Cubic arrow gauge and radical shears give the exact filtered products

```text
ad=ae=bc=be=0,
bd=w=(ac)^2.                                     (6)
```

Let `z=ac` and `t=cac`. Then

```text
at=w,       bt=0,       R_Y(R0^act)=k e.         (7)
```

Associativity with the nonzero quartic `w=a(ca)c` shows that the large
graded quadratic kernel has no `ca` projection:

```text
T <= D tensor X + k cb.                          (8)
```

### The branch `T<=D tensor X`

The fourth exact-kernel test either fires immediately or forces the actual
large kernel `K` to have dimension two and project isomorphically onto
`d tensor X`. Before its single cubic relation, the small cubic quotient is
`zX`. Let `L<X` be the leading line of that relation and allow an arbitrary
quintic tail:

```text
z ell=eta5,       ell in L.
```

Multiplication by `z` kills the tail in filtration seven, since `J^6=0`, and
hence

```text
G5^0=wX/wL.                                       (9)
```

For an exact relation `r=dx+ey` in `K`, equations (6)--(7) give

```text
0=br=wx.
```

By (9), `x` lies in the line `L`. This contradicts the two-dimensional image
of `K->d tensor X`. Thus this whole branch is impossible even with the
cubic-to-quintic tail.

### The branch with a `cb` projection

Multiplying a `cb`-leading graded relation on the left by `p=aca` gives

```text
wb=0,       G5^0=k wa.                            (10)
```

The possible quartic tail vanishes after this multiplication because the
result has length seven. Equations (6) and (10) then show, first for the
actual kernel and then for its graded enlargement, that

```text
T <= W0=<cb,db,ea,eb>.                            (11)
```

The fourth exact-kernel test forces `dim K=2`. Projection along `e tensor X`
and radical shears put it in the graph form

```text
K=<cb+alpha ea, db+gamma ea>.                    (12)
```

An exact `cb`-leading member of `K`, after removing its quartic tail, gives
`acb=0` exactly. Thus the killed small cubic carries no hidden multiple of
`wa`. The two cubic arrow changes

```text
b -> b+u aca,       c -> c+v t
```

surject onto the possible `cb` quartic tail `<ta,tb>`; the first change is
compensated by `c->c-u d`. These formulas work unchanged in characteristic
two.

For `G=(5,4)`, equation (11) gives `T=W0`; the remaining relations are
homogeneous for

```text
wt(a)=wt(b)=wt(c)=1,       wt(d)=wt(e)=3.        (13)
```

The cells with larger `K` had already triggered the exact-kernel test, so
this closes all three `(5,4)` incidences.

For `G=(5,3)`, one has

```text
T=K+k(e x).
```

If `x` is not proportional to `b`, normalize it to `a`; if `x=b` and
`gamma!=0`, the characteristic-free shear

```text
c -> c+lambda d,
b -> b-lambda aca,       lambda=-alpha/gamma
```

kills `alpha` while preserving (6). The case `gamma=alpha=0` is already in
the same homogeneous form. All of these cases use (13).

The sole exceptional graph has `x=b`, `gamma=0`, and, after rescaling,
`alpha=1`. Its residual relations are

```text
cb+ea=0,       db=0,       eb=q4,
```

where the quartic line has two parabolic orbits:

```text
q4=tb:  (wt(a),wt(b),wt(c),wt(d),wt(e))=(1,3,1,1,3),
q4=ta:  (wt(a),wt(b),wt(c),wt(d),wt(e))=(1,2,1,2,2).
```

Both weight vectors are strictly positive and make every relation,
including `bd=(ac)^2`, homogeneous. This closes both `(5,3)` incidences.

## Canonical implications

- Remove all five long-profile incidences from the dimension-sixteen `(2,3)`
  frontier.
- Retain only the short `G=(4,3), Aker=(4,2)` cell in this arrow pair.
- The proof is field-uniform and does not use the later `GF(2)` reconnaissance
  of that final short cell.
