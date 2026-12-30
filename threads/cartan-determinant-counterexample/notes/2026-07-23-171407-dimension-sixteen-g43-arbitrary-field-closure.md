# Arbitrary-field closure of the final dimension-sixteen `(2,3)` cell

Date: 2026-07-23T17:14:07+09:00
Agent: codex, with classification by `dim16_22_quadratic_classifier` and
independent audits by `dim16_22_seed_deformations` and `g43_cycle_audit`
Status: proved/agent

## Outcome

The residual `G=(4,3), Aker=(4,2)` cell of claim 47 has infinite global
dimension over every field. Together with claims 42--46, this closes the
complete dimension-sixteen `(2,3)` arrow-pair frontier over arbitrary
fields. A dimension-sixteen two-simple counterexample must therefore have
three arrows in each direction and lie in one of the four residual `(3,3)`
cells of claim 51.

The proof classifies every remaining quadratic three-plane and every
quadratic-to-quartic tail. Each presentation either becomes path-length
graded after an arrow-lift change, has strictly positive arrow weights, or
has an explicit cycle of direct summands in projective-cover syzygies. The
argument uses no algebraic closure, extraction of roots, or restriction on
the characteristic.

## Fixed quadratic normal form

Use left-to-right paths and the claim-47 normal form

```text
X=<a,b>:0->1,                 Y=<c,d,e>:1->0,
R=<ad,ae,bc,ac-bd>,
P=R^perp=<E,H>,
E=b*e*,                       H=a*c*+b*d*.
```

The final cubic and quartic dual tensors are

```text
F=gamma tensor E,             Omega=F tensor ell,
```

where `gamma in Y*` and `ell in X*` are nonzero. Put

```text
L=T^perp < Y* tensor X*,      dim L=3.
```

Then

```text
gamma tensor b* in L,         e* tensor ell in L.         (1)
```

By claim 52 the universal small cubic quotient is automatically tight, so
the following classification of `(gamma,ell,L)` is exhaustive rather than
only a quadratically tight subcase.

## Pair orbits and three-planes

The stabilizer of `P` acts on covectors by

```text
gamma=(C,D,E0) |->
  (uC-quD/s, puD/s, beta D/s+tE0),

ell=(A0,B0) |-> (pA0,qA0+sB0),
```

where `p,s,u,t` are nonzero and `q,beta` are arbitrary. If `ell(a)=0`,
normalize `ell=b`; the cases `D=0` and `D!=0` give

```text
(c,b), (e,b), (c+e,b), (d,b).
```

If `ell(a)!=0`, first normalize `ell=a`; the same split gives

```text
(c,a), (e,a), (c+e,a), (d,a), (c+d,a).
```

These reductions only divide by declared nonzero scalars and work in
characteristic two.

Write tensors in the ordered dual basis `ca,cb,da,db,ea,eb`. Solving the
two row conditions for the actual two-dimensional cubic dual gives exactly

```text
(c,a):
  <cb,ea,db+lambda eb>;  <cb,ea,eb>.

(e,a):
  <ea,eb,v>,  [v] in P((<c,d>) tensor X*).

(c+e,a):
  <ea,eb,cb>.

(c,b) or (c+e,b):
  <cb,eb,db+lambda ea>;  <cb,eb,ea>.

(d,b):
  <db,eb,cb>;  <db,eb,ea>.

(d,a):
  <db,ea,cb>;  <db,ea,eb>.

(c+d,a):
  <cb+db,ea,db>;  <cb+db,ea,eb>.

(e,b), first family:
  <ea,eb,v>,  [v] in P((<c,d>) tensor X*).

(e,b), second family:
  <eb,c m,d m+lambda ea>,
  [m] in P(X*),  lambda in k.                            (2)
```

For completeness, the automatic-tightness equation being solved is

```text
{(m,n) in X* direct-sum X*:
  c* tensor m in L,
  d* tensor m+e* tensor n in L},
```

whose dimension is exactly two by claim 52. Direct substitution in (2)
gives every solution, and any omitted three-plane gives dimension one.

## Tail gauge and exceptional loci

Put

```text
Z=ker(gamma) tensor ker(ell),      K=T intersect Z.
```

Changing arrow lifts by the two cubic classes adds to the tail functional
the restriction to `T` of

```text
Z^perp=gamma tensor X* + Y* tensor ell.
```

Consequently the nonremovable tail quotient is canonically `K*`. Since
`K^perp=L+Z^perp` and `dim Z^perp=4`,

```text
dim K=dim(L intersect Z^perp)-1.                          (3)
```

The complete calculation is

