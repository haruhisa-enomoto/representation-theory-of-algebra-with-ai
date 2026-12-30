# Quadratic Hochschild transversality closes the first top-exact `D=4` family

Date: 2026-08-19T04:33:01+09:00

Agent: codex; general gate and sharpness family independently derived by
internal agents `claim57_line_global` and `x3_two_attack`, then audited
algebraically by lead codex

## Status

The top-exact quadratic gate below is proved/agent in the canonical optimized
rank-two `D=4` setting of Claims 44, 46, 49, and 51.  It uses the arbitrary-
field quadratic Hochschild transversality theorem recorded as
`cartan-determinant-counterexample:45`.  In particular it corrects and
supersedes Claim 57's former dimension-`108` numerical frontier: that entire
`p=2`, `r=s=1`, `Delta=0` family is impossible before any radical-tail
calculation.

The infinite family in the sharpness section is only exact formal dimension
and linear-map data.  It is not an algebra, an `A_infinity` realization, or a
counterexample.

## Setup

Order the two vertices as `(a,d)`, with the unique top corner
`e_a E^4 e_d`, and write

```text
             [ A  B ]                  [ 0  p ]
C(A)=        [ C  D ],          B_1=   [ q  0 ].       (1)
```

Write the remaining Betti layers as

```text
      [ z  t ]          [ x  h ]          [ 0  m ]
B_2= [ w z' ],   B_3=  [ 0  y ],   B_4=  [ 0  0 ].    (2)
```

Thus `z,z'` are the two diagonal `Ext^2` dimensions.  Let

```text
h_a=dim e_a J^2 e_a/e_a J^3 e_a,
h_d=dim e_d J^2 e_d/e_d J^3 e_d                   (3)
```

be the corresponding diagonal quadratic radical-layer dimensions.  Keeping
these two pairs of symbols separate is essential.

The Euler identity `I-B_1+B_2-B_3+B_4=C(A)^(-1)` gives

```text
w=C+q,       x=z+D+1,       y=z'+A+1,
h=t+m-(B+p).                                                   (4)
```

Consider canonical optimized cuts of sizes `(r,s)` as in Claims 49 and 51,
and assume that the chosen right cut is one-sided top-exact.

## The top-exact terminal rectangle

Claims 44 and 46 give the exact terminal rectangle

```text
(e_d E^2 e_a)^(rs)
   --(rho,lambda)-->
(e_d E^3 e_d)^r direct-sum (e_a E^3 e_a)^s
   --(L-R)-->
e_a E^4 e_d -> 0.                                      (5)
```

Top exactness makes `L` an isomorphism, so

```text
m=ry.                                                   (6)
```

The common-kernel vanishing in Claim 46 and
`rho(ker lambda)=ker L=0` make `lambda` injective.  Conversely, for every
`v` in its target, `(L^(-1)Rv,v)` lies in `ker(L-R)` and hence in the image
of `(rho,lambda)`.  Thus `lambda` is an isomorphism.  Claim 43 makes `R`
surjective, and exactness then makes `rho` surjective.  Taking dimensions in
(5) gives

```text
x=r(C+q),              y<=s(C+q),
z=r(C+q)-D-1,          z'<=s(C+q)-A-1.                 (7)
```

## The quadratic Hochschild gate

The two diagonal spaces of length-two paths both have dimension `pq`.
Minimal-relation duality gives the quadratic floors

```text
z >=pq-h_a,             z'>=pq-h_d.                    (8)
```

The quadratic-truncation Hochschild theorem says more than a dimension
bound: after rotating the two path-coordinate conventions, the two
quotient-dual radical spaces must be transverse.  Its Grassmann consequence
is

```text
h_a+h_d<=pq.                                             (9)
```

Equations (8)--(9) imply `z+z'>=pq`.  Combining this with (7) proves the
cap-free necessary condition

```text
Gamma=(r+s)(C+q)-(A+D+2)-pq >=0.                       (10)
```

Equivalently, put

```text
R_0=Cr-D,        S_0=Cs-A,        ell=r+s-p.            (11)
```

Using `AD-BC=-1`, Claim 51's integer `Delta` satisfies

```text
R_0 S_0+1=C(ell-Delta),
Gamma=R_0+S_0+ell q-2.                                 (12)
```

This form is useful for comparing the new quadratic gate with the earlier
Euler gate `Delta>=0`.

## Every `Delta=0`, `r+s=p` branch is empty

If `Delta=0` and `r+s=p`, then `ell=0` in (11).  Equation (12) gives

```text
R_0S_0=-1.
```

Since `R_0,S_0` are integers, `R_0+S_0=0`; hence (12) gives

```text
Gamma=-2.                                                (13)
```

This contradicts (10).  Thus **every** top-exact canonical branch with
`Delta=0` and `r+s=p` is impossible.  This is an infinite-family closure,
not merely a small-dimensional exclusion.

