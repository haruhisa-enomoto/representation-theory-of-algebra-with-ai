# Derived delooping for Ringel--Zhang endomorphism algebras

Date: 2026-09-11T02:02:08+09:00
Agent: /root/dell_generator_cogenerator
Status: proved/agent; full symbolic proof and exact source transport checked by /root and /root/dell_generator_cogenerator, with a further independent full audit by /root/last_layer_audit
Scope: every field, q nonzero and different from one, every t; finite LEFT A-modules and RIGHT endomorphism modules.

Theorem: over every field, if q!=0,1, then E=End_A(A direct_sum M_t)
has finite right derived delooping in every degree, for every t.
For t!=q, every finite right E-module has h-ddell at most14 for every
h>=1; for t=q, the uniform bound is15. The direct all-degree simple
bound at t!=q is2. The exceptional value q=t=1 is not covered.

For E=End_A(A direct_sum M_t), every finite right E-module has every
positive-degree derived delooping level at most 15. The generic bound is
14; the exceptional t=q algebra is derived equivalent, through a tilting
module of projective dimension one, to the generic t=q^2 algebra.
The proof is symbolic and uses no bounded relative-kernel calculation.

## 1. Conventions and checked prior scope

Let k be a field, q nonzero, and

    A=k<x,y,z>/(x²,y²,z²,yz,xy+qyx,zx-xz,zy-xz).

Write u=yx, v=xz, J=rad A. The basis is 1,x,y,z,u,v.
All products involving J² are zero, and the nonzero radical products are

    xy=-q u, yx=u, xz=zx=zy=v.

Use LEFT A-modules M_t with basis e,f,g, actions

    xe=t f, ye=f, ze=g, Jf=Jg=0.

Set G=A direct_sum M_t, E=End_A(G) with ordinary composition,
F=Hom_A(G,-), with RIGHT E-action by precomposition.
The two right E-projectives are P_A=F(A), P_M=F(M_t); denote their
tops by S_A,S_M. The algebra E has dimension 15 for every t.

The local Ringel--Zhang computation ledger supplies exactly this left
module convention. Its literature source is Ringel--Zhang,
*Gorenstein-projective and semi-Gorenstein-projective modules*,
arXiv:1808.01809v2, source/arxiv-source.tex, lines 1162--1229 and
1332--1360. The latter proves that M_q is semi-Gorenstein-projective
but not torsionless when q has infinite order. The proof below uses
the displayed multiplication directly and does not require infinite
order. A targeted search of the RZ, weak-Gorenstein-symmetry and
homological-implications canonical records found no existing DDLC
closure for this endomorphism host. The FAC squaring algebra and
selfinjective quantum exterior host are different algebras.

For h>=1, h-dell X is the least d>=0 such that Omega^d X is a stable
direct summand of Omega^(d+h)Y for some finite module Y. In an
h-ddell certificate of length n and bound m, the i-th resolving term
C_i must satisfy (h+i)-dell C_i<=m-i. These shifts are essential.

## 2. Two elementary Hom calculations

Every map M_t->A has image in J. It is determined by the image of e,
which belongs to

    span(x-(t/q)y,u,v).

Write j_t for the map

    e |-> x-(t/q)y, f |-> u, g |-> (1-t/q)v.

Together with the two top-to-socle maps e|->u,v this gives a basis
of Hom_A(M_t,A). End_A(M_t) is k times the identity plus the
square-zero two-dimensional radical of top-to-socle maps.

Put H=F(k). The top map M_t->k is a right add(G)-approximation:
all A-source maps lift since A is projective, and Hom_A(M_t,k) is
one-dimensional. Its kernel is k². Thus

    0 -> H² -> P_M -> H -> 0,
    Omega_E H = H².                                      (1)

The projective map is minimal since P_M is indecomposable and H
is nonzero. In particular h-dell H=0 for every h.

Also

    Omega_E S_A=F(J),                                    (2)
    0 -> H² -> Omega_E S_M -> S_A -> 0.                  (3)

For (3), F(soc M_t) has A-component soc M_t and M-component
rad End(M_t); its quotient in rad P_M has dimension vector (1,0).
These formulas hold at t=q as well.