| pair | `L` family | primal basis of `K` |
|---|---|---|
| `(c,a)` | `<cb,ea,db+lambda eb>` | `eb-lambda db` |
|  | `<cb,ea,eb>` | `db` |
| `(e,a)` | `<ea,eb,v>` | kernel in `<cb,db>` of the `b`-column of `v` |
| `(c+e,a)` | `<ea,eb,cb>` | `db` |
| `(c,b)` | `<cb,eb,db+lambda ea>` | `<da,ea>` if `lambda=0`; otherwise `da` |
|  | `<cb,eb,ea>` | `da` |
| `(c+e,b)` | first family | `<da,ca-ea>` if `lambda=0`; otherwise `da` |
|  | second family | `da` |
| `(d,b)` | `<db,eb,cb>` | `<ca,ea>` |
|  | `<db,eb,ea>` | `ca` |
| `(d,a)` | `<db,ea,cb>` | `eb` |
|  | `<db,ea,eb>` | `cb` |
| `(c+d,a)` | `<cb+db,ea,db>` | `eb` |
|  | `<cb+db,ea,eb>` | `cb-db` |
| `(e,b)` | `<ea,eb,v>` | kernel in `<ca,da>` of the `a`-column of `v` |
|  | `<eb,c m,d m+lambda ea>` | `0` if `m(a)!=0`; `<ca,da>` if `[m]=[b]` |

Thus `dim K=2` occurs only for

```text
(e,a), v in <ca,da>;
(c,b)/(c+e,b), first family with lambda=0;
(d,b), L=<db,eb,cb>;
(e,b), first family with v in <cb,db>;
(e,b), second family with [m]=[b].                       (4)
```

Every zero class in `K*` is removable and gives a path-length grading. In
each two-dimensional case the residual action on `P(K*)` is Borel, with
the invariant line and its complement as its two orbits over the original
field. This remains true in the second `(e,b)` family when `lambda!=0`:
preserving `lambda` identifies two diagonal parameters but leaves the shear
arbitrary.

## Positive gradings

After tail gauge and the two Borel reductions, the following strictly
positive weights handle all listed families. They make every quadratic
relation, both cubic quotient spaces, the quartic line, and the surviving
quadratic-to-quartic relation homogeneous.

| families | `(wt(a),wt(b),wt(c),wt(d),wt(e))` |
|---|---|
| all `(e,a)` and the first `(e,b)` family | `(1,1,3,3,1)` |
| `(c,b)` and `(c+e,b)`, generic orbit | `(2,1,1,2,1)` |
| `(c,b)` and `(c+e,b)`, second Borel orbit | `(3,1,1,3,1)` |
| second `(e,b)` family with `[m]=[b]` | one of the preceding two rows |
| second `(d,a)` family | `(1,3,3,1,1)` |

If `[m]!=[b]` in the second `(e,b)` family, (3) gives `K=0`, so that case
is already path-length graded. Wilson's theorem excludes finite global
dimension with determinant `-1` in every row of this table.

## Syzygy cycles for the remaining families

All modules in this section are right modules. Put

```text
u=ac=bd,       v=be,
```

with the equality interpreted in the relevant normal form. Let `M_b` be
the `(1,1)` module whose only nonzero arrow is `b`, let `S0` be the
vertex-zero simple, and put

```text
U=P0/e0J^2.
```

Thus `U` has dimension vector `(1,2)`, with `a,b` its coordinate arrows.
Every arrow in the displayed cycles below means direct-summand occurrence
in the next projective-cover syzygy.

### The `(c,a)` first family

Here

```text
L=<cb,ea,db+lambda eb>,
h=cbe,       w=ha,
eb-lambda db=delta w,       delta!=0,
p=ub,        q=va,          vb=lambda p.
```

For `N=aA=<a,u,p>`, the complete kernel of `P0->M_b` is

```text
K_0=<u,v>,       K_1=<a,p,q>
  =N direct-sum <v-lambda u,q>.
```

The second summand is the analogous one-arrow module `M_a`. The complete
kernel of the cover `P1->N`, `x|->ax`, is

```text
K_0=<d,e,h>,     K_1=<db,ea,w>
  =<d,db> direct-sum <e-lambda d,h;ea,w>.
```

Both summands are stable; the only mixed-looking product is
`(e-lambda d)b=delta w`. Since `<d,db>` is `M_b`, this gives

```text
M_b -> N -> M_b.                                          (5)
```

### The `(d,b)` first family

For `L=<db,eb,cb>`, the complete cover kernel of `M_b` is

```text
K_0=<u,v>,       K_1=<a,ub,vb>
  =<v,vb> direct-sum <a,u,ub>.
```

The first stable summand is `M_b`, so

```text
M_b | Omega(M_b).                                         (6)
```

This works for every nonzero functional on the two-plane `K=<ca,ea>`.

### Four uniform three-cycles

The following four second families all satisfy `uX=0`:

```text
(c,a):       L=<cb,ea,eb>;
(c+e,a):     L=<ea,eb,cb>;
(d,b):       L=<db,eb,ea>;
(c+d,a):     L=<cb+db,ea,eb>.
```

The cover

```text
Phi:P1^2 -> rad(P0),       Phi(x,y)=a x+b y
```

has the complete vertex-zero kernel basis

```text
r1=(d,0), r2=(e,0), r3=(0,c), r4=(c,-d),
r5=(h,0), r6=(0,h).                                      (7)
```

