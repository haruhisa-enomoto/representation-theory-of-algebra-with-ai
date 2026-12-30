# Rank-one closure and rank-two reduction in `G=(8,5), Aker=(7,5)`

Date: 2026-07-23T18:32:38+09:00
Agent: codex, with proof by `dim16_22_seed_deformations`
Status: proved/agent for the rank-one closure and the stated rank-two
subcases; finite-field evidence is identified separately

## Outcome

In the dimension-sixteen cell

```text
G=(8,5),       Aker=(7,5),
```

the invariant transverse part of the small quadratic-to-quartic tail has
rank one or two. The rank-one branch is impossible over every field: two
explicit nonprojective modules satisfy

```text
R | Omega(M),       M | Omega(R).                         (1)
```

For a rank-two tail, writing `N=rad(P0)` gives the exact parameter-free
split

```text
Omega(N)=R direct-sum R direct-sum U.                     (2)
```

On the cubic-tight rank-two locus, a secondary intersection dimension
`delta` lies in `{1,2,3}`. If `delta=1`, then

```text
U direct-sum U | Omega^2(U).                              (3)
```

For `delta=2`, an exact row-projection criterion closes the complete
no-rank-jump sublocus by

```text
U | Omega^2(U).                                           (4)
```

The rank-jump sublocus is genuine: the `U` recurrence can fail in
characteristics two and three. The strongest remaining candidate is the
different recurrence `R | Omega^2(R)`, which is computationally supported
but is not asserted here.

All syzygies below are for right modules and paths multiply left-to-right.
As usual, a nonprojective module splitting from a positive syzygy forces
infinite global dimension.

## Common normal form

Let

```text
X=<a,b,f>:0->1,       Y=<c,d,e>:1->0,
z=ac,       p=aca,       q=cac,       w=acac.
```

The large quadratic quotient is

```text
E=(Y tensor X)/T=k u direct-sum V,
u=ca,       dim V=3,       dim T=5,
```

and `T` has zero `ca` coefficient. If `zeta:E->k` is the `u` coordinate,
then the only surviving cubic paths are `p,q` and

```text
a ell=zeta(ell)p,       ell c=zeta(ell)q,
aq=w,       qX=0,       VY=0,       caca=0.               (5)
```

After tail gauge, the small products are

```text
ad=ae=bc=be=fc=fd=0,       bd=w,

rank one: fe=0,
rank two: fe=w.                                           (6)
```

The projectives have components

```text
P0 e0=<e0,z,w>,       P0 e1=<a,b,f,p>,
P1 e0=<c,d,e,q>,      P1 e1=<e1> direct-sum E.
```

Put `R=rad(P1)`, so

```text
R e0=Y direct-sum kq,       R e1=E.                       (7)
```

For `t in T`, write `A(t),B(t),F(t) in Y` for its `a,b,f`
columns. The `c` coordinate of `A(t)` is zero.

## Arbitrary-field rank-one cycle

When the tail has rank one, `fA=kf` is a copy of `S1` and

```text
rad(P0)=kf direct-sum M,
M e0=<z,w>,       M e1=<a,b,p>.                           (8)
```

The nonzero actions in `M` are

```text
ac=z,       bd=w,       za=p,       pc=w.                 (9)
```

### The split `R | Omega(M)`

Use the projective cover

```text
P1 direct-sum P1 -> M,       (x,y) |-> ax+by.
```

Its full kernel is

```text
Omega(M)e1=V direct-sum E,

Omega(M)e0=
 <(d,0),(e,0),(0,c),(0,e),(q,-d),(0,q)>.                 (10)
```

It decomposes as `U0 direct-sum R'`, where

```text
U0 e0=<(d,0),(e,0)>,       U0 e1=V direct-sum 0,

R' e0=<(0,c),(0,e),(q,-d),(0,q)>,
R' e1=0 direct-sum E.                                    (11)
```

The isomorphism `R->R'` is

```text
c |->(0,c),       d |->(-q,d),       e |->(0,e),
q |->(0,q),       E |->0 direct-sum E.                   (12)
```

Thus the first split in (1) is an actual stable direct decomposition, not
only a composition-factor match.

### The split `M | Omega(R)`

Use the cover

```text
P0^3 -> R,       (x_c,x_d,x_e) |->cx_c+dx_d+ex_e.
```

Its complete kernel is

```text
Omega(R)e0=
 {(0,lambda z,mu z)} direct-sum {(r_cw,r_dw,r_ew)},

Omega(R)e1=T direct-sum {(r_cp,r_dp,r_ep)}.               (13)
```

For `t in T`, `x in <d,e>`, and `y,r in Y`, the nonzero actions are

```text
t c=zA(t),       t d=wB(t),
(zx)a=px,        (pr)c=wr.                                (14)
```

The exact rank-one top test

```text
T intersect (Y tensor kf)=0                              (15)
```

says that

```text
(A,B):T -> <d,e> direct-sum Y                            (16)
```

is an isomorphism between five-dimensional spaces. Choose
`0!=ell in <d,e>` and the unique `tau,sigma in T` with

```text
(A(tau),B(tau))=(ell,0),
(A(sigma),B(sigma))=(0,ell).                              (17)
```

Then

```text
<z ell,w ell> direct-sum <tau,sigma,p ell>                (18)
```

is a copy of `M` in (13). Choose `h in Y*` with `h(ell)=1` and define

```text
Pi0(zx+wy)=h(x)z+h(y)w,
Pi1(t+pr)=h(A(t))a+h(B(t))b+h(r)p.                        (19)
```

Equations (14) show that `Pi` respects every arrow action, and (17) makes
its restriction to (18) the identity. This proves the second split in
(1), closing the rank-one tail over the original field.