## 3. Complete closure when t is different from q

Consider

    p:A² direct_sum M_t -> J,
    p(a,b,m)=a y+b z+j_t(m).                             (4)

It is onto, because its three top images are y,z,x-(t/q)y.
When t!=q, the restriction j_t:rad M_t->J² is an isomorphism,
and every map M_t->J factors through j_t by an endomorphism of
M_t. Thus (4) is a right add(G)-approximation. It is minimal:
the A summands reach two independent top directions not reached
by M_t; the M_t summand reaches the remaining direction, which
cannot be reached by maps M_t->A²->J, since those land in J².

The kernel lies in J direct_sum J direct_sum rad M_t, since the
top map is an isomorphism. For each a,b in J, there is a unique
m in rad M_t such that a y+b z+j_t(m)=0. Projection onto the
first two coordinates is therefore an A-module isomorphism

    ker p = J direct_sum J.

This proves the actual recurrence

    Omega_E F(J)=F(J)².                                 (5)

Hence h-dell F(J)=0 and h-dell S_A<=1 for every h. Pull (3) back
along P_A->S_A. The projective quotient splits, giving

    0 -> F(J) -> H² direct_sum P_A -> P_M -> S_M -> 0.   (6)

All three resolving terms in (6) are infinitely deloopable, by
(1) and (5). Therefore

    h-ddell S_M<=2, h-ddell S_A<=1 for every h>=1.

In particular ddell_RIGHT E<=2 when t!=q. This excludes every
generic parameter in this family from the universal DDLC attack.
It does not assert an exact lower bound.

## 4. Derived equivalence closes t=q whenever q!=0,1

The construction in this section was supplied by /root and independently
checked here. Put X=M_(q²), Y=M_q. There is an exact sequence

    0 -> X --i--> A --pi--> Y -> 0,                       (10)
    i(e)=x-qy, i(f)=u, i(g)=(1-q)v.

It is exact because q!=1. The epimorphism pi is automatically a
right add(A)-approximation. The map i is a left add(A)-approximation:
Hom_A(X,A) is spanned by i and the top-to-u,v maps, while

    (x-qy)x=-qu, (x-qy)z=v.

Thus the latter maps factor through i followed by right multiplication
on A. This verifies every condition of an almost add(A)-split sequence.

The exact source is Wei Hu and Changchang Xi, *Almost D-split sequences
and derived equivalences*, arXiv:0810.4757v1,
references/items/arxiv/0810.4757v1/source/arxiv-source.tex:
definition416--426, lemma574--594 and proof596--625, theorem732--763.
The lemma proves that the resulting equivalence has a tilting module
of projective dimension at most1. The source composes morphisms in
path order (lines219--222), so its left endomorphism modules are the
right modules for our ordinary-composition endomorphism rings.
The same opposite is applied on both ends; no module side is exchanged
in the stated right-sided conclusion.

Consequently

    E'=End_A(A direct_sum X) and E_q=End_A(A direct_sum Y)

are derived equivalent with width at most1. The concrete right E'
tilting module is

    T=F'(A) direct_sum coker(F'(i):F'(X)->F'(A)),
    F'=Hom_A(A direct_sum X,-).

