# Finite projective dimension of the T-dual gives an ARC transfer

Date: 2026-09-16T20:28:46+09:00
Agent: /root
Status: proved/agent; constructing-agent proof check, no independent audit
Scope: finite right modules over Artin algebras; all constructions preserve a fixed field

## Result and boundary

Let T be a Wakamatsu tilting right A-module, let T direct_sum M be
self-orthogonal in all positive degrees, and put

    Gamma=End_A(T),       N=Hom_A(M,T) in Gamma-mod.

If pd_Gamma N is finite, then

    ARC_R(A) => M belongs to add(T).                         (1)

No projective-dimension assumption on M or T is made. In particular,
when N is projective the proof does not assume injectivity of the
left add(T)-approximation or the T-biduality map of M. These are
conclusions obtained by killing a bounded cone.

There is an unconditional counterexample transfer behind (1): if
M is outside add(T) and pd_Gamma N is finite, the construction below
produces a finite nonprojective right A-module Z with

    Ext_A^{>0}(Z,Z direct_sum A)=0.                         (2)

The algebra does not change. Dually, ARC_L(A) gives the corresponding
conclusion when the right Gamma-module Hom_A(T,M) has finite projective
dimension. Therefore, under universal ARC, a hypothetical MSOC
counterexample must satisfy

    pd_Gamma Hom_A(M,T)=infinity,
    pd_(Gamma^op) Hom_A(T,M)=infinity.                      (3)

The general implication ARC_all=>MSOC_all remains open. This is a
transfer lemma inside its attack, not a new named universal arrow.
No publication-novelty claim is made.

## Conventions for the proof

Complexes are cohomologically indexed: H^j(X[s])=H^(j+s)(X).
All bounded derived categories below have finite modules as cohomology.
The phrase 'orthogonal in all degrees' includes negative degrees and
degree zero; it is stronger than positive Ext vanishing. We say a
bounded complex E is positively self-orthogonal when
Hom_D(E,E[i])=0 for i>0, without requiring it to be perfect.

## Bounded complexes orthogonal to A give ordinary ARC tests

Suppose E is a bounded complex such that

    Hom_D(E,A[i])=0 for all integers i,
    Hom_D(E,E[i])=0 for i>0.                               (4)

Shift E to have no positive cohomology. Choose a bounded-above finite
projective resolution R with R^j=0 for j>0, and choose n>=1 such that
H^j(E)=0 for j<=-n. Truncation gives a triangle

    Q -> E -> Z[n] -> Q[1],                               (5)

where Q is a bounded complex of projectives in degrees [-n+1,0],
and Z=coker(R^(-n-1)->R^(-n)) is a finite right A-module.

Since Q is perfect, the first condition in (4) gives
Hom_D(E,Q[j])=0 for every integer j. For i>0, the degree range of Q
also gives

    Hom_D(Q,Z[n+i])=Hom_D(Q[1],Z[n+i])=0,
    Hom_D(Q,A[n+i])=Hom_D(Q[1],A[n+i])=0.                 (6)

For example Z[n+i-1] is concentrated strictly below degree -n+1;
maps out of Q are computed by ordinary chain maps because Q is a
bounded projective complex. Applying Hom to (5), and using (6), gives

    Ext_A^i(Z,A)=Hom_D(E,A[n+i])=0,
    Ext_A^i(Z,Z)=Hom_D(E,Z[n+i])=Hom_D(E,E[i])=0.          (7)

If Z were projective, (5) would make E perfect. The class of targets
orthogonal to E in all degrees contains A and is thick, so it would
contain E, forcing id_E=0 and E=0. Thus E!=0 implies Z is an actual
nonprojective ARC counterexample. In particular ARC_R(A) implies
E=0 for every bounded E satisfying (4).

Only ordinary ARC is used here, not an eventual-Ext version or GARC.
The argument is included to make the degree bounds checkable.

## Wakamatsu coresolutions transfer total orthogonality to A

For any bounded E,

    Hom_D(E,T[i])=0 for every integer i
      => Hom_D(E,A[i])=0 for every integer i.             (8)

Write a Wakamatsu coresolution as exact sequences
0->K_j->T^j->K_(j+1)->0, with K_0=A and T^j in add(T).
The assumed vanishing gives, for arbitrary integers i and all j>=0,

    Hom_D(E,A[i]) = Hom_D(E,K_j[i-j]).                    (9)

For fixed i the right side is zero when j is sufficiently large:
boundedness of E supplies a uniform lower bound on the degrees in
which it can map to any module. This proves (8). This step needs
boundedness of E; it is not a claim about an arbitrary unbounded
complex.

## Construction of the bounded cone

Assume first N!=0 and pd_Gamma N=d<infinity. Choose a finite
projective left Gamma-resolution

    0 -> Q_d -> ... -> Q_1 -> Q_0 -> N -> 0.

