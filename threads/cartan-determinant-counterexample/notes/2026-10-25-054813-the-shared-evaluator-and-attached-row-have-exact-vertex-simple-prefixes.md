# The second evaluator and attached-row vertex simples

Date: 2026-10-25T05:48:13+09:00
Agent: /root/field_reductions
Coauthor provenance: `/root/graded_realization` supplied the full V'
cover and its graph kernel as a new constructing input; the exact
maps are recorded in Section 2. The parent assigned the two vertex
simples treated here. Status: `proved/agent`; not independently
audited or owner-checked. This note gives their actual minimal
projective prefixes, not a whole-algebra global-dimension verdict.

Use the D=R source, basic generator, and conventions in
`2026-10-25-054813-a-projective-common-domain-retains-the-negative-unit-and-resolves-the-first-radical.md`, pre-normalization SHA256
`46193170cc5cbff26415b086481eefbff7002d958f98db9346e51eb29cc8faf9`.
In particular

    G=P0+P1+P2+Z+S2+E1+E2'+A,
    H=Hom_B(G,-),       Lambda=End_B(G),
    E1=B_b+D,          E2'=V'+D,       D=R.

Write P_L=H(L) for a retained object L and s_L for its vertex simple.
The inflated P_i are ordinary R-projectives, not asserted to be
B-projective. Their representables P_(P_i) are Lambda-projective
because they are retained in G.

## 1. The actual radical at E2'

The only active cross operator between the two evaluators is

    tau:E2' -> E1.

There is no active incoming operator E1->E2'. Every map from an
inflated object into E2' lands in its annihilator V'. A radical
endomorphism of E2' also lands in V', by its proved split local
scalar-operator description. Thus the inclusion V'->E2' induces
the exact identification

    H(V')=rad P_(E2').                                  (1)

This assertion uses the direction of tau. It is not the independent-
channel annihilator lemma applied without its hypotheses.

## 2. A full minimal approximation of V'

Set e=1-f. Recall that V' has coefficient row J(eT), vertex-one
vector b', terminal B'=b'a_R', omega,theta,s0, and products

    b'J=xJ,       omega J=eJ,
    b'c_R=J_2(e)+theta,
    b'd_R=J_2(ey)+s0.

Its terminal socle is J_2(eT)+k theta+k s0. Define

    Q_V=P1_b'+P2_omega+S2_theta+S2_s,
    pi_V:Q_V -> V',                                    (2)

by the indicated heads and the two simple inclusions.

Let

    C_cd=J1+k c_R+k d_R=J_rest+A

be the familiar submodule of rad P1, with coefficient actions
c_R J=fJ and d_R J=hJ. Define the actual R-map

    g_e:C_cd -> X=rad P2,
    J(t) -> J(xt),       c_R -> e_2,       d_R -> (ey)_2.

Its image lies in eX=J_rest. R-linearity uses xf=xh=0. Let
alpha_c,alpha_d:C_cd->S2 select the displayed c_R,d_R coefficients.
Then the kernel of (2) is literally C_cd+fX, with graph inclusion

    (v,eta) |->
      (v,-g_e(v)+eta,-alpha_c(v),-alpha_d(v)).           (3)

Indeed the b',B',omega coordinates force the P1 component into
C_cd and the P2 component into X. The remaining coefficient
equation is e xi=-g_e(v), so xi=-g_e(v)+eta with eta in fX.
The theta,s0 equations give the last two components of (3).
Conversely these formulas visibly give zero under pi_V. They are
R-linear and mutually inverse to the kernel coordinates.

For the current dimensions, dim Q_V=37+33+2=72 and dim V'=29,
while dim C_cd+dim fX=35+8=43, consistently with the literal graph.
The graph, rather than this dimension check, proves exactness.

Here is fullness for the entire current G.

* Ordinary P_i maps lift because (2) is an ordinary epimorphism.
  The Z coefficient-socle chain lifts through P2_omega; every S2
  map lifts through the same P2 coefficient row or the two simple
  summands.
* Every A->V' map kills the row and has only terminal socle
  images, so the same lifts apply.
* Maps R0->V' are coefficient-valued: a_R maps into eT and b_R
  maps into k zeta. They lift through P2_omega with the same
  coefficient vectors.
* A map T'->V' has scalar operator zero. It sends b' to a
  coefficient v in eT with vy=0, theta to vx, and omega to an
  arbitrary socle vector. Its coefficient part lifts through
  P2_omega; its theta,s0-valued omega components lift through
  S2_theta+S2_s.
* The second-domain contributions D->V' lift (2) by ordinary
  projectivity of D.

The last three points account for every E1 and E2' source map,
since maps from an evaluator to an inflated target factor through
its first quotient plus D. Thus H(pi_V) is surjective.

