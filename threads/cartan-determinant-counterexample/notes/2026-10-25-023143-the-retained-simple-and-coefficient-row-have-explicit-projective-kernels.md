# Actual evaluator-simple dependencies and the full X kernel

Date: 2026-10-25T02:31:43+09:00
Agent: /root/graded_realization
Recorded by: /root
Coauthor construction: /root identified the annihilator reductions for
the two vertex simples. The current source and the preceding full
radical cover are constructing inputs. Status: proved/agent over Q,
not independently audited or owner-checked. No computation is used.

Use `2026-10-25-023143-retaining-the-terminal-simple-removes-all-evaluator-loops.md`. In particular

```text
G=R+Z+E+S2,       H=Hom_B(G,-),
E=U(first)+V(second),   U=P_W+T_w,
P_W=P0+P2^(m+2),
ann E=U+L,       L=R0+X+J_(1-f),
R0=rad P0,       R1=rad P1.
```

The coefficient algebra has dimension d; I has dimension d−1, and
its unique augmentation-socle line is kζ, with ζ∈I and ζI=0.

## 1. The evaluator simple and the retained-S2 kernel

All maps from the inflated sources R,Z,S2 into E land in ann E.
The full scalar-operator description says that the radical of
End_B(E) is exactly its scalar-zero part. Every such map has image
in U(first)+L(second), while a nonzero scalar acts nontrivially on
the evaluation quotient. Thus inclusion induces the actual sequence

```text
0→H(U+L)→H(E)→s_E→0,
Omega s_E=H(P_W)+H(T_w)+H(R0)+H(X)+H(J_(1-f)).             (1)
```

This identifies a subfunctor, not merely its dimension or loop space.

Put n=m+3 and r=m+2. The preceding note constructs the minimal
radical cover E^n→S2, using the r first-W terminal-top maps and the
final second-T_z top. Let K_S be its kernel. For any E→K_S, write
the scalar operators of its coordinate maps to E as lambda_i. In
the kernel equation, the selected minimal classes in Hom(E,S2)
are independent modulo radical precomposition and old intermediate
paths. The scalar-zero terms only contribute the discarded second-
P2 direction. Hence every lambda_i is zero. Maps from other sources
are already annihilator-valued, so the inclusion gives naturally

```text
H(K_S)=H(ann K_S).                                      (2)
```

On (ann E)^n the second-T_z top vanishes since L⊂rad V. The only
remaining equation is the sum of r ordinary P2 tops in the first
U coordinates. Replace the last of those P2 coordinates by their
sum. This R-linear shear gives kernel P2^(r−1)+X. Therefore

```text
ann K_S ≅ P0^n+P2^(n(m+2)−1)+T_w^n+X+L^n,
Omega²s_(S2) ≅ projectives+H(T_w)^n+H(X)+H(L)^n.          (3)
```

All modules in the first line are inflated. The earlier ordinary
shear of the entire K_S was not a B-splitting; (2) is the reason
the actual annihilator decomposition can now be used.

## 2. A full current cover of X

The ordinary minimal cover is

```text
rho:U_X=(I tensor_k P0)+P1→X=(I,T,T),
rho(i tensor e0)=i,     rho(e1)=1.
```

Let jζ:Z→X be the coefficient-socle map, and let S2_T be the
terminal vector space T as d copies of S2. Define

```text
q_X:U_X+Z+S2_T→X,
(u,z,t)↦rho(u)+jζ(z)+i2(t).                              (4)
```

This is full for G. Old projectives lift through rho, all Z maps
are multiples of jζ, and all S2 maps are terminal coefficient
vectors. The preceding actual factorization theorem gives W→X
through old projectives and S2. The second V projective components
lift through rho; its T_z component factors through P1 via a'−c
and the inverse of 1−x. These statements cover every E→X map.
Thus applying H to (4) is an exact projective presentation.

## 3. Exact kernel and actual split maps

Eliminate the S2_T coordinate as a graph. The kernel identifies
with the ordinary submodule Y of U_X+Z specified by

```text
rho(u)+jζ(z)=0 at vertices zero and one,
with all U_X and Z coordinates allowed at vertex two.   (5)
```

The inverse inserts the terminal coordinate −rho(u)−jζ(z).
This is R-linear on (5), since that sum is supported only at vertex
two. All these modules are inflated.

At vertex one, write the directed U_X component as
r tensor a+s tensor b+alpha e1, with r,s∈I. Equation (5) becomes
r+alpha·1+ζz1=0. Augmentation forces alpha=0. Projection to the
P1 component consequently lands exactly in R1 and is a retraction.
Its section in the original kernel is

```text
v↦(v,0,−rho(v)_2),       v∈R1.                           (6)
```

For the remaining I tensor P0 and Z coordinates, choose a k-linear
phi:I→k with phi(ζ)=1. The tensor is over k, so this uses no
unsupported balancing map. If a_a(u) is the I coefficient of aa'
at vertex two, then

```text
z2+phi(a_a(u))                                          (7)
```

is an R-map Y→S2. It kills all radical images: the only directed
a input is (−ζ tensor a,z1), whose a' product cancels in (7);
b inputs give ba' or coefficient vectors; c,d inputs give ac,ad
or coefficient vectors. The terminal Z vector is an annihilated
section. Thus another actual S2 summand splits.

The complement of (7) projects isomorphically to the submodule Bζ
of I tensor P0 with coefficient rows at vertex zero, coefficient
rows plus I tensor b plus kζ tensor a at vertex one, and every
I tensor P0 vector at vertex two. Its inverse supplies Z1 as minus
the coefficient of ζ tensor a and Z2 as −phi(a_a(u)). The same
product check proves this inverse R-linear.

Choose the k-basis I=kζ+I'. Ordinary R multiplication preserves
each tensor label. The ζ-copy of Bζ is R0; each of the other
d−2 copies is

```text
B01=ker[P0→Q01],      Q01=(k,k,0; a=1,b=0).
```

Indeed these copies omit the P0 top and a at vertex one, but retain
all coefficient and terminal vectors. We have proved

```text
ker q_X ≅ R1+R0+B01^(d−2)+S2.                           (8)
```

This is an actual inflated-module decomposition with maps (6),(7),
so H preserves it in the exact projective presentation (4).

## 4. The remaining R0 dependency

The current (a,b):P1²→R0 is full. W maps lift by the tower
factorization; V maps use the three explicit cut lifts; retained
S2 maps to R0 are coefficient socles and lift via a; Z maps are
also coefficient-valued. Its ordinary kernel is K_D, giving

```text
0→H(K_D)→H(P1)^2→H(R0)→0,
H(K_D)=H(J_(1-f))+H(A).                                 (9)
```

These are exact dependencies, not an inherited A recurrence. The
current first quotient contains W→A, so any further A approximation
would require its actual new map.

The complementary constructing agents subsequently obtain a separate
R1/T_w return using the current minimal R1 cover and the T_w prefix.
That proof owns the singularity conclusion. This note stops at the
completed identities (1)–(9), without duplicating that return.

Source provenance: frozen scratch SHA256 `9d2316917f5c87c93e28404dd5bb5ca008c112c4ffba81e55dac3962c58a44bb` before date, link, and record normalization.
