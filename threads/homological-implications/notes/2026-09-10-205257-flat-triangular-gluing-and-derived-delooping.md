# Flat triangular gluing excludes an all-depth delooping obstruction

Date: 2026-09-10T20:52:57+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; all six sections independently audited in full by /root/fresh_gsc_route; mathematical text frozen at 20:30:33, final audit metadata only
Scope: finite-dimensional algebras over a field, finite RIGHT modules

## 1. The all-depth conclusion for the fixed candidate

For q>=1 write q-ddell_R(X) for the degree-q derived delooping
level of a finite right R-module X, and put

    G_q(R)=sup{q-ddell_R(X): X in mod R}.

Thus G_q concerns all finite modules, while q-ddell(R) is the
supremum over simples. The bounds below are separate finite
bounds for each q; no single bound independent of q is asserted.

The forty-dimensional candidate C=A_4 tensor_k B_10 in HI119/122
satisfies the explicit, deliberately coarse inequalities

    G_q(C) <= 25*4^q+2 for every q>=1.                       (1)

In particular EVERY finite right C-module Y has ddell_C Y<=102.
No fixed or varying family of modules over this C can supply the
HI119 obstruction at every ordinary level m. This conclusion is
independent of the recorded periodic endpoint of one approximation
chain: it excludes every possible such chain once m>=102.

The proof does not determine ddell C, decide whether it equals
two, or revisit the tensor-additivity question as a target.

The general mechanism is the following flat triangular estimate.
If R,S are finite-dimensional algebras and M is an R-S bimodule
projective as a LEFT R-module, then for

    Lambda=[[R,M],[0,S]]

one has, whenever the right-hand terms are finite,

    G_q(Lambda)
      <= max(G_q(R),G_q(S))+G_(q+1)(S)+2.                  (2)

Consequently, if G_q(R) and G_q(S) are finite for every positive
q, the same holds for Lambda. Projectivity of the connecting
module and the higher-degree hypothesis are explicit premises.
Neither is inferred from ordinary finite derived delooping.

## 2. Certificate operations with their degree shifts

A certificate for q-ddell X<=a consists of an exact sequence

    0 -> D_n -> ... -> D_0 -> X -> 0,
    n<=a,   (q+i)-dell D_i<=a-i.                            (3)

Ordinary k-dell uses stable retracts of higher syzygies. The
following operations use finite projective covers and ordinary
exact sequences throughout.

First, adding or removing a projective summand from X does not
change q-ddell X. For removal, take a certificate ending at
X direct_sum P. Lift the inclusion of the projective summand P
to D_0. The composite to P is the identity, so this splits P
from D_0; all preceding differentials land in its complementary
summand. Remove P and obtain a certificate for X. The ordinary
delooping bound on D_0 is unchanged by projective stabilization.
Addition follows by adding P at position zero. No claim about
removal of arbitrary nonprojective summands is used.

Second, finite direct sums preserve the maximum of the certificate
upper bounds, by padding the finite sequences with zeros and
taking their direct sum.

Third, the syzygy and inverse-syzygy estimates needed here are

    (q+1)-ddell(Omega X) <= q-ddell X,
    q-ddell X <= (q+1)-ddell(Omega X)+1.                     (4)

The first follows by rotating (3) through projective covers.
The resulting finite exact sequence resolves Omega X with terms
Omega D_i, with projective summands added as needed. A stable
retract exhibiting k-dell D_i<=b gives
(k+1)-dell(Omega D_i)<=b after one syzygy. Thus the same value a
works at degree q+1. This is a coarse estimate; the sharper
case-dependent decrement is not needed. For the second estimate,
append the projective-cover sequence of X to a degree-(q+1)
certificate for Omega X. Each old term moves from position i to
i+1, exactly absorbing the change of degree, and the value
increases by one.

We use the source-matched extension inequality

    q-ddell B <= q-ddell A + q-ddell D + 1
    for 0 -> A -> B -> D -> 0.                              (5)

It holds for finite right modules and every q>=1. Its proof uses
finite projective covers to rotate and combine the two finite
certificates, not closure of ordinary higher syzygies under
extensions. The primary source and exact locators are in Section 6.

These facts give the required COKERNEL estimate. Given

    0 -> A -> B -> C -> 0,

compose a projective cover P_B->B with B->C. The kernel of the
composite is Omega C direct_sum P for some projective P, because
every projective epimorphism to C is its cover plus a projective
summand. The inverse image of A gives the actual short exact
sequence

    0 -> Omega B -> Omega C direct_sum P -> A -> 0.          (6)

