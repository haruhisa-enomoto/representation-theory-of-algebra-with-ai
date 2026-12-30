# Dimension-sixteen graded `(2,2)` kernel closure

Date: 2026-07-23T13:46:19+09:00
Agent: codex
Status: proved/agent
Independent audits: `dim16_22_quadratic_classifier`,
`dim16_22_seed_deformations`, and `dim16_syzygy_theory`.

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix

```text
[[3,4],[4,5]]
```

and two arrows in each direction. If its radical-graded quadratic-kernel
dimensions are `(2,2)`, then `A` has infinite global dimension.

Together with claims 38--40, this excludes the entire dimension-16 `(2,2)`
arrow pair. A split-basic two-simple counterexample with this Cartan matrix
must therefore have opposite arrow counts `(2,3)` or `(3,3)`.

Paths below are multiplied left to right, with

```text
a,b:0->1,          c,d:1->0.
```

Syzygies are for right modules.

## Tight tail reduction

The remaining profile has radical layers

```text
G2=(2,2),       G3=(2,2),       G4=(0,2),       J^5=0.   (1)
```

Let

```text
R0 <= X tensor Y,       R1 <= Y tensor X,
X=<a,b>,                Y=<c,d>
```

be the small- and large-corner quadratic initial-relation planes. The small
relations are exact. Cubic relations cannot have tails because their next
possible tails have length five. Thus the only filtered data are

```text
tau:R1 -> D1=e1 J^4 e1,       dim R1=dim D1=2.           (2)
```

Impose the quadratic and cubic initial relations before the final quartic
relations. If the resulting large quartic quotient has dimension greater
than two, subtracting the two filtered quadratic lifts leaves a nonzero pure
minimal quartic relation. Its cubic relation coefficient is radical-killed
because the opposite quartic corner in (1) is zero. It therefore splits the
large simple from its own second syzygy. A finite-global-dimension candidate
must have the tight large quartic dimension two.

The same relation-vector argument gives the tail-valid factor tests used
below. For example, if `R0=aY`, then `R1 intersect (Y tensor a)=0`; if
`R0=Xc`, then `R1 intersect (c tensor X)=0`. Multiplying a possible quartic
tail once more always lands in `J^5=0`, so filtered tails do not change these
tests.

Changing arrow lifts by cubic classes changes (2) through the exact gauge

```text
Gamma = image[
  Hom(Y,G3^(1->0)) + Hom(X,G3^(0->1))
  -> Hom(R1,D1)
].                                                        (3)
```

If (3) removes the tail, all remaining relations are path-length
homogeneous. Wilson's graded determinant theorem then contradicts the target
determinant `-1` at finite global dimension.

We will also use this pure-quartic top-socle test. If a surviving large
cubic `h` satisfies `hX=0`, while one of `a h,b h` is nonzero before the
final small quartic relations, that opposite-side product becomes a pure
minimal relation when `G4^0=0`. Its relation vector has top-nonzero
coefficient `h`, killed by the radical, so the corresponding vertex simple
splits from its own second syzygy. The left-right mirror is identical.

## Scalar extension is safe here

It suffices to classify the tight jets over an algebraic closure. This is
valid even for a purely inseparable extension, for a reason special to the
split-basic setting.

Let `K/k` be any field extension and put `B=K tensor_k A`. Since

```text
A/rad(A) ~= k x k,
```

the ideal `K tensor rad(A)` is nilpotent and its quotient in `B` is
`K x K`. Hence

```text
rad(B)=K tensor rad(A).                                   (4)
```

The two simple `B`-modules are therefore the scalar extensions of the two
vertex simples of `A`. If `A` had finite global dimension, tensoring finite
projective resolutions of those two simples with `K` would give finite
projective resolutions of every simple `B`-module. Thus

```text
gldim(B)=infinity  implies  gldim(A)=infinity.            (5)
```

Tensoring also preserves all radical-layer dimensions and the tensor-space
intersections in the tight reduction.

## Algebraically closed jet classification

Work now over an algebraically closed field.

### The small pencil is regular

The plane `R0` cannot be a compression pencil. If `R0=aY`, then the factor
test and

```text
(R1 tensor Y) intersect (Y tensor R0)
  = (R1 intersect (Y tensor a)) tensor Y
```

make the universal large cubic quotient zero. If `R0=Xc`, the mirrored
argument makes the universal small cubic quotient zero. Both contradict
`G3=(2,2)`.

