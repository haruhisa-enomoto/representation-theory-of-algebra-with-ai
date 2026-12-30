# The deleted-P0 full cover and the first U kernel

Date: 2026-10-25T04:14:41+09:00
Agent: `/root/field_reductions`.
Coauthor construction: `/root` selected deletion of inflated P0;
`/root/graded_realization` constructs the complementary replacement
row covers. Status: `proved/agent` over Q, not independently audited
or owner-checked. No computation is used.

## 1. Changed generator and supplied ordinary map

Keep the same algebra and evaluator, but set

    G8=P1+P2+Z+S2+E+N0+Nc+Nd,       H8=Hom_B(G8,-).

Here N0=P0+K, K=B_b, with action
(p,k)theta=(0,theta(f0p)). Inflated P0 is no longer retained.
The supplied ordinary full map is

    p_U:P_W=P0+P2^(m+2)->U,
    J_U=ker p_U=X+J_(1-f)+S2^(m-1).                     (1)

Its kernel inclusion has P0 component -P0(r eta) on X and zero
on the other summands. This component is coefficient-valued, so
f0 kills it. These maps are constructed in
[A-APPROXIMATION-AND-DEGREE-OBSTRUCTION.md](2026-10-25-032359-the-identity-domain-construction-has-incompatible-projective-dimension-bounds.md).
Map (1) remains full on G8, including its cyclic sources, which
factor through ordinary projective quotients. It is not itself
a projective H8-presentation because its domain contains P0.

## 2. Full replacement for P0

Let pi:N0->P0 be the ordinary quotient. Define

    q0=(pi,a):N0+P1->P0,
    q0((p,k),v)=p+av.                                   (2)

This is a B-epimorphism and is full on G8. The source lifts are
as follows. For P1, its possible head image in P0 is a scalar
multiple of a plus a vector in B_a=ker(P0->Qa). The former
lifts through P1, the latter through B_a subset ann N0. For
P2 the only additional part is aa', which lifts through a' in
P1; ba',ac,ad and the coefficient vectors are in B_a. Z and
S2 maps have coefficient image and lift there as well. Nc and
Nd maps factor their P2 quotient, so the same lifts apply.

Every N0->P0 map factors its ordinary P0 quotient. An endomorphism
of P0 sends its head to lambda e0+J00(t). Composition with the
map p|->f0p is lambda times that map, so this endomorphism lifts
to N0 by using lambda on K. This supplies the N0 source lifts.

Finally E maps factor through W_m+D. The actual tower maps into
P0 have directed choices aa'-ac,ba',ad. Only aa'-ac survives
P0->Qa; it lifts through a'-c in P1. This lift kills f and
therefore both tower attachments, so it extends across W_m.
All remaining maps have image in B_a, including the canonical
A->P0 ac/ad map and all D maps. They lift through B_a subset N0.
This proves fullness without treating the ordinary quotient
N0->P0 as full on its own.

The N0 summand is necessary for the S0 head. The P1 summand is
also necessary: every P1->N0 map has P0 image in B_a, which
does not contain a. The split-local residues then prove right
minimality of (2).

Put N1=N(f1)=P1+K, with action theta(f1v). Its B-linear embedding

    N1 -> N0+P1,       (v,k)->((-av,-k),v)               (3)

identifies it with the literal kernel of (2). The K sign follows
from f0(-av)=-f1v. Hence

    0->H8(N1)->H8(N0)+H8(P1)->H8(P0)->0                 (4)

is a minimal projective-cover sequence. N1 is not a retained
summand of G8.

## 3. The exact sourcewise detection of N1

The annihilator of N1 is

    C_f+K,       C_f=J1+kc+kd=J_(1-f)+A.                 (5)

Its action-source image in D is the path chain Z_f, with line
kf at vertices one and two and zero at vertex zero. Every G8
map into N1 lands in (5). This is automatic for inflated sources.
For E the full evaluation equation would split D from P1 if
its operator were nonzero; their ordinary tops exclude that.
For N0 the detected line kf0 is at vertex zero, outside Z_f.
For Nc and Nd the directed lines kc,kd do not meet the coefficient
line of Z_f at vertex two. The actual cyclic-source criterion
therefore excludes these operators too. Naturally,

    H8(N1)=H8(J_(1-f))+H8(A)+H8(K).                      (6)

