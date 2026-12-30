# Dimension-sixteen `(2,3)` final-cell reduction over an arbitrary field

Date: 2026-07-23T15:48:00+09:00
Agent: codex
Status: proved/agent
Structural proof: `g43a42_classifier`; independently audited and expanded by
`dim16_22_quadratic_classifier` and the lead

## Outcome and exact boundary

Let `A` be a split basic finite-dimensional algebra over an arbitrary field
with Cartan matrix `[[3,4],[4,5]]`, opposite arrow counts `(2,3)`, finite
global dimension, and the sole `(2,3)` profile left by claim 46:

```text
G=(4,3),       Aker=(4,2),
(g2^0,g2^1 | g3^0,g3^1 | g4^0,g4^1)
  =(2,3 | 2,1 | 0,1),       J^5=0.
```

Write

```text
X=<a,b>:0->1,       Y=<c,d,e>:1->0,
R=R0^act=R0^gr <= X tensor Y,       dim R=4,
S=R1^act < T=R1^gr <= Y tensor X,   dim(S,T)=(2,3).
```

The nonzero tail `tau:T->W=G4^1` has kernel `S`. The small exact quadratic
kernel has one arbitrary-field orbit:

```text
R=<ad,ae,bc,ac-bd>.                              (1)
```

Equivalently, for a basis `u,v` of the small quadratic quotient, the only
nonzero products are

```text
ac=bd=u,       be=v.                             (2)
```

Moreover, if `F` is the functional selecting the one-dimensional `Y-X-Y`
cubic layer, then

```text
R^perp=<b* e*, a* c*+b* d*>,
F=gamma tensor (b* e*)                          (3)
```

for a nonzero `gamma in Y*`. If `ell:X->k` records multiplication from that
cubic layer to `W`, the exact remaining symbolic frontier is

```text
T <= ker(gamma tensor b*) intersect ker(e* tensor ell),
S=ker(tau)<T.                                    (4)
```

This is a structural reduction, not an arbitrary-field closure of the cell.
The triples `(T,S,tau)` in (4) still require orbit and syzygy classification.

## The two tests valid on the tailed kernel

For a tensor relation space, put

```text
L_X(R)={x in X:xY<=R},       R_Y(R)={y in Y:Xy<=R}.
```

Besides the four established top-summand tests on the exact kernels `(R,S)`,
finite global dimension requires

```text
T intersect (Y tensor L_X(R))=0,
T intersect (R_Y(R) tensor X)=0.                (5)
```

For the first test, write a filtered relation as `rho=t-h4` and split it
after its first `Y` arrow. If the `X` coordinates of `t` lie in `L_X(R)`,
then their products with `Y` vanish because `R` is exact. The cubic
coordinates of `h4` also vanish after multiplication by `Y`, since the small
quartic corner is zero and `J^5=0`. The resulting nonzero top relation vector
is radical-killed, so the same vertex simple splits from its second syzygy.
It recurs after two syzygies and has infinite projective dimension. The
second test is the opposite-algebra argument. The other two exact tests must
not be enlarged from `S` to `T`.

Put

```text
l=dim L_X(R),       r=dim R_Y(R).
```

Dimension in the six-dimensional tensor spaces and (5) gives `l,r<=1`.

## Neither full-factor radical can occur

Suppose `l=1` and choose `X=L_X(R) direct-sum kx`. The two three-planes
`T` and `Y tensor L_X(R)` are disjoint, so `T` is a graph over
`Y tensor kx`. Every `Y-X-Y` cubic functional vanishes on the full
`L_X(R)` row because that row lies in `R`. The graph relations then make it
vanish on the `x` row as well. This contradicts `dim G3^1=1`; hence

```text
L_X(R)=0.                                        (6)
```

Now suppose `D=R_Y(R)` is a line and put `E=Y/D`. Projection sends `T` to a
three-dimensional hyperplane `U<E tensor X`. Set

```text
P=R^perp <= X* tensor E*,       dim P=2,
U^perp=k v <= E* tensor X*.
```

The universal small cubic dual is

```text
Q_X^*=(P tensor X*) intersect (X* tensor k v).   (7)
```

