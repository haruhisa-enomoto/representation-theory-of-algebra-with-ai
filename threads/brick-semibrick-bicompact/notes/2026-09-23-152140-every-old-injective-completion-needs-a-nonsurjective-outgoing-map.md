# Every old-injective completion needs a nonsurjective outgoing map

Date: 2026-09-23T15:21:40+09:00
Agent: /root
Status: proved/agent

## Result

For the branching bypass algebra A_b over C, let B be the distinguished
thin brick and let J=I_y^C be the old suffix injective of dimensions
(21,6,1) on z,x,y. Suppose B,J are lower canonical labels of a
bicompact torsion pair. Then some further lower label E satisfies

    E_y nonzero,       G_E:E_x->(E_y)^6 not surjective,

where G_E combines the six outgoing arrows from x to y.

There is no support, dimension, or kernel bound. This strengthens the
[invertible-map theorem](2026-09-23-151141-invertible-outgoing-maps-fail-with-arbitrary-prefix-support.md).
The nonzero-kernel case requires an additional orbit estimate and
a torsion-generation argument on the hereditary z,x subquiver.
Nonsurjective maps remain outside the conclusion; no full campaign
node is resolved.

## Established reductions

We use three proved inputs from the preceding notes.

- Every y-zero lower companion of B,J is supported on the four
  middle vertices. In particular it has no maps to B_0=B/S_y.
- If a further positive-y label E has surjective G_E, put
  c=dim E_y, n=dim E_o, a=dim E_z, k=dim ker G_E, and
  h=dim Hom(E,Q_0), where Q_0 is the constant five-vertex prefix
  quotient of B. Simultaneous opposite extensions, with the quadratic
  bypass correction, force at least one of

      (L) c=21h+5n,       (R) 21a=440c+120k.

  Every type-R label has no maps to B_0. A type-L label with
  k=0 generates S_x.
- The fixed injective hyperplane witness Y has simple socle S_y,
  contains rad B, and has old z,x submodule M_U in Y/S_y,
  with remaining quotient a sum of Q_0 and S_o. Here U=ker(t_2)
  in the six-dimensional x-space of the injective. The map e_1
  of M_U is surjective. If M_U is torsion and all positive-y
  lower labels other than B have surjective G, then Y is
  torsion-free and Y/S_y is torsion. It must embed in an open
  upper label, contradicting the formal path-ratio theorem.

The first input is in the
[old-injective note](2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md).
The Ext dichotomy and surjectivity of e_1 on M_U are proved in the
[invertible-map refinement](2026-09-23-151141-invertible-outgoing-maps-fail-with-arbitrary-prefix-support.md).
The witness itself and the open-orbit quotient test are in the
[hyperplane note](2026-09-23-145307-complete-outgoing-maps-cannot-finish-the-old-injective-boundary.md).

It remains to prove that a type-L label with k>0 also puts M_U
in the torsion class. Fix such a label E for the rest of the proof.

## Removing the kernel and retaining the prefix estimate

Let E'=E/S_x^k. Its outgoing map is invertible, so it lies in the
Gamma chart: the prefix incidence algebra, twenty-one arrows z->Y,
and five arrows o->Y. Projection from the surjective outgoing chart
is open, so E' has an open Gamma-orbit, although it need not be
a brick.