## Rank-two first kernel

Now `fe=w` and put `N=rad(P0)`, with

```text
N e0=<z,w>,       N e1=<a,b,f,p>.
```

The cover `P1^3->N`, `(x,y,r)|->ax+by+fr`, has kernel equations

```text
x_c=0,       x_q+y_d+r_e=0                               (20)
```

at vertex zero, and vertex-one kernel `V direct-sum E direct-sum E`.
The two copies of `R` in (2) are

```text
R_b:
c |->(0,c,0),       d |->(-q,d,0),       e |->(0,e,0),
q |->(0,q,0),       E |->0 direct-sum E direct-sum 0;

R_f:
c |->(0,0,c),       d |->(0,0,d),       e |->(-q,0,e),
q |->(0,0,q),       E |->0 direct-sum 0 direct-sum E.    (21)
```

Their stable complement is

```text
U e0=<(d,0,0),(e,0,0)>,       U e1=V direct-sum0 direct-sum0.
                                                                    (22)
```

Only the arrows in `X` act on `U`, through the quotient map
`<d,e> tensor X->V`; every `Y` action is zero.

## Tight rank-two secondary invariant

Let

```text
D=<d,e>,       B0=<b,f>,
K=T intersect (D tensor X),
K0=T intersect (D tensor B0).                            (23)
```

On the cubic-tight locus the row-`c` and column-`a` projections of `T` are
surjective, and hence

```text
dim K=3,
delta=dim K0 in {1,2,3},
dim A(K)=3-delta.                                        (24)
```

The cover `P0^2->U` gives the full first kernel

```text
Omega(U)e0=D_z direct-sum D_w,
Omega(U)e1=K direct-sum D_p,                             (25)
```

with actions

```text
k c=zA(k),       k d=wB(k),       k e=wF(k),
(zx)a=px,        (py)c=wy.                               (26)
```

Its top is `S0^(delta-1) direct-sum S1^3`. Choose a complement
`D=A(K) direct-sum L`; the full second cover is

```text
P0 tensor L direct-sum P1 tensor K -> Omega(U).           (27)
```

Writing a vertex-zero element as

```text
(ell_top,ell_z,ell_w; k_c,k_d,k_e,k_q),
```

the complete second-kernel equations are

```text
ell_top=0,       A(k_c)=0,
ell_z+B(k_d)+F(k_e)+A(k_q)=0.                            (28)
```

At vertex one the kernel consists of the `P0` components in `b,f,p`,
the space `V tensor K`, and `u tensor K0`; the `P0` component in `a`
vanishes. In particular,

```text
dim Omega^2(U)=(3 delta+5,4 delta+6).                    (29)
```

## The proved `U` recurrences

If `delta=1`, choose `K=kk0 direct-sum s(D)`, where `K0=kk0` and
`A o s` is the identity. For `k_i=s(d),s(e)` and
`v=lambda d+mu e`, set

```text
k_q(v)=-s(B(lambda k_i)+F(mu k_i)).                       (30)
```

The vertex-zero vectors

```text
d tensor lambda k_i+e tensor mu k_i+q tensor k_q(v)
```

together with `V tensor k k_i` at vertex one form a copy of `U` in
`Omega^2(U)`. Projection along the functional dual to `k_i`, on the
`k_d,k_e` and `V tensor K` coordinates, is an `A`-linear retraction. The
two choices `i=1,2` give (3).

Now suppose `delta=2`. Put `A0=A(K)`, choose `D=A0 direct-sum L`, and
define

```text
P(k)(lambda d+mu e)=lambda B(k)+mu F(k),
theta(k)=pr_L o P(k):K->Hom(D,L).                         (31)
```

The exact no-rank-jump condition is

```text
rank theta=rank(theta|K0),                               (32)
```

equivalently there is `k notin K0` with `theta(k)=0`. Normalize `A(k)`
as a basis of `A0` and write `P(k)v=rho(v)A(k)`. Then

```text
i0(v)=d tensor lambda k+e tensor mu k-q tensor rho(v)k,
i1(x)=x tensor k                                          (33)
```

defines a copy of `U` in (28). The quotient functional
`K->K/K0=k` on the `k_d,k_e` and `V tensor K` coordinates gives the
retraction, proving (4).

## Exact residual and finite evidence

The remaining tight rank-two cases are:

```text
delta=2 with rank theta>rank(theta|K0),
delta=3.                                                  (34)
```

The rank jump in (34) is not a proof artifact. In the exact `GF(2)` list,
80 of the 278 tight `delta=2` orbits have a jump, and targeted ungraded
examples need not contain `U` in `Omega^2(U)`. Over `GF(3)`, the top-safe
tight presentation

```text
T=<db,eb,da+ef,cb+df+ea,cf>                              (35)
```

also has `delta=2`, a rank jump, neither a positive grading nor a recursive
guard, and no `U` recurrence. QPA nevertheless finds two copies of `R` in
`Omega^2(R)` for (35).

Across targeted `GF(2)` representatives of every cubic type and every
`delta`, QPA likewise finds `R | Omega^2(R)`. This is useful evidence for
the next symbolic lemma, but it is neither exhaustive nor an arbitrary-field
claim.

## Canonical implications

- Remove the entire rank-one transverse-tail branch of
  `G=(8,5), Aker=(7,5)` over arbitrary fields.
- In the rank-two cubic-tight branch, remove `delta=1` and the exact
  `delta=2` no-rank-jump locus.
- Retain every cubic-excess rank-two form, the tight rank-jump and `delta=3`
  cases, and the possibility that `R | Omega^2(R)` may close them uniformly.