A regular line in the `2 x 2` matrix space is either a secant or a tangent
to the rank-one quadric. Thus, after arrow changes, `R0` is split or tangent.

### Compression large pencils

If `R1` has a common left factor, normalize

```text
R1=cX=<ca,cb>.
```

Modulo `X R1`, only the middle-`d` slice remains. The condition that the
universal small cubic quotient have dimension at least two forces the
projection of `R0` to `Xd` to have rank one. Its kernel is a line, normalized
to `k(ac)`. If its image is independent of `a`, elementary shears give

```text
R0=<ac,bd>;
```

if its image is `ka`, factor avoidance rules out `R0=aY` and shears give

```text
R0=<ac,ad+bc>.
```

The common-right-factor case is the mirror. Hence there are exactly four
compression types: row/column times split/tangent.

### Regular large pencil over a split small pencil

Normalize `R0=<ac,bd>`. The two pure-row intersections of the regular plane
`R1` must each be one-dimensional, since their sum is the dimension of the
universal small cubic quotient and neither can exceed one. Therefore

```text
R1=<c u,d v>
```

for a basis `u,v` of `X`. Write

```text
a=A u+B v,       b=C u+D v.
```

Reducing `Y R0` modulo `R1 Y`, the four possible independent coordinate
lines have coefficients `B,A,D,C`. The universal large cubic quotient can
have dimension at least two only if at most two of these coefficients are
nonzero. Invertibility makes the change matrix diagonal or anti-diagonal.
The only two cases are therefore

```text
same split:       R1=<ca,db>;
opposite split:   R1=<cb,da>.                              (6)
```

### Regular large pencil over a tangent small pencil

Normalize

```text
R0=<ac,ad-bc>.
```

Let `C,D:R1->X` be the two row projections. Modulo `R0 X`, the space
`X R1` is generated by `(D(r),0)` and `(C(r),D(r))`. The universal small
cubic quotient has dimension at least two only when

```text
rank D=1,       C(ker D)=image D.
```

Thus `R1=<c u,c v+d u>` for a basis `u,v`. Reducing `Y R0` modulo `R1 Y`
and imposing the other cubic dimension forces `a` to be proportional to
`u`. After shears and rescaling, the complete family is

```text
R1=<ca,da-kappa cb>,       kappa in k^*.                  (7)
```

The relative scale `kappa` is genuine; it cannot generally be normalized
away. In every case above, the universal cubic quotient already has
dimension exactly two. There are no omitted cubic supplements.

## Closing the classified jets

### Same split

For the same-split case in (6), one may take

```text
G3 at 0=<ada,bcb>,       G3 at 1=<cbc,dad>,
D1=<cbcb,dada>.
```

The four independent cubic arrow changes produce both basis tails on each
of `ca` and `db`. Hence `Gamma=Hom(R1,D1)`. Every tail is removable and
Wilson applies to the resulting path-length grading.

### Every tangent relative scale

Retain (7) and put

```text
p=adb, q=bdb,       r=cbd, s=dbd,
t=cbdb, w=dbdb.
```

The needed products are

```text
r a=0, r b=t, s a=kappa^2 t, s b=w,
c p=0, c q=t, d p=kappa t, d q=w.                       (8)
```

If the cubic corrections to `c` and `a` have relevant coefficients `v1`
and `q1`, their coupled contribution to (3) is

```text
delta(ca)              = (kappa^2 v1+q1)t,
delta(da-kappa cb)     = (...)t+(q1-kappa v1)w.
```

The second relation's `t`-coordinate is independently surjective, and the
displayed `2 x 2` determinant is, up to sign,

```text
kappa(1+kappa).                                         (9)
```

If `kappa!=-1`, every tail has normal form

```text
ca=beta w,       da=kappa cb.
```

All defining relations are homogeneous for the positive arrow weights

```text
(a,b,c,d)=(2,1,2,1).                                    (10)
```

If `kappa=-1`, every tail has normal form

```text
ca=beta w,       da+cb=alpha w.                          (11)
```

The shears

```text
b'=b+q0 a,       d'=d+r0 c
```

preserve both initial tangent planes and fix `w` in `D1`. Indeed, for
`A=cb` and `B=db`, one has `A^2=0`, `AB=t`, and `BA=-t`, so
`(B+(r0-q0)A)^2=B^2`. On (11) the shears act by

```text
(beta,alpha) -> (beta,alpha+(r0+q0)beta).                (12)
```

