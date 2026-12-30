# Semisimple first extensions and their full evaluators

Date: 2026-10-25T04:51:03+09:00
Agent: /root/field_reductions
Coauthor construction: `/root` proposed the full S2^t extension family;
the source equations are the joint construction with
`/root/graded_realization` in the preceding source note. Status:
`proved/agent` over Q, not independently audited or owner-checked.
No computation or parameter census is used.

## 1. Every extension and its actual pushout

Keep the repaired ordinary algebra R, R0=rad P0, and the actual
projective presentation

    0 -> K_D=J_(1-f)+A --j--> P1^2 --(a,b)--> R0 -> 0.

Its coefficient row is t->(-xt,t), and its two attached terminal
vectors are c*=(-J12(1),c), d*=(-J12(y),d). Put K=S2^t,
where t>=1. Every map K_D->K kills the coefficient row, because
a' transports that row from vertex one to vertex two while K
has zero vertex-one component. It is therefore determined
freely by the images of c*,d*.

Moreover Hom_R(P1^2,K)=0. The projective presentation thus gives
an actual identification of extension classes, with endpoints fixed,

    Ext_R^1(R0,K)=Hom_R(K_D,K)=K+K.                     (1)

For kappa=(kappa_c,kappa_d), let lambda_kappa kill the row and
send c*,d* to those two vectors. Its representing extension is
the literal pushout

    U_kappa=(P1^2+K)/{(j(ell),-lambda_kappa(ell)):ell in K_D},
    0 -> K -> U_kappa --q_kappa--> R0 -> 0.             (2)

The injection of K in (2) is monic because j is monic. In U_kappa
write a_N,b_N for the two P1 heads and J_N=(T,T,T) for the row.
The additional products are exactly

    a_N J(u)=J_N(u),       b_N J(u)=J_N(xu),
    b_N c=J_N,2(1)+kappa_c,
    b_N d=J_N,2(y)+kappa_d.                             (3)

All remaining products are inherited from R0, and K rad R=0.
Thus (2) gives all classes, not only a suggested action table.
The class is nonsplit exactly when kappa is nonzero by (1).

Let H_kappa=span(kappa_c,kappa_d) inside K, and choose a vector
space complement K_unused. Both are R-submodules, so the pushout
gives the actual ordinary decomposition

    U_kappa=U_(kappa,H_kappa)+K_unused.                  (4)

The latter summand maps to zero under q_kappa. Its dimension may
be arbitrarily large. No hypothesis that the two vectors span
K is imposed below.

## 2. Maps from R0 and categorical radicality

The preceding actual source note
`2026-10-25-045103-the-radical-first-quotient-has-exact-source-and-evaluator-defects.md`
proves

    End_R(R0)=k id+V,       dim V=d+1,       V^2=0,

with radical maps a->J(t), b->mu J(zeta). In particular R0
is split indecomposable. Solve the same generator equations
for R0->U_kappa. The coefficient relation gives

    a -> alpha a_N+J_N,1(u),
    b -> alpha b_N+J_N,1(v),

because 1,x,x^2 are independent. The c and d relations in (3)
then give, in the independent coefficient and K components,

    vx=vy=0,       alpha kappa_c=alpha kappa_d=0.

For every nonzero kappa this forces alpha=0 and v=mu zeta.
There are no additional maps into K_unused: R0 is generated
at vertex one, while K has only a vertex-two component. Thus

    Hom_R(R0,U_kappa):
       a->J_N,1(u),       b->mu J_N,1(zeta),              (5)
    q_kappa Hom_R(R0,U_kappa)=rad End_R(R0).             (6)

The map in (6) is an isomorphism of vector spaces. It follows
directly that q_kappa is categorically radical: for every map
g:R0->U_kappa, the endomorphism q_kappa g is radical and
1-q_kappa g is invertible. This conclusion includes (4); it
does not require U_kappa to be indecomposable.

Every map (5) has the explicit projective factorization

    R0 -> P1 -> U_kappa,
    a->J11(u), b->mu J11(zeta),       e1->a_N.            (7)

In particular its image is coefficient-valued and it kills
the source coefficient row.

## 3. Delta and the identity-second evaluator

The dimension vector of U_kappa is

    (d,d+2,d+4+t).

A Z map cannot have directed a_N or b_N image, since their
coefficient multipliers 1,x are independent. Its coefficient
parameter must kill right x and y, leaving exactly k zeta.
No map Z->K_unused exists because a' is the identity on Z.
Consequently

    h(Z,U_kappa)=1,       delta(U_kappa)=-1.              (8)

For any nonzero finite D define

    M=Hom_k(D,K),       B=R semidirect M,
    E=U_kappa(first)+D(second),
    (u,v)theta=(theta(v),0).

All linear evaluations are present, so

    EM=K,       ann_M E=U_kappa,       E/EM=R0+D.         (9)