Applying Hom_Gamma(-,T) to its projective terms gives a bounded
complex P of right A-modules in degrees [0,d], with

    P^j=Hom_Gamma(Q_j,T) in add(T).

The evaluation map M->Hom_Gamma(N,T), followed by the injection
Hom_Gamma(N,T)->P^0, defines a chain map u:M->P. We do not assume
that its degree-zero component is injective. Form the triangle

    M --u--> P -> E -> M[1].                             (10)

Self-orthogonality of T and boundedness of P identify
RHom_A(P,T) with the ordinary dual complex Hom_A(P,T), which is
the chosen projective resolution of N. The natural identification
on each Q_j is the add(T)-projective duality

    Q_j = Hom_A(Hom_Gamma(Q_j,T),T).

Also RHom_A(M,T)=N, since Ext_A^{>0}(M,T)=0. Under these
identifications RHom_A(u,T) is the augmentation onto N, hence a
quasi-isomorphism. Its map on degree zero is the identity on
Hom_A(M,T), as follows by evaluating a map M->T on each element of M.
Consequently

    Hom_D(E,T[i])=0 for all integers i.                  (11)

The complex E is bounded, so (8) gives total orthogonality to A.
It remains to check positive self-orthogonality; no assertion that
P itself is self-orthogonal is needed.

Because P is built from finitely many shifts of T, (11) gives
Hom_D(E,P[i])=0 in every degree. Moreover

    Hom_D(P,M[q])=0 for q>0,                             (12)

since P is in nonnegative degrees and Ext_A^{>0}(T,M)=0.
Explicitly each constituent P^j[-j] contributes
Ext_A^(q+j)(P^j,M)=0 for q>0 and j>=0; finite triangles give (12).
Applying Hom to (10) now gives, for i>0,

    Hom_D(E,E[i]) = Hom_D(E,M[i+1]) = 0.                 (13)

The final zero follows from the exact segment

    Hom_D(M[1],M[i+1]) -> Hom_D(E,M[i+1])
      -> Hom_D(P,M[i+1]),

whose outer groups vanish by self-orthogonality of M and (12).
Thus E satisfies (4).

If N=0, take P=0 and E=M[1]. The same proof applies, using complete
vanishing RHom_A(M,T)=0. This includes the total-invisibility case
from the preceding attack.

## Projectivity reflection and the actual test module

Under ARC_R(A), (4)-(7) force E=0. Hence u is a quasi-isomorphism.
Since M is a module and P is concentrated in degrees [0,d], it gives
an exact finite coresolution

    0 -> M -> P^0 -> ... -> P^d -> 0.                    (14)

Write K_1=coker(M->P^0). Dimension shifting along (14) in the first
variable, using Ext_A^{>0}(T,M)=0, gives
Ext_A^1(K_1,M)=Ext_A^d(P^d,M)=0 when d>=1. Thus its first sequence
splits and M belongs to add(T). For d=0, u is directly an isomorphism.

Conversely, if M is outside add(T), this same splitting argument
shows E!=0. The truncation construction (5) then produces the
nonprojective ordinary module Z in (2), without assuming ARC.
One explicit degree choice is to replace E by E[d], whose cohomology
is supported in [-d-1,0], and take n=d+2 in (5). For N=0 use d=0.
This constructs a finite module over A itself; no infinite sum,
change of coefficients, or unbounded object is the ARC witness.

## What remains

An infinite projective resolution of N produces a complex P unbounded
to the right. The finite argument does not authorize its use in
(8), in the termwise derived Hom comparison, or in the finite
truncation (5) yielding an ordinary ARC test. These are substantive
boundedness requirements, not notational inconveniences.

Thus (3) is a necessary profile for a counterexample under universal
ARC, not a contradiction: ARC does not assert that arbitrary modules
over Gamma have finite projective dimension. Another possible route
is to prove that N itself satisfies the ARC Ext conditions over Gamma;
then universal ARC makes it projective and (1) applies. The present
argument removes the separate biduality/projectivity-reflection gap
from that route but does not establish those Ext conditions.

## Provenance and canonical implications

The owner asked to continue the first attack after the
[one-step reduction](2026-09-16-200809-arc-msoc-one-step-cogeneration-reduction.md).
The Wakamatsu setup is from Enomoto, arXiv:2301.13498v2,
source/arxiv-source.tex, lines 393-454. The bounded-complex and cone
arguments above are proved here directly. Searches of the local
catalog and targeted web discovery did not certify publication
novelty of the precise criterion; no such novelty is claimed.

Record the finite-dual-dimension transfer and the two infinite-pd
obstructions as the strengthened current boundary. Keep universal
ARC=>MSOC open. This proof-internal attack lemma does not add a
named arrow or a new claim-catalog entry. No manuscript edit,
computation, or data output was made.