The cokernel has dimension vector (3,0), since every composite
X->A->Y is zero. Thus dim T=12 and its displayed projective
resolution has length1. Hu--Xi identifies End_(right E')(T) with
E_q in ordinary composition. Since q²!=q, Section 3 applies to E'.

For completeness, the uniform module bound needed for transport is
available directly. Let W=J² and R=rad E'. Write H0 for top-to-W
maps X->A and Q0 for maps A->rad X. In target-row/source-column
notation, direct multiplication gives

    R² subset [[span(x-qy,W), H0],[Q0, rad End(X)]],
    R³ subset [[W,H0],[Q0,0]],
    R⁴ subset [[W,0],[0,0]], R⁵=0.                       (11)

Here all maps in H0 kill rad X, all maps in Q0 kill J, and
J³=0, so every subsequent vanishing follows from those actions.
The same bound R⁵=0 holds for the other parameters. The audited
all-degree Loewy filtration estimate of HI136, applied to the
simple bound2 in Section 3, therefore gives

    h-ddell_(E') Z <= 5(2+1)-1=14                       (12)

for every finite right E'-module Z and every h>=1.

The relevant transfer source is Jiaqun Wei, Kaili Wu and Weiqing Cao,
*Degree-shift derived invariance of derived delooping levels*,
arXiv:2608.29634v1, source/dell-der-equ.tex:
right-module conventions186--200, transfer599--670, main theorem
674--691, global inequalities827--884. We use its global degree-shift
statement, not an unshifted claim or a submodule-closure claim.

The following argument spells out the projective corrections and
retains the degree that is dropped typographically in the last part
of that source's global-bound proof. Normalize an equivalence
Phi:D^b(R)->D^b(S) and inverse Psi of width w so that Psi sends
S-modules into complexes with homology in [-w,0], and S-projectives
to complexes of R-projectives supported in [-w,0]. Put

    U(C)=Omega^0 Psi(C).

Here indices are HOMOLOGICAL, as in the source: homology in [-w,0]
means cohomology in [0,w]. For a projective resolution P of Psi(C),
Omega^0 is coker(P_1->P_0), not H_0; the differential P_0->P_(-1)
may be nonzero. The modules U(C) are defined up to projective summands. For a short exact sequence 0->A->B->C->0, its transformed triangle
can be represented by a degreewise split exact sequence of projective
complexes 0->P_A->P_B->P_C->0. At the cokernel cut, the only possible
obstruction to left exactness comes from H_1(P_C). This group is zero
because Psi(C) has homology in [-w,0]. Hence U carries the sequence
to a short exact sequence, with projective additions if separately
chosen representatives for U are used. The same tail
construction for 0->Omega C->P->C->0 gives

    U(Omega C) = Omega U(C) stably.                     (13)

Indeed Psi(P) has no projective terms above degree0, so its positive
projective tail contributes only a projective correction at the cut.
This construction also preserves direct sums and stable retractions.
For any finite R-module B, the projective-tail comparison for the
equivalence and inverse gives

    U(Omega^w Phi(B)) = Omega^w B stably.               (14)

Here Omega^w Phi(B) is an actual S-module. The comparisons (13)--(14)
are precisely the source's descent and key-syzygy identities, with
projective corrections retained rather than cancelled nonprojective
summands.

Now take a degree-(h+w) certificate of bound b for Omega^w Phi(B).
Apply U to its consecutive short exact sequences. Use (13) to
transport every required stable retraction, obtaining a certificate
of the SAME degree h+w and bound b for Omega^w B. Added projectives
have all delooping levels zero. Finally append the first w projective
covers of B. Each old term moves w positions, so its required degree
becomes exactly h+w+i, as before, and its level bound is still b-i.
This proves the quantitative transfer

    h-gddell(R) <= (h+w)-gddell(S)+w.                  (15)

The construction also works in the reverse direction after reversing
the normalization. Applying (15) to the width-one equivalence above
and (12) proves

    h-ddell_(E_q) B <=15

for every finite right E_q-module B and h>=1. Thus the exceptional
Ringel--Zhang witness is also excluded from the DDLC counterexample
search. The universal conjecture remains open.


## Canonical implications

Claim 149 excludes this entire endomorphism family, including t=q, from
universal DDLC counterexample selection. The universal conjecture remains
open. The exceptional direct-syzygy calculations are unnecessary for this
conclusion: the degree shift is supplied by the width-one derived equivalence.

## Independent full audit

/root/last_layer_audit independently verified the entire proof, including
the Hu--Xi approximation hypotheses, its projective-dimension-one tilting
module, composition sides, dimension twelve, the generic kernel recurrence,
and the radical fifth-power calculation. The audit checked the transfer
in homological indices: exactness at the cut uses H_1=0, images of
projectives have projective zeroth cuts, and the composition comparison
adds only projective summands. It returned PASS for the bound fifteen
and every degree h>=1. No numerical kernel computation is load-bearing.