Every endomorphism is uniquely

    lambda id + [alpha q_kappa,beta;0,0],
    alpha:R0->U_kappa,       beta:D->U_kappa.             (10)

Indeed the full rank-one evaluation equations force the same
scalar on all of K and all of D. This remains true for the
unused directions in (4). By (5)--(7), alpha q_kappa alpha'=0.
Hence the zero-operator ideal in (10) has cube zero, and End_B(E)
is split local. The full evaluator therefore does not split
the unused ordinary K summand: projection to it would fail to
commute with all evaluations into K.

It follows that R+Z+S2+E is basic with six summands. The evaluator
has nonzero ideal action and is distinct from the inflated objects.
The first R0 block of its radical factors P1 by (7); the remaining
loop quotient is

    Hom_R(D,U_kappa)/[R+Z+S2](D,U_kappa).                 (11)

This is not asserted to vanish for arbitrary D.

The earlier actual Hom calculation of R0 is unchanged:
beta(R0)=-1 and gamma(R0)=1. Combining this with (8), the
exact Cartan determinant is

    -[d-2+beta(D)+(d-1)gamma(D)].                         (12)

The determinant is independent of t and of the nonzero extension
class kappa, but its homological obligations are not removed by
this identity.

## 4. The semisimple-corrected cover of U_kappa

There is the actual ordinary epimorphism

    P1^2+K -> U_kappa,

given by the pushout quotient in (2), with literal kernel K_D
embedded as

    ell -> (j(ell),-lambda_kappa(ell)).                  (13)

For the generator R+Z+S2+E, the old projectives lift this map.
Z maps lift through the first P1 by their coefficient-zeta
chain. The terminal socle of U_kappa is J_N,2+K: its directed
terminal multipliers 1,x,f,h are independent. Thus every S2
map lifts through first-P1 coefficient vectors and the displayed
K summand. The first-family maps R0->U_kappa lift by (7).

Therefore (13) becomes a full relative presentation precisely
when the remaining second-family D maps into U_kappa lift its
epimorphism. Under that actual lifting hypothesis,

    0 -> H(K_D) -> H(P1)^2+H(K) -> H(U_kappa) -> 0       (14)

is exact, with projective middle term. The K directions are
not discarded merely because some are generated in the ordinary
radical: maps S2->P1^2 have coefficient image and cannot supply
their independent K components. Along with the two independent
S1 head classes, this proves right minimality of the displayed
full map. In any finite-pd case (14) consequently gives

    pd H(U_kappa)=1+max(pd H(J_(1-f)),pd H(A)).           (15)

The lifting hypothesis is explicit; it is not assumed for
an arbitrary D.

## 5. The generic first-R0 approximation and its exact kernel

Put

    s_R=dim Hom_R(D,R0)/q_kappa Hom_R(D,U_kappa),

and choose actual representatives delta_1,...,delta_(s_R).
Let f_0:E->R0 be q_kappa on the first coordinate, and f_j
be delta_j on the second coordinate. Then

    F:E^(s_R+1)->R0,       F=sum_j f_j                  (16)

is full on R+Z+S2+E. Ordinary projective maps lift through
P1^2->U_kappa. Z and S2 maps into R0 are coefficient-valued
and lift there. The first-family End_R(R0) consists of its
identity, supplied by f_0, and the maps (6). The second-family
quotient is exactly the chosen basis; its liftable part is
supplied by second-to-first maps beta in (10).

The same equations prove right minimality and sourcewise
annihilator reduction. If a map E->ker F has scalar operators
lambda_0,...,lambda_(s_R), its first-coordinate equation is

    (lambda_0 id+q_kappa alpha_0)q_kappa=0.

Equation (6) forces lambda_0=0. Its second-coordinate equation
then forces every remaining lambda_j=0 by independence modulo
q_kappa Hom(D,U_kappa). Thus all E maps into the kernel land
in its annihilator; the other retained sources are inflated.
That annihilator is literally

    K+U_kappa^(s_R),

because f_0 restricts to q_kappa on the first U coordinate,
while all f_j with j>0 kill every U coordinate. Therefore

    Omega H(R0)=H(K)+H(U_kappa)^(s_R).                   (17)

Here H(K)=H(S2)^t is projective, including every unused direction.
Equation (17) is a completed actual kernel statement. Any further
all-D return argument is the graded agent's separate task; no
such argument is independently rechecked in this note.

## 6. The zero class is explicitly outside the assertion

If kappa=0, the first extension splits as U=R0+K and q is the
projection. Then q is not categorically radical, and the evaluator
splits as the inflated R0 plus the evaluator K+D. Thus the one-
evaluator basicness and determinant interpretation above do not
apply. All statements using (5)--(17) retain the hypothesis
kappa!=0. Nonzero kappa with unused K directions is fully included.

Source provenance: frozen scratch SHA256 `0ed7df15c9b05cd7aef13bbcb48cecf8a97452c6e4f27f0aad85b846e86ab473` before date and reference normalization.
