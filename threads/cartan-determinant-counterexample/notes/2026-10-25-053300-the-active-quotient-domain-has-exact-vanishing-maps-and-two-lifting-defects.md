# The active quotient as an actual second domain

Date: 2026-10-25T05:33:00+09:00
Agent: /root/geometric_orientation
Status: `proved/agent` over Q; not independently audited or owner-checked.
The parent selected the active quotient Y as a possible new common domain.
This note constructs its relevant maps. It does not transfer the earlier
J_g-domain fullness statement to this new domain.

The source and the actual quotient are supplied by
`2026-10-25-051328-the-shared-action-quotient-has-an-actual-full-projective-prefix.md`
and its canonical source note dated 2026-10-25-050752. The shared source
has B_b,V, their split complements V',T', and the active inclusion
E2'->E1. The full source basicization belongs to the field agent's
`2026-10-25-051328-the-shared-action-has-an-actual-eight-object-basic-cartan-obstruction.md`.

## 1. A cyclic presentation that determines all the maps below

Write s=dim fT=297 and retain the same fixed encoded T, x,y,f,h.
The quotient Y has coordinates

```text
Y_0=fT,
Y_1=fT+k a_Y,
Y_2=(fT/kf)+k u_Y+k w_Y,
a_Y a'=a_Y c=u_Y,       a_Y d=w_Y.                   (1)
```

The coefficient products of a_Y,u_Y,w_Y are left multiplication by
f,f,h, respectively, with the terminal coefficient row taken modulo kf.
Its literal cyclic presentation is

```text
Y=P1/[J_(1-f)+kf_2+k(c-a')].                         (2)
```

Thus a map Y->N is determined by a vector v in N_1 satisfying

```text
v J_1j((1-f)t)=0 for all t and every coefficient position j,
v J_12(f)=0,
v(c-a')=0.                                           (3)
```

We use these equations directly. In particular, a dimension calculation
or a full-row Hom_T formula is not substituted for the quotient relation
at vertex two.

The diagonal x has eigenvalue zero at f and distinct eigenvalues at
least two everywhere else. Therefore x-1 is invertible, and 1 and x
remain linearly independent after restriction to the non-f diagonal
columns. These are properties of the fixed source, not new choices.

## 2. All maps to the retained ordinary objects vanish

For target P0, write a possible value in (3) as

```text
v=alpha a+beta b+J01(r).
```

The first equation requires
(alpha+beta x)(1-f)=0. The two distinct non-f eigenvalues force
alpha=beta=0. The last equation is then r(x-1)=0, so r=0.

For target P1 the possible directed term is alpha e1. Its coefficient
products force alpha(1-f)=0, and the remaining coefficient term again
satisfies r(x-1)=0. For target P2 every vertex-one vector is already
coefficient-valued, and the same last equation applies. Hence

```text
Hom_R(Y,P0)=Hom_R(Y,P1)=Hom_R(Y,P2)=0.                (4)
```

In target Z, c is zero and a' is injective, so (3) forces the
vertex-one value to vanish. Target S2 has no vertex-one component.
In target A every vertex-one vector is in fT, and its c-a' product
is r(x-1), again injective. Therefore

```text
Hom_R(Y,Z)=Hom_R(Y,S2)=Hom_R(Y,A)=0.                  (5)
```

These statements imply Hom_R(Y,R0)=0 as well, by the actual inclusion
R0->P0.

## 3. Maps to the two first sources also vanish

The possible vertex-one value in B_b is

```text
alpha a_N+beta b_N+J_N,1(r).
```

Its coefficient products again impose
(alpha+beta x)(1-f)=0, so both directed coefficients vanish. The
remaining equation r(x-1)=0 forces r=0. Consequently

```text
Hom_R(Y,B_b)=0.                                       (6)
```

The only directed vertex-one vector of V is b_N. Its coefficient
multiplier x gives beta x(1-f)=0, hence beta=0, and the coefficient
equation again forces r=0. Thus

```text
Hom_R(Y,V)=0,       Hom_R(Y,V')=0.                    (7)
```

The second equality also follows by composing with the actual inclusion
V'->V. Equations (6)--(7) concern the changed domain Y itself and do not
use any old stable-Hom vanishing for J_g.

## 4. The actual endomorphism ring and the new lifting defect

In target Y, a possible value for a_Y is alpha a_Y+r with r in fT.
The first two equations in (3) are then automatic. The last is

```text
r(x-1) in kf.
```

Since x-1 is invertible and preserves kf, this means r is in kf.
There are exactly two parameters. Define delta by

```text
delta(a_Y)=f_1,       delta(w_Y)=z_2 mod kf,
delta(u_Y)=0,        delta(coefficient row)=0.        (8)
```

The value on w_Y is forced by f y=z, and the value on u_Y is zero
because f x=0 and f_2=0 in Y. Thus (8) is an actual R-map. It is
nonzero and delta^2=0, and the complete endomorphism algebra is

```text
End_R(Y)=k id + k delta = k[delta]/(delta^2).          (9)
```

In particular Y is split indecomposable. The ordinary epimorphism
B_b->Y has no section by (6). More precisely, the exact lifting
defect is

```text
coker[Hom_R(Y,B_b)->Hom_R(Y,Y)]=End_R(Y),
dimension=2.                                         (10)
```

For the common domain D=Y, the former single map E1->Y is therefore
not full: both second-domain maps id_Y and delta are missing. The
ordinary active sequence 0->E2'->E1->Y remains exact as B-modules,
but the old Hom-exact prefix was explicitly scoped to J_g domains and
cannot be used here. The corrected shared-source approximation and its
active kernel maps are a separate construction of the graded agent.

## 5. Consequence for the common-domain determinant functional

The field agent's exact arbitrary-domain calculation uses

```text
L(D)=q_R(D,V)-2 gamma(D),
B(D)=q_R(D,A)-297 gamma(D),
det Gamma_D=-444[1+296 L(D)+B(D)].                    (11)
```

Here q_R(D,N)=h(D,N)-Hom(D,R) C_R^(-1)dimvec N and
gamma(D)=h(D,S2)-Hom(D,R) C_R^(-1)(0,0,1)^tr.
Equation (11) is the separately constructed shared-source Schur result;
it is not derived from the lifting defect (10).

The actual maps (4)--(7) give L(Y)=B(Y)=0. Thus choosing the new
indecomposable domain Y leaves the determinant equal to -444, while
changing the Y lifting defect from zero to dimension two. The universal
factor 444 in (11) excludes a Cartan unit for every common domain in
this fixed shared-source construction. No further domain selection or
kernel resolution is needed to decide this determinant gate.

The ordinary sequences involving B_e and fX in the earlier quotient
note remain valid constructing inputs. No new counts for those domains
are asserted here: the exact universal determinant obstruction makes
their further selection unnecessary for the present source.