It has dimension at least two because it surjects onto the dual of the
two-dimensional actual cubic layer. Since the second space in (7) itself has
dimension two, it lies in `P tensor X*`. If `v` has tensor rank two,
contracting its last factor forces `P=X* tensor E*`, contradicting
`dim P=2`. If `v=eta tensor alpha` has rank one, contraction forces
`P=X* tensor k eta`, creating another right radical in `E`. Therefore

```text
R_Y(R)=0.                                        (8)
```

Thus the two-plane `P=R^perp<X* tensor Y*` has no common left or right
radical.

## The pencil contains a rank-one tensor

View the cubic functional as

```text
F in Y* tensor P.
```

The quartic functional is `Omega=F tensor ell`. If `F` had left tensor rank
two, its right factors would span `P`. Quartic associativity would then put
`P tensor ell` inside `Q_X^*`. Because `P` has no common radical, this forces

```text
T^perp=Y* tensor ell,       T=Y tensor ker ell.
```

The cubic relation `F(T,Y)=0` would make all of `P` vanish on
`ker(ell) tensor Y`, contradicting (6). Hence

```text
F=gamma tensor G,       0!=G in P.              (9)
```

Assume that `P` contains no rank-one tensor. Then `G` has rank two. The
cubic relation gives `T<=ker(gamma) tensor X`, while quartic associativity
puts `image(G) tensor ell` in `T^perp`. A dimension count yields a covector
`delta` such that

```text
T^perp=gamma tensor X* + delta tensor ell.       (10)
```

For any `H in Q_X^*`, contract the last factor by a vector in `ker ell`.
Equations (7) and (10) make the contraction a rank-at-most-one element of
`P`, so it is zero under the assumption. Thus `H=K tensor ell` for some
`K in P`. Membership in (10) gives `image(K)<=image(G)`. An independent `K`
would make the whole pencil have a common right radical, so every `H` is a
multiple of `G tensor ell`. This contradicts `dim Q_X>=2`. Therefore `P`
contains a rank-one tensor.

The absence of common radicals now gives one orbit over the original field:
the other generator has rank two and its row-image plane complements the
rank-one image line. Suitable bases give

```text
P=<b* e*, a* c*+b* d*>,
```

whose annihilator is (1).

## The cubic factor is the unique rank-one line

It remains to identify `G` in (9). Suppose `G` has rank two. Repeating the
argument leading to (10), take a second element `H in Q_X^*` independent of
`G tensor ell` and contract its last factor along `ker ell`.

If the contraction is nonzero, it is a rank-one member of `P` with image
`k gamma`. The pencil above has the unique rank-one line `k(b*e*)`, so
`gamma` must be proportional to `e*`. But the row image of every rank-two
member of this pencil is complementary to `e*`, contradicting
`gamma in image(G)`.

If the contraction is zero, then `H=K tensor ell`. Independence makes `K`
independent of `G`, while (10) gives `image(K)<=image(G)`. The entire pencil
would then have the common right radical annihilating `image(G)`, contrary to
(8). Both alternatives are impossible. Thus `G` lies on the unique rank-one
line, proving (3).

## Tail gauge and the residual frontier

Let `V0=G3^0`, `V1=G3^1`, and `W=G4^1`. Multiplication defines nonzero maps

```text
beta:Y->V0*,       ell:X->k.
```

A cubic change of arrow lifts is a pair

```text
f:X->V0,       g:Y->V1.
```

Its derivative on `t=sum y_i tensor x_i` is

```text
D(f,g)(t)=sum_i beta(y_i)(f(x_i))
          +sum_i g(y_i)ell(x_i).                (11)
```

The annihilator of the full gauge image is

```text
ker beta tensor ker ell.                        (12)
```

Consequently `tau` is removable exactly when it vanishes on

```text
T intersect (ker beta tensor ker ell).          (13)
```

In the normal form (3), `ker beta=ker gamma`, and the cubic relation plus
quartic associativity give (4). If (13) holds, a unitriangular arrow change
kills the tail without creating a small quadratic tail or a degree-five
correction; the algebra becomes path-length graded and Wilson-excluded. A
remaining finite-global-dimension candidate must therefore have a genuinely
nonremovable tail on the intersection in (13).

## Canonical implications

- Replace the arbitrary four-dimensional small quadratic kernel in the final
  `(2,3)` cell by the unique normal form (1).
- Use (3)--(4) and the exact gauge criterion (13) as the symbolic frontier.
- Do not treat the complete `GF(2)` closure of this frontier as an
  arbitrary-field proof.
