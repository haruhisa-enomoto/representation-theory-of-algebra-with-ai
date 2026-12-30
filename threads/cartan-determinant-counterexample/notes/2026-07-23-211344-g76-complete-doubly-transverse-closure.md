# Complete closure of the doubly transverse `G=(7,6), Aker=(7,5)` cell

Date: 2026-07-23T21:13:44+09:00
Agent: codex, with proof by `g43_cycle_audit` and an independent block-retraction audit
Status: proved/agent

## Outcome

Claims 54 and 56 reduced the dimension-sixteen cell

```text
G=(7,6),       Aker=(7,5)
```

to the doubly transverse rank-one incidence over two small quadratic
pencils. Both pencils are impossible over every field and for every
compatible nonzero large tail:

```text
P_A=<a*d*,b*e*+c*f*>:
  Delta=0             => U | Omega_A^2(U),
  Delta!=0, rho=0     => V | Omega_A^2(V),
  Delta rho!=0        => V | Omega_A^4(V);

P_B=<a*d*,a*f*+b*e*+c*d*>:
  K=Omega(rad P1)     => K | Omega_A^2(K).              (1)
```

The `P_B` recurrence uses the complete minimal covers, including both kinds
of universal-cubic excess and every additional top summand. Consequently the
entire cell has infinite global dimension.

## Common coordinates

Let `(A,B,C)` and `(D,E,F)` be the primal arrow bases, and normalize the
outer cubic factors to

```text
alpha=b*,       gamma=e*,
Q=<d*b*,e*a*,q>,       T=Q^perp.
```

Modulo the two forced generators, write

```text
q=x DA+z DC+beta EB+chi EC+rho FA+sigma FB+phi FC.      (2)
```

For `L=(Y tensor X)/T`, let `pi:Y tensor X->L` and retain an arbitrary
large-tail representative `delta`, with `tau=delta|T`. With `p,q0` the two
small quadratic classes, the products used below are

```text
y x=pi(yx)+delta(y,x)w,
p x=b(x)h,       q0 x=0,
y p=e(y)f,       y q0=0,
x ell=a(x)z1(ell)h,
ell y=z2(ell)d(y)f,
y h=e(y)w,       f x=b(x)w,                             (3)
```

where `z1=db` and `z2=ea`. No argument below removes `tau`.

## The `P_A` pencil

Put `Delta=beta phi-chi sigma`.

### Degenerate transverse block

If `Delta=0`, let

```text
U=<B,C,q0>,       B E=q0,       C F=q0.
```

The top of `Omega(U)` is

```text
C_A={(y1,y2) in Y^2:e(y1)+f(y2)=0}.
```

There is `0!=u in ker d` with `uB,uC in T`. Put

```text
c0=(f(u)u,-e(u)u) in C_A.
```

In the complete cover `C_A tensor P0->Omega(U)`, arbitrary tail coordinates
can be cancelled by `H_B,H_C in C_A`, giving

```text
j(q0)=c0 tensor q0,
j(B)=c0 tensor B+H_B tensor h,
j(C)=c0 tensor C+H_C tensor h.                          (4)
```

The products satisfy `j(B)y=e(y)j(q0)` and
`j(C)y=f(y)j(q0)`. A functional on `C_A` taking `c0` to one and applied to
the `B,C,q0` coefficient blocks retracts (4). Thus `U|Omega^2(U)`.

### Nondegenerate block with `rho=0`

Let

```text
V=<A,p,h>,       A D=p,       p B=h.
```

If `Delta!=0` and `rho=q(F,A)=0`, then `FA in T`. In the complete second
kernel of `V`, the tail-corrected relation vector `hat(FA)`, together with
the `p,h` coordinates, gives

```text
j(A)=hat(FA),       j(p)=(0,p),       j(h)=(0,h).        (5)
```

Projection to the `F` coefficient and the `p,h` blocks is an explicit
retraction, so `V|Omega^2(V)` for every tail.

### The generic four-step recurrence

Assume `Delta rho!=0`. Direct slice comparison shows that the two universal
cubic intersections equal their actual lines: any extra class forces either
`Delta=0` or `rho=0`. Thus there is no hidden cubic-excess branch here.

Put

```text
Y0=<E,F>,       T0=T intersect (Y0 tensor X),
kappa(t)=f(t_A).
```

The first four syzygies of `V` have complete tops

```text
V -> N -> M -> H -> Omega(H),
top(N)=Y0,       top(M)=T0,       top(H)=K0,             (6)
```

where `K0` is the nine-dimensional kernel of the explicit action map
`Phi:T0 tensor Y->Fp direct-sum Y0q0`. The right-action images from `K0`
span the full eleven-dimensional kernel of