### The former Claim 57 family

The former Claim 57 assumed

```text
p=2,        r=s=1,        Delta=0,
C(A)=[[n,n+1],[n+1,n+2]]                                (14)
```

up to vertex exchange.  Here `r+s=p`, so the preceding theorem applies;
direct substitution in (10) also gives

```text
Gamma=-2.                                                (15)
```

for every `n` and every `q`.  Hence no such top-exact canonical branch
exists in any dimension.  In the notation of the former numerical argument,
top exactness gives `z=q-2` and `z'<=q`; the two floors then give
`h_a>=q+2` and `h_d>=q`, contradicting `h_a+h_d<=2q` directly.

The old dimension-`96`, `100`, `104`, and `108` tail analysis remains a
correct conditional calculation after omitting (9), but it no longer
describes a realizable frontier and is not canonical current state.

## Sharpness of the scalar gate

The determinant, Euler, `Delta`, and `Gamma` constraints are not jointly
contradictory once `r+s>p`.  For every integer `N>=6`, take

```text
C(A)=[[N+1,N],[N,N-1]],
(p,q)=(2,N-2),              (r,s)=(1,2),

B_2=[[N-2,0],[2N-2,N-2]],
B_3=[[2N-2,N-2],[0,2N]],
B_4=[[0,2N],[0,0]],
(h_a,h_d)=(N-2,N-2).                                    (16)
```

Then

```text
det C(A)=-1,              Delta=0,              Gamma=2N-4,
I-B_1+B_2-B_3+B_4=C(A)^(-1).                            (17)
```

Here `w=2N-2`, `x=rw=2N-2`, `y=m=2N`, and `y<=sw`.
The source and `V` side of the terminal rectangle both have dimension
`4N-4`, while its `U` and top sides both have dimension `2N`.  The two
quadratic floors are equalities:

```text
z=pq-h_a=N-2,             z'=pq-h_d=N-2.               (18)
```

Exact quadratic transversality can be imposed by choosing disjoint subspaces
of dimensions `N-2` and `N-2` which complement one another in the common
`pq=2N-4` path space.  The terminal rectangle can independently be made
split exact: take `lambda` to be an isomorphism, choose a surjection from its
target to the `2N`-dimensional top space, and define `rho` by the resulting
graph.  Thus neither the scalar gate, exact quadratic transversality, nor
isolated terminal exactness forces a contradiction.

## Exact remaining obstruction

The next condition is not another scalar inequality.  Claim 46 produces a
nonzero delayed off-diagonal relation class `xi`.  To use Claim 49, one must
couple that same class to the same top-exact adapted cuts and prove

```text
alpha xi=0=xi beta                                      (18)
```

together with vanishing of the matric Toda coset represented by
`m_3(alpha,xi,beta)`.  Then `xi` would lift to a nonzero class in
`Ext_A^2(K,Q)`, contradicting top exactness.  Separate quadratic
transversality, separate terminal-map exactness, and the `Gamma`/`Delta`
inequalities do not force this common-cut incidence.

## Evidence and dependencies

- The terminal-map rigidity used here is in
  [`2026-08-19-012530-the-first-top-exact-d4-delta-zero-frontier-starts-in-dimension-100.md`](2026-08-19-012530-the-first-top-exact-d4-delta-zero-frontier-starts-in-dimension-100.md),
  especially equations (5)--(11).  The present note corrects its claimed
  surviving frontier.
- Quadratic Hochschild transversality is proved in
  [`../../cartan-determinant-counterexample/notes/2026-07-27-150235-quadratic-truncation-hochschild-screen.md`](../../cartan-determinant-counterexample/notes/2026-07-27-150235-quadratic-truncation-hochschild-screen.md),
  especially the quotient formula and profile consequence.
- The cut Euler invariant `Delta` is Claim 51 and
  [`2026-08-18-184447-a-sign-sensitive-euler-gate-for-the-d4-same-cut-problem.md`](2026-08-18-184447-a-sign-sensitive-euler-gate-for-the-d4-same-cut-problem.md).

Dependencies: cartan-determinant-proof:44,
cartan-determinant-proof:46, cartan-determinant-proof:49,
cartan-determinant-proof:51, and cartan-determinant-counterexample:45.

## Canonical implications

- Replace Claim 57 by the general gate (10) and the cap-free exclusion of its
  former `p=2`, `r=s=1`, `Delta=0` family.
- Remove the dimension-`108` rank-two frontier from `LEDGER.md` and
  `ACTIVE.md`.
- The rank-two realization target is now the common-cut primary/Toda
  incidence in (18), after the simultaneous `Delta>=0` and `Gamma>=0`
  gates; scalar radical-tail searches are no longer the foreground route.
