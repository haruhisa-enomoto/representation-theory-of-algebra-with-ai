# The full B_b cover and its attached-row kernel

Date: 2026-10-25T03:23:59+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor input: `/root` selected B_b as the next relative kernel and
supplied its ordinary cover kernel. The first pushout and identity
evaluator are constructing inputs from the notes cited below. Status:
`proved/agent` over Q, not independently audited or owner-checked.
No computation is used. No finite or infinite global-dimension
conclusion is drawn from this prefix alone.

## 1. Current source and the transgression module

Use the identity-domain evaluator of
`2026-10-25-032359-the-identity-second-quotient-has-a-complete-negative-unit-cartan-matrix.md`:

    0 -> B_b -> U_r --q_r-> W_m -> 0,
    E=U_r(first)+A_C(second),
    E/EM=W_m+A_C,      ann_M E=U_r,
    G=R+Z+E+S2,       H=Hom_B(G,-).

The negative-unit choice is m=d-1, but all maps below hold for every
positive m in this source. Write J_N=(T,T,T) for the coefficient
row of B_b. Its two directed vertex-one generators are a_N,b_N,
and it has one additional terminal vector s, with

    a_N J(t)=J_N(t),        b_N J(t)=J_N(xt),
    b_N c=J_N,2(1),         b_N d=J_N,2(y)+s,
    s rad R=0.                                              (1)

The remaining products are those in R0=rad P0. Thus there is the
actual sequence 0->S2_s->B_b->R0->0. The directed terminal vectors
aa',ba',ac,ad have coefficient multipliers 1,x,f,h, which are
independent. Consequently

    soc_2(B_b)=J_N,2 + k s.                                (2)

In particular the ordinary epimorphism P1^2->B_b, with heads
sent to a_N,b_N, covers the coefficient-terminal socle but does
not lift the inclusion of S2_s through an S2 source.

## 2. Complete maps from the evaluator quotient to B_b

A map from the tower Y_m to B_b is determined by its terminal-head
images. Write the directed part of its i-th image as

    A_i aa'+B_i ba'+C_i ac+D_i ad.

The relations z_1 and z_i-f_(i-1), with z=fy, force A_i+C_i=0
for every i. Thus each head has the independent choices

    aa'-ac,       ba',       ad,       J_N,2,       s.      (3)

Their coefficient multipliers kill f. The following actual lifts
through P1_a+P1_b produce the three directed choices:

    (a'-c,0),       (J12(1),a'-c),       (d,0).             (4)

For the middle lift, (1) gives
J_N,2(1)+b_N(a'-c)=ba'. Each lift in (4) already kills f before
mapping to B_b. The coefficient outputs lift through the first
P1 using coefficient vectors, and the s output lifts through the
retained S2_s. Those lifts also kill f.

Both attachment components defining W_m take values in coefficient
fT rows of Y_m. Therefore the chosen lifts kill the attachment
itself and extend from Y_m to W_m by zero on Q_A. This is a full
lifting statement, not merely vanishing after mapping into B_b.

After subtracting such a lift, a map W_m->B_b factors through A.
The coefficient-product equations classify its directed part:
the c image is a scalar multiple of ac and the d image the same
scalar multiple of ad, with the corresponding f coefficient row.
This is the canonical map A->P1_a->B_b. The remaining two head
outputs are arbitrary in J_N,2+k s and lift through P1_a+S2_s.
Thus every W_m->B_b map factors through P1^2+S2_s.

The canonical A map sends the cut vector z_2 to the nonzero J_N,2(z).
It does not descend to A_C. All remaining A_C->B_b maps have
terminal-socle image and factor through the same P1_a+S2_s. This
handles the second component of the actual quotient E/EM.

The calculations also give the exact dimensions

    h(Y_m,B_b)=m(d+4),
    h(A,B_b)=2d+3,
    h(W_m,B_b)=m(d+4)+2d+3,
    h(A_C,B_b)=2d+2,
    h_B(E,B_b)=(m+4)d+4m+5.                              (5)

No ordinary cover is assumed full on E: its additional s outputs
are precisely why the retained S2 term is necessary.

## 3. Fullness and minimality of the new approximation

Define the actual map

    F=(a_N,b_N,s):P1^2+S2 -> B_b.                        (6)

Old projective sources lift because its first two components already
give an ordinary epimorphism. The only Z maps into B_b are its
coefficient-zeta chain, which lifts through the first P1. Equation
(2) accounts for every S2 source map. Section 2 accounts for every
E source map. Thus (6) is a full right add(G) approximation.

The two P1 components are minimal: their vertex-one a_N,b_N
classes are independent modulo the coefficient row. Every map
from Z or E into B_b has coefficient-valued vertex-one image,
and all ordinary cross-projective or radical P1 paths also have
coefficient-valued image there. No such path produces either
directed vertex-one class.

The S2_s component is minimal as well. Any S2->P_i->B_b path
has coefficient-row image, since ordinary projective socles are
coefficient rows and their images under (1) contain no s. The
same is true through Z. For a path through E, a map S2->E lands
in soc_2(U_r), which is exactly its coefficient-terminal space by
the identity-source proof. This space is U_r J_c, where J_c is
the ordinary coefficient ideal of R. Every R-linear map to B_b
sends it into B_b J_c=J_N, so its s coordinate is zero. Hence
the s inclusion cannot factor through any other retained object.
The retained S2 itself has scalar endomorphism ring. These facts
prove right minimality of (6).

In order (P0,P1,P2,Z,E,S2), the complete H dimension vector of B_b
is therefore

    (d,d+2,d+5,1,(m+4)d+4m+5,d+1).                       (7)

Equations (2) and (5), rather than a formal dimension subtraction,
supply the nonprojective-source entries in (7).

## 4. The literal kernel is J_(1-f) plus A

Consider the ordinary map P1_a+P1_b->R0 with head images a,b.
Its kernel K_D has coefficient row

    J1: t |-> (-x t,t)

and two directed terminal generators

    c*=(-J12(1),c),       d*=(-J12(y),d).                 (8)

The terminal coefficient products of c*,d* are respectively
left multiplication by f,h into that row. Thus

    K_D=J_(1-f) + (J_f+k c*+k d*)
       =J_(1-f)+A                                       (9)

as an actual R-direct sum; h belongs to fT. Under the first two
components of (6), the row J1 and c* map to zero, while d* maps
to s by (1). If lambda_d:K_D->S2 selects its directed d* coefficient,
the exact kernel of (6) is consequently the inflated graph

    K_D -> P1^2+S2,
    k |-> (k,-lambda_d(k)).                              (10)

The functional lambda_d is an R-map: products of the directed
heads land in the coefficient row and do not produce d*. Conversely,
projecting a kernel vector of (6) to P1^2 gives a vector in the
kernel of the composite to R0, and its S2 coordinate is uniquely
the value in (10). This proves the claimed graph isomorphism.

Applying H to the full minimal approximation (6) gives the exact
projective-cover sequence

    0 -> H(J_(1-f))+H(A)
      -> H(P1)^2+H(S2) -> H(B_b) -> 0.                   (11)

Thus Omega H(B_b)=H(J_(1-f))+H(A) for the current generator. No
splitting of B_b from another relative kernel is asserted by this
calculation. In particular (11) does not by itself complete a
finite resolution or produce an infinite return.

Source provenance: frozen scratch SHA256 `20036302cb26fe96566e58fdcc80076a6c48bba849584fe91ac17d675a75f03f` before date, link, and current-status normalization.