```text
kappa tensor db:T0 tensor L->k.                         (7)
```

Indeed, an annihilating functional has three components `(A,B,C)` on `T0`.
Coefficient comparison gives

```text
Delta C in <u,s> intersect <v,t'>,
```

where `u,v,s,t'` are four independent coordinates subject only to the
single equation containing the nonzero pivot `rho`. Hence `C=0`, then
`B=0`, and `A in k kappa`; this proves (7).

The remaining fourth-kernel correction space has dimension three when
`q(D,A)=0` and dimension one otherwise. Any nonzero vector in it gives a
tail-corrected copy of `V`; coefficient contraction on the complete cover
retracts it up to a unitriangular automorphism. Therefore

```text
V | Omega_A^4(V).                                       (8)
```

This completes `P_A`.

## Complete covers for `P_B`

Put

```text
M1=rad P1,       K=Omega(M1),       Z=ker e=<D,F>.
```

For `t=t_A A+t_B B+t_C C in T`, after the standard tail graph correction,

```text
K e1=tilde(T) direct-sum Zh,
K e0=Zp direct-sum Yq0,                                 (9)
```

with action

```text
tilde(t)y=d(y)t_Ap
  +[f(y)t_A+e(y)t_B+d(y)t_C]q0,
(u p)x=b(x)u h.                                         (10)
```

Define `Phi:T tensor Y->Zp direct-sum Yq0` by (10), let
`C0=ker Phi`, and choose a complement `U_y` of `im Phi`. Then

```text
dim U_y=epsilon_y,
dim C0=13+epsilon_y,
```

where `epsilon_y=1` exactly on the corresponding universal-cubic-excess
locus. The complete first cover of `K` is

```text
F0=(T tensor P1) direct-sum (U_y tensor P0)->K.          (11)
```

Let `H=Omega(K)`. Its vertex-zero top is exactly `C0`. Its vertex-one top is

```text
ker Psi/span{rho_x(C0):x in X},                         (12)
```

where

```text
Psi:(T tensor L) direct-sum (U_y tensor X)->Z,
Psi(t tensor ell,u tensor x)=z1(ell)t_A+b(x)z(u).
```

Choose a lift `G` of the full quotient (12). The complete second cover is

```text
F1=(C0 tensor P0) direct-sum (G tensor P1)->H.           (13)
```

Thus neither the `U_y` block nor a jumping `G` block is suppressed.

## The coefficient-splitting lemma

For `c=sum t_i tensor y_i in C0`, put

```text
E(c)=sum e(y_i)t_i,
rho_X(c)=sum t_i tensor pi(y_i X).
```

There exist linear maps

```text
I:Y->C0,       R:Z->C0,       theta:T->k              (14)
```

such that

```text
I is injective,                 E I(D)=E I(F)=0,

rho_A I(t_A)+rho_B I(t_B)
 +rho_C[I(t_C)+R(t_A)]=0        for every t in T,

s=(theta tensor 1_Y)|C0,       s I=1_Y,       s R=0.    (15)
```

This is an arbitrary-field linear lemma. For auditability, the following
pivot list gives the construction. Concatenation denotes a tensor in `T` or
`T tensor Y`; values of `theta` not displayed are extended linearly.

If `phi!=0`, scale `phi=1`, put

```text
v=D-zF, choose 0!=w in <E,F> with q(w,B)=0,
s0=vC, t0=wB, r0=x-z rho,
I(D)=z s0 F+t0 v, I(E)=s0 E, I(F)=s0 F,
R(D)=r0(s0-t0)F, R(F)=0, theta(s0)=theta(t0)=1.         (16)
```

If `phi=0,z!=0`, scale `z=1` and use one of:

```text
chi!=0:
 s0=FC, t0=FA-rho DC,
 I(D)=s0 D-t0 F, I(E)=s0 E, I(F)=s0 F,
 R(D)=(rho/chi)t0 E, theta(s0)=1, theta(t0)=0;

chi=0,beta!=0:
 m=sigma/beta, t1=EB-beta DC, t3=FA-rho DC,
 t4=FB-sigma DC, u=t4-mt1,
 I(D)=uD, I(E)=(m t3+t4)E-(t1+t3)F, I(F)=uF,
 R=0, theta(u)=1, theta(t1+t3)=0;

chi=beta=0:
 t0=DA-xDC,
 I(D)=EB D, I(E)=t0 E, I(F)=EB F,
 R=0, theta(EB)=theta(t0)=1.                            (17)
```