This is a functor identification, not an inflated splitting of N1.

## 4. Full U cover and its B-kernel

Substitute (2) into the P0 component of (1). The resulting map is

    Q_U=N0+P1_a+P2^(m+2)->U.                            (7)

The P1_a head maps to the old P0 a vector; all other components
are the unchanged ones. To lift any G8 source map, first lift it
through (1), and then lift its P0 component through the proved
full map (2). Thus (7) is full and has retained domain.

Its literal B-kernel is

    J_U+N1.                                             (8)

Indeed lift J_U into Q_U using its old P0 component -P0(r eta)
in N0, zero K and P1_a coordinates, and its unchanged P2
components. This is B-linear from the inflated J_U because
f0 kills that coefficient P0 component. Add the copy of N1
in (3). Every kernel vector first projects onto J_U under
Q_U->P_W; subtract its displayed lift and the remainder is
uniquely in (3). This proves (8) as an actual B-direct sum.

The N0 and the m+2 P2 components in (7) have independent ordinary
heads in U. The remaining P1_a class cannot be supplied by a
P1->N0 path, whose P0 image is in B_a, nor by a P1->P2 path,
whose vertex-one image is coefficient-valued. Thus (7) is right
minimal. Its exact projective-cover sequence is

    0 -> H8(X)+H8(J_(1-f))+H8(S2)^(m-1)+H8(N1)
      -> H8(N0)+H8(P1)+H8(P2)^(m+2) -> H8(U) -> 0.       (9)

The active part is kept as N1 before applying (6).

## 5. Replacement degree relations and the final combination

The full minimal A and B_a covers remain available after deleting
P0: their domains E^(m+1) and P1+E^(m+1) are retained, and
restriction of the source set preserves fullness. Their literal
kernels and minimality are unchanged. In particular under finite
global dimension, a=pd H8(A)>=1, and the B_a theorem
[FULL-BA-COVER-AND-SPLIT-KERNEL.md](2026-10-25-040637-the-path-chain-kernel-has-a-full-cover-with-a-literal-split-kernel.md) gives

    pd H8(B_a)=a+1.

The full R0 and K covers still have the common kernel J_(1-f)+A
and projective middle terms P1^2 and P1^2+S2. Therefore, writing

    r=pd H8(R0)=pd H8(K),       x0=pd H8(X),       u=pd H8(U),

one has r>=a+1>=2 and pd H8(J_(1-f))<=r-1. Equations (6),
(4), and (9) give the new, exact finite-degree relations

    pd H8(N1)=r,       pd H8(P0)=r+1,
    u=1+max(x0,r).                                      (10)

The previous x0>=r+1 did use P0 as a retained projective, so it
cannot be imported. The graded agent's separately constructed
new full row covers in
[FULL-ROW-COVERS-AFTER-P0-EXCHANGE.md](2026-10-25-041441-coefficient-rows-have-full-covers-after-replacing-the-projective-source.md)
supply the replacement: their kernels have
the actual H8-summand types

    H8(B_a+K)^t + H8(R1)^(rho-1) + H8(S2),

with both t and rho-1 positive for X and C_d. Consequently

    pd H8(C_d)=x0=1+max(pd H8(B_a),r,pd H8(R1))>=r+1.   (11)

Using that constructing input in (10) yields u=x0+1>=r+2.
The old C_A extension and the triple comparison remain H8-full
by restriction of their source sets, so their degree argument
now legitimately gives

    max(pd H8(B_a),pd H8(C_d))=u.

But pd H8(B_a)<=r<u and pd H8(C_d)=x0=u-1, a contradiction.
Thus the deleted-P0 source also has infinite global dimension.
The new ingredient proved here is the full P0/U replacement
with its literal active N1 kernel; the restoration of (11) is
attributed to the separate new row-cover construction, rather
than to an old presentation using P0 as projective.

## Provenance

Promoted by /root from the frozen constructing-agent proof. Original SHA256: `86e0ab79cffddc7ec93dc093a8f5cd8831c03f0b73f6d8793412bcbf6353b878`. No independent mathematical audit was performed.