In the `(c,a)` row its vertex-one kernel is

```text
<(cb,0),(ea,0),(eb,0),(w,0),(0,cb),(0,w)>.
```

The copy

```text
U_0=<r2>,       U_1=<(ea,0),(eb,0)>
```

has the stable complement

```text
C_0=<r1,r3,r4,r5,r6>,
C_1=<(cb,0),(w,0),(0,cb),(0,w)>.
```

For `(c+e,a)`, replace the displayed copy of `U` by

```text
U_0=<(e-c,d)>,
U_1=<(ea,0),(eb-cb,delta w)>;
```

the same complement is stable because `cbe=ebe=h`. For `(d,b)` replace
each surviving `cb` in the complement by `db`. For `(c+d,a)` make the
same replacement after choosing `db` for the surviving quadratic class.
In all cases (7), the indicated copy of `U`, and its complement exhaust the
whole kernel componentwise; direct arrow multiplication preserves both
summands.

Finally the complete kernel of `P0->U` is

```text
e0J^2=k u direct-sum vA,
```

and `ku=S0` because `uX=0`. Hence all four rows have the cycle

```text
S0 -> rad(P0) -> U -> S0.                                 (8)
```

### The `(d,a)` first family

Here

```text
L=<db,ea,cb>,      ca=da=0,
eb=delta w,        delta!=0,
h=dbe,             w=ha,
p=ub,              q=va.
```

As above, `Omega(M_b)` contains `N=aA=<a,u,p>`. The complete kernel
`A=Omega(N)` has bases

```text
A_0=<d,e,h>,       A_1=<db,ea,w>,
```

with nonzero products

```text
d b=db,   db e=h,   h a=w,   e a=ea,   e b=delta w.
```

For `Psi:P0^2->A`, `Psi(x,y)=dx+ey`, the complete kernel is

```text
K_0=<(u,0),(0,u),(0,v)>,
K_1=<(a,0),(p,0),(0,p),(0,q),
      y=(q,0)-delta^(-1)(0,b)>.
```

It is the stable direct sum

```text
N_0=<(u,0)>,              N_1=<(a,0),(p,0)>,
B_0=<(0,u),(0,v)>,        B_1=<y,(0,p),(0,q)>.
```

Indeed

```text
y d=-delta^(-1)(0,u),     y e=-delta^(-1)(0,v),
(0,u)b=(0,p),             (0,v)a=(0,q).
```

The complete kernel of the cover `P1->B` is

```text
<c,h;cb,w>=<c,cb> direct-sum <h,w>
           ~=M_b direct-sum M_a.
```

Thus

```text
M_b -> N -> A -> B -> M_b.                                (9)
```

Only the declared nonzero scalar `delta` is divided by.

### The `(c+d,a)` first family

The leading covers through `N`, `A`, and `B` have the same complete kernel
bases as in the preceding case. Define the common nonzero cubic class by

```text
h=cbe=dbe,       w=ha.                                    (10)
```

This equality, rather than the generally false notation `(c+d)be`, is
essential in characteristic two. The cover kernel of `B` is now the stable
string module

```text
C_0=<c,h>,       C_1=<cb,w>,
c b=cb,          cb e=h,       h a=w.
```

For `P0->C`, `x|->cx`, the complete kernel is

```text
K_0=<u>,         K_1=<a,p>=N.
```

Therefore

```text
N -> A -> B -> C -> N.                                    (11)
```

Equations (5)--(11) give a finite cycle of nonzero direct summands in every
remaining family. Such a module cannot have finite projective dimension,
so the algebra cannot have finite global dimension.

## Exhaustiveness and audit

The nine pair types are disposed of as follows:

```text
(c,a)       two-cycle (5) or three-cycle (8);
(e,a)       positive grading;
(c+e,a)     three-cycle (8);
(c,b)       positive grading;
(e,b)       removable or positive grading;
(c+e,b)     positive grading;
(d,b)       self-cycle (6) or three-cycle (8);
(d,a)       four-cycle (9) or positive grading;
(c+d,a)     four-cycle (11) or three-cycle (8).
```

This covers every projective parameter `v` and `m`, every value of
`lambda`, every tail class in `K*`, and every characteristic.

Two agents independently reconstructed the load-bearing cover kernels,
checked that the displayed bases exhaust them componentwise, and verified
that every summand and complement is arrow-stable. They also checked the
pair-family coverage, the Borel tail reductions, and characteristic-two
signs. The second audit caught and corrected the notation in (10). Separate
`GF(2)` QPA probes reproduced the predicted cycle lengths, but those probes
are corroboration only and are not used in the arbitrary-field proof.

## Canonical implications

- Close the final `G=(4,3), Aker=(4,2)` cell over every field.
- Close the entire dimension-sixteen `(2,3)` arrow pair over every field.
- Restrict the dimension-sixteen two-simple counterexample frontier to the
  four residual `(3,3)` cells of claim 51.