Since S_x embeds in E and E is a brick with E_y nonzero,

    Hom(E,S_x)=Hom(E',S_x)=0.                                (1)

Otherwise an epimorphism E->S_x followed by a nonzero inclusion
S_x->E would be a nonzero noninvertible endomorphism of E.
The second vanishing follows by composing with E->E'.

We also have Hom(S_x,J)=Ext^1(S_x,J)=0, since J is the old
injective. Thus Hom(E',J)=Ext^1(E',J)=0. The type-L prefix
normal form of the preceding note applies to E'. Its middle colimit
W has dimension h, and

    E'_y=W^21 direct-sum (E_o)^5,
    E'_z=W direct-sum Z,       t=dim Z=a-h.

For the six-vertex prefix algebra P, write E'|P=F direct-sum S_z^t,
where F has z-space W and its incoming c_j images span W.
Put

    ell=440h+105n,       A_0=120h+29n,
    D=dim End_Gamma(E').

The fixed-prefix normal form has an affine parameter space of dimension
ell*t. Its isomorphisms act through Aut_P(F) times GL(Z), with
stabilizer Aut_Gamma(E'). The possible Z->W translation has already
been removed by the invariant complement used in the preceding note.
The open orbit therefore gives

    D<=dim End_P(F)+t^2-ell*t.                              (2)

Brickness of E, not of E', gives

    dim End_P(F)<=h^2+n^2.                                  (3)

Indeed an endomorphism of F vanishing on W and E_o extends by
zero on Z,E_y and ker G_E to E. It also commutes with the extra
maps into ker G_E, since their sources are E_z and E_o.
As E_y is nonzero, this endomorphism must be zero. Restriction to
W and E_o is therefore injective on End_P(F).

Since D>=1, (2)--(3) imply

    t(ell-t)<=h^2+n^2-1.                                    (4)

## The extension orbit contributes the missing inequality

The extension E of E' by S_x^k has parameter space

    Ext^1(E',S_x)^k.

By (1), the usual arrow cocycles give

    e=dim Ext^1(E',S_x)
      =6a+n-6c
      =6t-A_0.                                              (5)

In detail, only the six arrows z->x and the bypass d:o->x
have blocks into S_x. All such blocks satisfy the relations because
every relation involving them ends at y. Their space has dimension
6a+n. The coboundaries have dimension 6c: their kernel is
Hom(E',S_x)=0.

Every extension in this family has S_x^k as its full submodule
annihilated by G, so an isomorphism of middle terms preserves it
and descends to E'. The group Aut(E') times GL_k acts on the
extension space. Its stabilizer at E is Aut(E): the possible kernel
Hom(E',S_x^k) of lifting endpoint automorphisms is zero. Since E
is a brick, this stabilizer has dimension one.

The canonical orbit of E is open. Pulling it back to a linear
cocycle representative of the extension space gives an open orbit
of this group. Consequently

    e*k<=D+k^2-1.                                           (6)

Also (1) says that the incoming arrows generate all of E_x, so

    k<=6a+n-6c=e.                                           (7)

As c=21h+5n>0, we have h+n>0. Equations (5)--(7) force
t>h+n. Equation (4) then rules out the interval
[h+n,ell-h-n]: throughout that interval the minimum of
t(ell-t) is (h+n)(439h+104n)>h^2+n^2. Hence

    t>=T_0:=439h+104n.                                      (8)

## The hereditary quotient

Quotient E by its submodule generated at o,u1,u2,v1,v2. At z
this submodule is W. At x its dimension is exactly 6h+n, and
at y it is all of E_y.

For the x-dimension, the six first-arrow images of W are independent:
composing them with e_2 gives the six independent old paths a_1 e_2,
each on W. The d-image of E_o is independent of these images,
because its positive outgoing components are the coordinate inclusions
in the separate (E_o)^5 part of E_y. This remains true when maps
into ker G_E are present. The old paths from W and the positive
bypass paths from E_o generate all of E_y by the type-L isomorphism.

The quotient is therefore an H-module Q on the hereditary six-arrow
quiver z->x, with

    dim Q=(t,v),       v=A_0+k.                             (9)

It belongs to T(E), and (1) makes it generated at z. In particular
v<=6t, also immediate from (5)--(7).

We next prove the stronger lower bound

    v>5t.                                                   (10)

Combine (2), (3) and (6). Substituting v=A_0+k gives

    1 <= P(t,v)
      := t^2+v^2-6tv +(280h+69n)t
         -(120h+29n)v +h^2+n^2.                             (11)

The nonnegative Ext dimension

    dim Ext^1(J,E)=440c+120k-21a

gives a second bound

    v >= v_min(t):=(21t+5181h+1280n)/120.                   (12)

Here is an explicit verification that (11) forbids v<=5t.
At the latter endpoint,

    P(t,5t)=-4t^2-(320h+76n)t+h^2+n^2<0

by (8). Write t=T_0+s with s>=0. At the lower endpoint,
direct expansion gives

    P(t,v_min(t))
      = -438h^2 -(1039/5)hn -(5321/225)n^2
        -((39/20)h+(223/600)n)s -(31/1600)s^2 < 0.           (13)

All coefficients have the displayed signs, and h+n>0.
For fixed t, P is convex in v. If v_min(t)<=5t, its values
on that whole interval are bounded above by the larger endpoint
value, which is negative. This contradicts (11). If v_min(t)>5t,
(12) already proves (10). Thus in every case

    5t<v<=6t.                                               (14)

The identities in (11)--(13) are rational polynomial identities,
not numerical approximations.

## The quotient generates the old witness part

Set r=6t-v, so 0<=r<t by (14). For any H-module X, the
hereditary Euler form is

    dim Hom_H(Q,X)-dim Ext_H^1(Q,X)
       =t dim X_z-r dim X_x.                               (15)

Every quotient X of M_U still has surjective e_1:X_z->X_x.
If such a quotient is nonzero, dim X_z>0 and dim X_x<=dim X_z.
Therefore (15) is at least

    (t-r) dim X_z>0.

In particular no nonzero quotient of M_U belongs to Q^perp.
Apply the torsion decomposition for T_H(Q): its torsion-free quotient
of M_U must vanish. Hence

    M_U belongs to T_H(Q), and therefore to T_(A_b)(E).      (16)

This uses torsion generation, not the stronger assertion that a
fixed sum of Q maps onto M_U.

## Completing the exclusion

Suppose a bicompact completion of B,J had surjective G on every
further positive-y lower label. The y-zero companions, J, and all
type-R companions have no maps to B_0. If no type-L companion
occurred, the open-orbit quotient test would contradict the nonopen
orbit of B_0. Thus a type-L label occurs.

If its kernel is zero, it generates S_x, and J generates S_z.
Then M_U is torsion. If its kernel is nonzero, (16) gives the
same conclusion directly. In both cases the injective hyperplane
witness Y is torsion-free, has Y/S_y torsion, and contains rad B.
The resulting embedding in an open upper label contradicts the
formal path-ratio theorem. This proves the result.

## Canonical implications

The nonzero-kernel gap in the preceding invertible-map argument is
closed by the second orbit estimate and hereditary Euler test.
A completion retaining B,J requires a further positive-y label
whose combined outgoing map is genuinely nonsurjective. This is
uniform in its support and dimensions.

The earlier explicit large-kernel supplement is included in this
new exclusion when all the additional outgoing maps are surjective;
its independent quotient construction remains valid. The outstanding
case is a label with nonzero cokernel of G. No full campaign target
is resolved. This proof uses Claims 82, 99 and 130 through the
cited reductions; no new catalog entry or durable computation is needed.
