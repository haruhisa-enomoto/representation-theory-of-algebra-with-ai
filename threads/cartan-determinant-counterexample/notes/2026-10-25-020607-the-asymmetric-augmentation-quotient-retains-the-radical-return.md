# Actual covers and the augmentation-head return for the asymmetric evaluator

Date: 2026-10-25T02:06:07+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root proposed the asymmetric source and the two
cover tests; /root/geometric_orientation owns its Hom structure and
basicness. Status: proved/agent over Q; not independently audited or
owner-checked. No computation is used. This proof constructs the current
maps rather than importing fullness from the earlier evaluator.

## Source and notation

Keep the repaired R, its projectives P0,P1,P2, and the coefficient ideal
Jc. The terminal actions are c=f,d=h, with f²=f,fh=h,hf=xf=xh=0;
bc=z02(1),bd=z02(y). Put z=fy≠0, so hz=xz=0. The coefficient
elements 1,x,f,h are independent. Write

```text
A=J_f+kc+kd,     J_f=(fT,fT,fT),
Q=P0+P2_c+P2_d,  pi:Q→A,   (e0,e2_c,e2_d)↦(f,c,d),
L_A=ker pi,     R0=rad P0,
T_z=P2/k z22(z), V=P0+T_z+P2_d.
```

The already constructed ordinary identities are
L_A≅R0+X+X_(1-f) and K_D=ker(P1→Z)=J_(1-f)+A. Here
X=rad P2 and Z=(0,k,k;a'=1,c=d=0).

Let Qa=(k,k,k;a=a'=1,b=c=d=0). Set U=V+P0 and let q_U:U→Qa²
be the two P0 covers, zero on T_z+P2. Put K=ker q_U and
D0=A/(J_f)_2. The second quotient is pi_bar:V→D0. Define

```text
B=R square-zero-extended by M, M=Hom_k(D0,K),
E=U(first)+V(second),   (u,v)theta=(theta(pi_bar(v)),0).
```

Thus E/EM=Qa²(first)+V(second) and ann E=U+ker pi_bar. Set
G=R_inflated+Z+E and H=Hom_B(G,-). The source agent supplies split
indecomposability of E; the proof below does not use its Cartan value.

## 1. Full A cover and an actual direct summand

Every Qa→A map is a coefficient-row map, hence corresponds to
Hom_T(k_epsilon,fT)=0. The first quotient introduces no maps to A.
A map T_z→A sends its top to alpha c+beta d+r2, r∈fT. Killing z
forces alpha=0. The coefficient part lifts to P2_c by top↦z22(r).
The sole new stable map is

```text
delta:T_z→A,       e2↦d.
```

It is defined because hz=0 and does not lift Q: a lift needs the
P2_d top, whose product with z22(z) is nonzero in that summand.
The other V summands are projective. Every Z→A has coefficient-row
image and lifts P2_c. Consequently, extending delta by zero to E,

```text
q_A:Q+E→A,       (q0,e)↦pi(q0)+delta(e)                  (1)
```

is a full right add(G) approximation.

Its exact ordinary pullback presentation is

```text
(ker q_A)_R=U(first)+P0(second)+P2_d(second)
             +(L_A+P2)/k(ell_z,z22(z)),                 (2)
```

where sigma:P2→Q is the identity into P2_d, ell_z=sigma(z22(z))∈L_A,
and [ell,p] maps into Q+T_z as (ell−sigma(p),[p]). All M-products
in (2) lie in first U: the combined second coordinate v∈V has
product theta(pi_bar(v)). This is well defined on the relation since
pi_bar kills the cut coefficient vector.

Let chi:A→S0 be augmentation on the vertex-zero row and zero elsewhere.
Since chi delta=0, the old Q's P0 coordinate of every kernel vector
belongs to R0. Its projection is B-linear, since all ideal products
lie in E_first. It has the graph section

```text
r↦((r,−f nu(r),0),0_E),                                (3)
```

where nu:P0→J1 takes e0 to the coefficient unit. Thus ker q_A contains
an actual inflated R0 direct summand. Applying H to (1) gives an exact
projective presentation with H(R0) in its kernel.

## 2. The full R0 cover, including the cut relation

The ordinary epimorphism (a,b):P1²→R0 has kernel K_D via

```text
j↦(-xj,j),   c↦(-z12(1),c),   d↦(-z12(y),d).            (4)
```

Maps Qa→R0 and Z→R0 are coefficient-valued. A directed image
lambda a+mu b at vertex one would have coefficient action lambda+mu x,
which cannot vanish unless both coefficients vanish. Surjective a'
then handles vertex two. These maps lift via a:J1→J0.

The P0,P2 summands of V lift by projectivity. A T_z top can have
directed image alpha aa'+beta ac+gamma ad+epsilon ba'. Its product
with z is (alpha+beta)z. Thus its directed part is in the span of
aa'−ac,ad,ba', whose actual lifts through (a,b) are

```text
aa'−ac: (a'−c,0),
ad:     (d,0),
ba':    (z12(1),a'−c).                                 (5)
```

All three kill z: (a'−c)z=(1−f)z=0, dz=hz=0, and coefficient
vectors kill Jc. The last image equals ba' because bc=z02(1).
The coefficient part of the map lifts into the first P1 coefficient
row. Therefore the entire quotient Qa²+V lifts, proving fullness on
E as well as the old projectives and Z. We have the exact projective
presentation

```text
0→H(K_D)→H(P1)^2→H(R0)→0.                              (6)
```

Its kernel contains H(A) as an actual summand.

## 3. The contradiction and its exact scope

A has no nonzero R-projective submodule. A map P0 or P1→A kills a
nonzero coefficient row because A0,A1 are coefficient-annihilated.
A map P2→A acts on J21=T by left multiplication by an element of
the proper subspace fT and therefore has nonzero kernel. If H(A)
were projective, evaluation of its split-basic representables at the
inflated R would express A as a sum of old projectives, ann E, and Z.
The first two choices contain a nonzero ordinary projective (ann E
contains U); Z has zero vertex-zero component. None can occur. Thus
H(A) is nonprojective.

If pd H(A)=m<infinity, then m≥1. The full cover (1) and section (3)
give pd H(R0)≤m−1. Sequence (6) gives pd H(K_D)≤max(m−2,0),
contradicting H(A) being its summand. Therefore H(A),H(K_D),H(R0)
all have infinite projective dimension, and End_B(G) has infinite
global dimension.

The precise reusable criterion is this. Keep the current R,A,Q,chi.
If a generator containing the old projectives admits a full cover
(pi,beta):Q+T_G→A with T_G∈add(G) and chi beta=0, if (a,b):P1²→R0
is full for it, and if H(A) is nonprojective, then (3) gives the same
return. No evaluation formula is required for this criterion: the
external Q projection is automatically B-linear for inflated Q.

For the asymmetric source, Qa²→A vanishes and the only new stable
class is terminal, while (5) supplies the second fullness statement.
To change this proof by altering the first quotient, one needs an
actual new approximation class into A whose composition with chi
cannot be removed by old-projective lifts, or a new map to R0
violating (5). A nonsplit extension or a nonprojective source summand
alone does not provide either change. Adding a cycle module can also
change nonprojectivity, but requires its own source-map analysis.

Source provenance: frozen scratch SHA256 `f40dcda3df67e6466c5650252b1bb9dcc12fd910a441cf55b9ab8787d9b37eb8` before date, link, and record normalization.