The approximation is right minimal. The b' and omega heads require
the P1 and P2 summands. A socle map from either ordinary projective
has coefficient-row image in V', so it cannot reach theta or s0.
The two simple summands have independent images modulo those
projective-source socle images. Equivalently the induced diagonal
residues in End_R(Q_V)/rad are one nonzero P1 coefficient, one
nonzero P2 coefficient, and an injective two-dimensional S2 block.
No summand can be removed. Since all objects in Q_V are inflated,
the same right minimality holds in the B-module category.

Combining (1)--(3) gives the minimal projective prefix

    0 -> H(J_rest+A+fX)
      -> P_(P1)+P_(P2)+P_(S2)^2
      -> P_(E2') -> s_(E2') -> 0.                       (4)

In particular every radical endomorphism of E2' factors through
the other retained vertices in Q_V. The E2' vertex has no Gabriel
loop. Formula (4) retains fX as an actual unresolved row input;
no annihilator replacement of fX is made here.

## 3. The full radical approximation into A

The ordinary projective cover of A is

    Q_A=P0_f+P2_c+P2_d,
    pi_A:Q_A -> A,
    e0 -> f_0,       e2_c -> c_A,       e2_d -> d_A.     (5)

We claim that (5) is the radical right add(G) approximation into
the retained object A. This means that its H-image is rad P_A,
not that H(pi_A) is surjective onto P_A.

The P_i source maps lift (5) by ordinary projectivity. Hom(Z,A)=0.
Every S2->A map has image in the coefficient socle fT at vertex
two and lifts through P2_c. A radical endomorphism of A kills the
row and sends c_A,d_A arbitrarily into that coefficient socle;
it likewise lifts through P2_c. The scalar identity of A does
not lift, since A is not ordinary projective.

The first-quotient evaluator maps also lift. A map R0->A sends
a_R to any coefficient in fT and b_R to zero. Use the same
coefficient map R0->P2, followed by the c_A-head cover. A map
T'->A kills the coefficient row and is of the form

    b' -> J_f,1(v),       v in fT and vy=0,
    theta -> J_f,2(vx),
    omega -> J_f,2(w),    w in fT,

with B' determined by a_R'. The same formulas into the coefficient
part of P2 give a lift through P2_c. Here fT intersect ker R_y is
the one-dimensional space k(f-c-h); no map with a directed c_A or
d_A head has been omitted. Finally every second-domain map D->A
lifts (5) because D is projective.

These cases exhaust all radical source maps into A. Thus

    im H(pi_A)=rad P_A.                                 (6)

Since (5) is an ordinary projective cover, it is right minimal
as an R-map. Endomorphisms of its inflated source are the same
over B, so it remains right minimal for (6).

## 4. The literal kernel at A

Let nu_f:R0->fX denote the coefficient map

    a_R -> f_1,       a_Ra_R' -> f_2,       a_Rd_R -> (fy)_2,

with b_R,b_Ra_R',a_Rc_R and the coefficient ideal sent to zero.
The exact kernel of (5) is R0+J_rest+X, embedded by

    (r,w,eta) |-> (r,-nu_f(r)+w-h eta,eta).             (7)

Indeed the P0 head and the two P2 heads must vanish in the kernel,
so r is in R0 and the latter coordinates are in X. Its coefficient
equation is

    nu_f(r)+f xi+h eta=0.

Since fh=h, the change xi'=xi+h eta converts this into
f xi'=-nu_f(r). Its general solution is
xi'=-nu_f(r)+w, w in (1-f)X=J_rest. This gives exactly (7),
with the displayed inverse by coordinate projection. All maps
are R-linear, and every module in (7) is inflated.

Together with (6), this yields the minimal projective prefix

    0 -> H(R0+X+J_rest)
      -> P_(P0)+P_(P2)^2 -> P_A -> s_A -> 0.            (8)

Every radical endomorphism of A already factors through P2_c,
so A also has no Gabriel loop. The active tau map has been used
only where it is actually present; no conclusion about incoming
maps at an inflated P_i is inferred from its ordinary radical.

## 5. Exact remaining projective-dimension inputs

The earlier projective-domain prefix proves pd H(R0)=1. Hence,
with the usual convention that a maximum containing infinity is
infinite, (4) and (8) give

    pd s_(E2')=2+max(pd H(J_rest),pd H(fX),0),
    pd s_A=2+max(1,pd H(X),pd H(J_rest)).                (9)

The represented kernels are nonzero, and the prefixes are minimal,
so these are equalities. In particular pd s_A is at least 3.
The coefficient-row approximations needed to determine the remaining
terms in (9) belong to the parallel fX/J_e/B01 construction. This
note supplies the two exact vertex dependencies and stops there.

## Canonical implications

The [nonsplit row return](2026-10-25-054813-retained-inflated-domains-have-an-infinite-nonsplit-row-return.md) proves infinite global dimension
for every nonzero common domain in add(R+Z+S2+A), including D=R.
The exact constructions above remain valid; none proves finite global
dimension for the whole algebra.