Apply (5) at degree q+1, then (4), and cancel P. This proves

    q-ddell C
      <= q-ddell B + (q+1)-ddell A + 2.                     (7)

In particular finite derived levels in EVERY positive degree for
A and B imply the same for C. The higher-degree premise on A
is essential to this proof; ordinary degree-one finiteness alone
does not supply it.

## 3. Local algebras: the higher-degree premise is proved

Let R be a finite-dimensional local algebra, not necessarily split,
of Loewy length ell. Then

    G_q(R) <= ell^q-1 for every q>=1.                       (8)

Here is the elementary proof, including the degree induction.
Let S be the unique right simple and set a_q=q-ddell S.
A simple submodule S of the right regular module exists, so S
is torsionless and a_1=0. This initially says only ordinary
degree-one finiteness, not arbitrary ordinary q-deloopability.

If a_q is finite, every semisimple module has degree-q derived
level at most a_q by the direct-sum property. The Loewy filtration
of any finite module has at most ell semisimple layers. Repeated
application of (5) gives

    G_q(R) <= ell(a_q+1)-1.                                 (9)

If R is semisimple, every module is projective and (8) is immediate.
Otherwise the embedded S lies in rad R: if it mapped nontrivially
to the simple top of the local regular module, it would split off
R and force R to be simple. Thus R->R/S is the minimal projective
cover, and Omega(R/S)=S as actual modules. The first estimate in
(4) gives

    a_(q+1) <= q-ddell(R/S) <= G_q(R).

Together with (9) and a_1=0, induction yields

    a_q<=ell^(q-1)-1,   G_q(R)<=ell^q-1.

This proves the all-positive-degree premise used below. It is the
same local degree induction as in Guo--Igusa, with the Loewy
filtration making its bound uniform over all finite modules.
For a self-injective algebra every finite module is a syzygy of
every positive order, by successive projective-injective envelopes;
in that case the sharper bound G_q=0 will be used.

## 4. Ordinary flat triangular gluing

Let Lambda=[[R,M],[0,S]], with _R M projective. A RIGHT module is
a triple E=(X,Y,phi), with X_R, Y_S, and

    phi:X tensor_R M -> Y.

Define the old-corner functor i(Y)=(0,Y) and the induction functor

    F(X)=(X,X tensor_R M,id)=X tensor_R e_R Lambda.

The functor i is exact and preserves projectives. Since
_R(e_R Lambda)=R direct_sum M is projective, F is also exact and
preserves projectives. Any exact additive functor preserving
projectives carries a projective resolution to a projective
resolution, with minimal syzygies agreeing up to projectives.
It preserves the stable retract in every ordinary delooping
certificate, and therefore each derived certificate (3). Hence

    q-ddell_Lambda F(X)<=q-ddell_R X,
    q-ddell_Lambda i(Y)<=q-ddell_S Y.                         (10)

For every E, without any condition on phi, there is the ordinary
exact sequence

    0 -> i(X tensor_R M)
      -> F(X) direct_sum i(Y) -> E -> 0.                    (11)

Its lower-corner maps are z |-> (z,-phi(z)) and
(z,y) |-> phi(z)+y, while the final upper-corner map is id_X.
The structure-map equations and exactness are immediate from these
displayed maps. Its first term is not claimed projective: only its
finite degree-(q+1) derived level over S is used.

By (10), the middle term has degree-q derived level at most
max(G_q(R),G_q(S)); the first term has degree-(q+1) derived
level at most G_(q+1)(S). Applying (7) gives (2), uniformly for
all finite right Lambda-modules. This proves the gluing theorem.

## 5. Exact block identifications for the forty-dimensional host

Use the fixed characteristic-five presentation from HI122, with
paths concatenating from left to right. Let

    L=k[u]/u^2,
    A_4=[[k,k],[0,L]],

where the connecting right L-action factors through L/rad L.
This is the quiver a->b with loop u at b and relations hu=u^2=0.
Let R be the six-dimensional local algebra

    R=k<x,y,z>/(x^2,y^2,z^2,zy,yx+2xy,zx-xz,yz-xz).

Its radical cube is zero and its radical square is nonzero, so
LL(R)=3. Let M be the three-dimensional right R-module generated
by p with px=3py and p(rad R)^2=0. The second factor is exactly

    B_10=[[k,M],[0,R]].

Its connecting LEFT k-module is free. Using G_q(k)=0 and (8),
formula (2) gives

    G_q(B_10) <= (3^q-1)+(3^(q+1)-1)+2=4*3^q.              (12)