If `beta!=0`, choose `r0+q0=-alpha/beta`; only the `ca` tail remains and
(10) applies. If `beta=0`, only the second tail remains and the positive
weights are

```text
(a,b,c,d)=(3,1,3,1).
```

The zero tail is path-length graded. Thus every `kappa`, tail, and
characteristic is Wilson-excluded. In particular, (9)--(12) include the
characteristic-two collision `kappa=-1=1`.

### Compression pencils

For the four compression types, the pre-final small quartic quotient and a
top-socle witness are as follows:

```text
row-split:
  R0=<ac,bd>, R1=<ca,cb>,
  Q4^0=<adad,adbc>, h=dbc, hX=0, a h=adbc;

row-tangent:
  R0=<ac,ad+bc>, R1=<ca,cb>,
  Q4^0=<bdbc,bdbd>, h=dbc, hX=0, b h=bdbc;

column-split:
  R0=<ac,bd>, R1=<ca,da>,
  Q4^0=<adbc,bcbc>, h=adb, Yh=0, h c=adbc;

column-tangent:
  R0=<ac,ad+bc>, R1=<ca,da>,
  Q4^0=<adbd,bdbd>, h=adb, Yh=0, h d=adbd.
```

Each displayed quartic is nonzero before imposing `G4^0=0`, and therefore
becomes a pure minimal relation. The top-socle test splits the corresponding
simple from its own second syzygy. The annihilations remain exact for every
tail because all correction terms land in `J^5=0`.

### Opposite split

For the opposite-split case, gauge gives the all-parameter normal form

```text
ac=bd=0,
cb=alpha V,       da=beta U,
U=cadb,           V=dbca,
ada=bcb=cbc=dad=0,
adbc=bcad=0,
J^5=0.                                                    (13)
```

No nonvanishing condition on `alpha,beta` is used. Put

```text
M_a=aA,       M_b=bA,
K_a=Omega(M_a),       K_b=Omega(M_b).
```

With

```text
P1=<e1,c,d,ca,db,cad,dbc,U,V>,
```

the kernels of the projective covers by left multiplication with `a,b` are

```text
(K_a)_0=<c,cad,dbc>,       (K_a)_1=<ca,U,V>;
(K_b)_0=<d,cad,dbc>,       (K_b)_1=<db,U,V>.
```

The top of `K_a` is generated by `c,dbc`. In the cover

```text
P0^2 -> K_a,       (x,y) |-> c x+(dbc)y,
```

the submodule generated by `(0,b)` is `M_b`. A stable complement has bases

```text
vertex 0: <(bc,0),(0,ad)>;
vertex 1: <(bca,0),(b,-alpha a),(0,adb)>.
```

The parameter-dependent kernel check is

```text
c b-alpha(dbc)a=alpha V-alpha V=0.
```

Symmetrically, the cover

```text
P0^2 -> K_b,       (x,y) |-> d x+(cad)y
```

contains the copy of `M_a` generated by `(0,a)`, with stable complement

```text
vertex 0: <(ad,0),(0,bc)>;
vertex 1: <(adb,0),(a,-beta b),(0,bca)>.
```

The displayed bases are direct for all `alpha,beta`. Consequently

```text
M_a -> K_a -> M_b -> K_b -> M_a                         (14)
```

is a four-step syzygy-summand cycle.

## Conclusion

Over an algebraic closure, every tight factor-avoiding jet is one of:

```text
four compression types       -> pure-quartic self-syzygy summand;
same split                    -> gauge-surjective positive grading;
opposite split                -> explicit four-cycle;
tangent with arbitrary scale -> gauge/shear positive grading.
```

Equation (5) returns the conclusion to the original arbitrary field,
including inseparable characteristic-two cases. Hence every algebra in the
graded `(2,2)` kernel profile has infinite global dimension.

Targeted QPA calculations over `GF(2)` and `GF(5)` corroborated the finite
normal forms, the opposite-split cycle, and all nonzero tangent scales. They
are not premises of the proof.

## Canonical implications

- Exclude the full graded-kernel `(2,2)` profile for the dimension-16
  two-arrow-each-way target.
- Together with claims 38--40, exclude the entire dimension-16 `(2,2)` arrow
  pair over arbitrary fields.
- Move the structural dimension-16 attack to the `(2,3)` arrow pair, with
  `(3,3)` as the remaining larger-arrow case.
