# Explicit middle-class comparison maps

Date: 2026-10-27 14:47:59 JST
Agent: /root/canonical_engineering; promoted by /root.
Status: `proved/agent`, not independently audited or owner-checked.
The fixed-tensor ARC construction was closed by a separate argument of
root and `/root/dg_realization` while these formulas were being developed.
No mixed fixed-tensor candidate or large native computation was started.
The formulas remain available for simultaneous ring/module deformations.

Use the Gorenstein JS algebra from [the bounded-fiber calculation](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md), now writing
u,v,w,z,h for g1,g2,g3,g4,g5 and q for its parameter alpha. Thus

    u^2=v^2=wz=wh=zh=h^2=0,
    vw=-q*uw, vz=-uz, w^2=-q*uh+vh, z^2=-uh+vh.

The field element q has infinite multiplicative order. Write

    D(c)=[[u,c*w],[z,v]], U_a=coker D(a).

We treat self pairs b=a and adjacent pairs b=q*a. The normalized
middle-weight Ext^1(U_a,U_b) has dimension nine for a self pair and
eight for an adjacent pair. The ninth self-only class is C6 below.
The other eight classes work for both types of pair.

## Complete comparison matrices

For a class C_j choose matrices L_n, n>=0, from the free resolution
of Omega U_a to that of U_b. In particular L_0 gives its ordinary
Ext cochain after projection to U_b. The comparison equation is

    D(b*q^(n-1))*L_n = L_(n-1)*D(a*q^n), n>=1.              (1)

Here are complete choices, not merely initial cocycles:

| Class | L_0 | L_n for n>=1 |
|---|---|---|
| C1 | `[[v,0],[0,0]]` | `[[u+v,r_n*w],[0,0]]` |
| C2 | `[[w,-a*q*h],[0,0]]` | `[[w,-a*q^(n+1)*h],[0,0]]` |
| C3 | `[[h,0],[0,0]]` | unchanged |
| C4 | `[[0,-u],[h,0]]` | `[[-z,-u-v],[h,0]]` |
| C5 | `[[0,u+v],[0,0]]` | unchanged |
| C6 | `[[0,w],[0,0]]` | `[[0,(-q)^n*w],[0,0]]` |
| C7 | `[[0,0],[0,u]]` | `[[u,s_n*w],[0,u]]` |
| C8 | `[[0,b*h],[0,w]]` | `[[0,b*q^n*h],[0,w]]` |
| C9 | `[[0,0],[0,h]]` | unchanged |

The two scalar sequences are

    r_n = a*q^n          for n even,
          -a*q^(n+1)     for n odd;
    s_n = a*q^n          for n even,
          -b*q^(n-1)     for n odd.                           (2)

The table remains valid in characteristic two. It uses no division
by two. For b!=a the C6 cocycle is a boundary, so it is omitted from
the adjacent basis.

To see that these are the stated basis classes, use the target basis
e1,e2,w1,...,w8,p,q from the earlier note (the socle element called q
there is unrelated to the present scalar parameter). The chosen
cochain representatives have free coordinates

    A2,A3,A5,A8,B2,B3,B6,B7,B8,

respectively. Set A1=A4=A6=A7=B4=0, B1=B2-A8, and
B5=b*B7-a*q*A3. For a self pair these give the nine representatives
already proved in [the bounded-fiber calculation](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md). For an adjacent pair the
top-valued boundary rank is four instead of three: both (w1,0) and
(0,w3) are independent boundaries. Eliminating B3 gives the other
eight representatives.

Equation (1) follows directly from the seven displayed ring product
rules. For C1 the only nonconstant condition is

    r_n+q*r_(n-1)=a*q^n*(1-q), n>=2,
    r_1=-a*q^2.

For C7 it is

    s_n+q*s_(n-1)=a*q^n-b*q^(n-1), n>=2,
    s_1=-b.

Both are exactly (2). The other seven rows are invariant or geometric
sequences, so substituting their entries in (1) gives the equality
immediately. This proves all-degree comparison, over every stated field.

## Moving an A class past a C class

Let A_a in Ext^1(U_a,U_(q*a)) be the projective-cover class with
identity comparison matrices. If C=C_j(a,b), postcomposing with A_b
is represented after source dimension shifting by L_1(C). By contrast,
precomposing C_j(q*a,q*b) with A_a is represented by its L_0.
The following are therefore ordinary Yoneda identities.

For adjacent pairs b=q*a, all eight basis classes satisfy

    A_b*C_j(a,b) = C_j(q*a,q*b)*A_a, j!=6.                    (3)

For self pairs, put C_j(a)=C_j(a,a). Then the same equality holds
for j=2,3,4,5,8,9, while

    A_a*C1(a) = (C1(q*a)-a*q*(q+1)*C6(q*a))*A_a,
    A_a*C6(a) = -q*C6(q*a)*A_a,
    A_a*C7(a) = (C7(q*a)-a*(q+1)*C6(q*a))*A_a.              (4)

Here products are written in composition order, with the rightmost
extension first. These formulas use the compatible ordinary comparison
conventions of (1).

For example, L_1(C1) gives the pair (w1+w2,-a*q^2*w3).
In the self pair with parameters q*a,q*a, subtracting the boundary
(w1,q*a*w3) leaves C1(q*a)-a*q*(q+1)*C6(q*a). For C7 the same
boundary leaves the second correction in (4). For C4, its L_1 and
transported L_0 differ by the boundary -(w4,w2). In an adjacent pair
the two vectors (w1,0) and (0,w3) are separately boundaries, removing
both C1 and C7 corrections and giving (3).

The self transport becomes especially simple after replacing C6(a)
by T(a)=a*C6(a): transport sends T to -T. The other two affected
basis vectors are sheared by multiples of T. This description works
also in characteristic two, where the sign changes to plus and the
shear need not disappear.

## What these classes do to the high tail

For any fixed finite list of indices, all sufficiently high cross-Ext
groups are eight-dimensional and supported only in intrinsic internal
degree 1-n. Composition with a middle class C has internal degree
zero and raises cohomological degree by one. Its prospective output
would still have internal degree 1-n, whereas the next high-tail
group has only degree -n. Hence C acts by zero on the high tail at
the first transferred differential. A classes, with degree minus one,
do act there.

A secondary term containing one A and one C has internal degree
minus one, so weight alone does not rule it out. The comparison
identities (3)--(4) supply explicit data for that calculation, but no
secondary transfer operator or acyclic tail is claimed here. The new
fixed-tensor obstruction makes further A/C candidates in that setting
unnecessary; simultaneous ring deformations are a separate question.

## Canonical implications

The complete comparison maps and transport formulas supply the missing
ordinary-extension input for subsequent ring/module constructions. They
assert no acyclic transfer. The [graded descent theorem](2026-10-27-144638-graded-flat-descent-of-arc.md)
closes their fixed-tensor application; their use after changing the ring
multiplication remains distinct.