Next put D=L tensor_k B_10. Distributing the two block idempotents
gives the literal triangular algebra

    D=[[L,L tensor_k M],[0,L tensor_k R]].                  (13)

The connecting left L-module is free of rank three. Since L and
R are split local, L tensor_k R is local: the ideal
rad L tensor R + L tensor rad R is nilpotent with quotient k.
Its Loewy length is four. Its radical fourth power is zero, while
(rad L) tensor (rad R)^2 is a nonzero part of its third power.
Thus (8) gives G_q(L tensor R)<=4^q-1. As L is self-injective,
G_q(L)=0, and (2) yields

    G_q(D) <= (4^q-1)+(4^(q+1)-1)+2=5*4^q.                 (14)

Finally the two block idempotents of A_4 identify

    C=A_4 tensor_k B_10 = [[B_10,B_10],[0,D]].              (15)

The connecting bimodule is k tensor B_10. It is the LEFT regular
B_10-module. Its right D=L tensor B_10 action uses the residue
map L->k on the first tensor factor and regular multiplication
on the second. In particular its left projectivity is exact,
despite its generally nonprojective right action. The dimensions
are 10+10+20=40, as required.

Apply (2), (12), and (14). For q>=1, 4*3^q<=5*4^q, so

    G_q(C) <= 5*4^q+5*4^(q+1)+2=25*4^q+2.

This proves (1), including the ordinary all-module bound 102.
The conclusion holds after every extension of the coefficient
field F_5, without a finite-dimensional-module window.

The old approximation computation reached a periodic input after
two stages. That fact alone did not rule out different higher-depth
approximations. The present theorem supplies the missing stronger
exclusion for this particular fixed algebra, since all possible
HI119 lower-bound certificates with m>=102 would contradict (1).
Nothing here decides its outstanding low numerical levels.

## 6. Literature boundary and provenance

The current HI119 claim and its three proof notes were read, as
was the recorded periodic endpoint
`threads/homological-implications/notes/2026-09-10-142527-split-type-reduction-and-periodic-tensor-endpoint.md`.
The present work targets DDLC finiteness, not the settled tensor
equality or ordinary-additivity questions.

The local source catalog and current external versions were checked
by /root/fresh_gsc_route. The exact
primary source read here is Ruoyu Guo and Kiyoshi Igusa,
*Derived Delooping Levels and Finitistic Dimension*,
arXiv:2311.00661v2, local source
`references/items/arxiv/2311.00661v2/source/GIrevise3.tex`.
Lines 889--933 state and prove (5); lines 934--954 prove the
degree-raising syzygy estimate; lines 958--973 prove all-degree
finiteness for local algebras and their ordinary one-point
extensions. The local proof above retains the necessary degree
induction instead of inferring arbitrary q from torsionlessness.
Lines 1194--1201 state an all-degree closure lemma, but (6)--(7)
give the actual cokernel argument used here independently of
that passage's compressed cross-references.

The uniform Loewy filtration argument (9) also occurs in the
current source Jiaqun Wei, Kaili Wu and Weiqing Cao,
*Degree-shifted derived invariance of derived delooping levels*,
`references/items/arxiv/2608.29634v1/source/dell-der-equ.tex`,
lines 733--824. Its exact version and bibliographic metadata were
checked by /root/fresh_gsc_route; the official title has “Degree-shifted,”
while the source TeX header has “Degree-shift.” Neither a current-literature
resolution of DDLC nor publication novelty is asserted here.

The lead assigned the all-depth obstruction test. This agent
supplied the flat-gluing inequality, the uniform local bound,
and the exact blockwise exclusion of the forty-dimensional host.
The GSC agent independently checked the cokernel construction,
degree shift, projective stabilization and flat induction in
outline before freezing. The independent audit by /root/fresh_gsc_route, dated
2026-09-10T20:33:50+09:00, passed all six sections with no mathematical
correction. It checked both literal block decompositions, the left-sided
flatness, projective cancellation, every degree shift, and the distinct
HI122 parameter px=3py. /root read the proof and the complete audit before
promotion; /root/fresh_nakayama_route also checked its canonical scope.

All maps and bounds are symbolic. No QPA calculation or finite census
is used in this theorem. The full DDLC conjecture
remains open; this is a bounded exclusion of a concrete candidate
and its flat triangular construction mechanism.

## Canonical implications

The general HI119 obstruction remains valid. The specific forty-dimensional
host of HI122 cannot realize it at every depth, since all its finite right
modules have derived delooping level at most 102. Its low numerical levels
and the unrestricted derived-delooping finiteness conjecture remain open.