Suppose `phi=z=0,chi!=0`, scaled to `chi=1`. If `beta!=0`, put

```text
m=sigma/beta, u=(F-mE)B, s0=DC;
```

if `beta=0,sigma!=0`, put `u=EB,s0=DC`. In either case take

```text
rho=0:
 I(D)=s0 D-t0 F,
 t0=DA-(x/beta)EB in the first case,
 t0=DA-xEC in the second;

rho!=0,x=0:
 I(D)=uD;

rho x!=0:
 I(D)=-(rho/x)uD+[u+(x/rho)s0]F.                        (18)
```

In all three rows set `I(E)=s0E`, `I(F)=s0F`, `R=0`; choose respectively

```text
(theta(s0),theta(t0))=(1,0),
(theta(s0),theta(u))=(1,1),
(theta(s0),theta(u))=(1,-x/rho).
```

If instead `beta=sigma=0`, put

```text
s0=FB, t0=FA-rho EC,
I(D)=s0D, I(E)=s0E-t0F, I(F)=s0F,
R=0, theta(s0)=1, theta(t0)=0.                          (19)
```

Finally assume `z=chi=phi=0`. If `beta!=0`, scale `beta=1`, put
`m=sigma`, `u=(F-mE)B`, `s0=DC`, and use the same three rows (18), with
`t0=DA-xEB` when `rho=0`. The remaining cases are

```text
beta=0,sigma!=0:
 I(D)=EB D, I(E)=DC E, I(F)=EB F,
 theta(EB)=theta(DC)=1;

beta=sigma=0,rho!=0 (scale rho=1):
 t0=DA-xFA,
 I(D)=EB D, I(E)=t0 E, I(F)=EB F,
 theta(EB)=theta(t0)=1;

q=DA:
 I(D)=EB D, I(E)=DC E, I(F)=DC F,
 theta(EB)=theta(DC)=1.                                 (20)
```

Here `R=0` in (20). The cases are exhaustive because `q` is nonzero. Direct
substitution verifies (15); the declared pivots are the only divisions. In
particular, the list remains valid in characteristic two.

The tail map `E:C0->T` is onto except when

```text
q=chi EC+x DA+rho FA,       chi!=0.                     (21)
```

On (21), its image is `{t in T:e(t_B)=0}`. The construction (19) uses only
the outer tensors `FB` and `FA-rho EC`, both in this image. This is precisely
what is needed for the arbitrary-tail correction below.

## Inclusion and full block retraction for `P_B`

Let `J=Omega(H)=Omega^2(K)`. For the tail functional `delta`, define

```text
D_X(c)=sum delta(y_i,X)t_i,

W(t)=D_A(I(t_A))+D_B(I(t_B))
     +D_C(I(t_C)+R(t_A)).                               (22)
```

Choose `H_t in C0` with `E(H_t)=-W(t)`. This is possible by surjectivity of
`E`; on (21), the last observation after (21) puts `W(t)` in its exact image.
Inside the complete cover (13), define

```text
j0(u p+v q0)=I(u) tensor p+[R(u)+I(v)] tensor q0,
j1(u h)=I(u) tensor h,

j1(tilde(t))=
 I(t_A) tensor A+I(t_B) tensor B
 +[I(t_C)+R(t_A)] tensor C+H_t tensor h.                (23)
```

Equations (15) and (22) say that these vectors lie in `J`; (10) gives the
arrow equations. Thus `j:K->J` is a monomorphism.

To split it, contract the complete first cover (11) by `theta` on the
`T tensor P1` block and send `U_y tensor P0` to zero. Its restriction
`b_H:H->rad(P1)` has value `s` on `C0`. Choose the lift `G` in (13) inside
`ker b_H`; this is possible because `sI=1_Y` makes `s` onto and the radical
of `H` maps onto the radical of `P1`.

Now contract `C0 tensor P0` by `s` and send the entire `G tensor P1` block
to zero. The resulting chain map restricts to `r0:J->K`. Equations
`sI=1` and `sR=0` give

```text
r0 j=1+n,
```

where `n` maps the `tilde(T)` top into `Zh`, vanishes on
`K e0 direct-sum Zh`, and satisfies `n^2=0`. Therefore

```text
r=(1-n)r0,       rj=1_K.                                (24)
```

This proves the `P_B` recurrence in (1) with every cubic-excess and tail
coordinate retained.

## Canonical implications

- Remove both doubly transverse pencils left by claim 56 over arbitrary
  fields.
- Together with claims 54 and 56, remove the complete
  `G=(7,6), Aker=(7,5)` cell from the dimension-sixteen frontier.
