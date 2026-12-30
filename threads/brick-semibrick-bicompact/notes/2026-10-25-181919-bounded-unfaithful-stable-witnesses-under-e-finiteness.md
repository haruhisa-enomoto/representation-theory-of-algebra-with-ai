# Bounded unfaithful stable witnesses under E-finiteness

Date: 2026-10-25T18:19:19+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The bounded-witness theorem in Claim 72 does not require the all-wide
approximation hypothesis. E-finiteness suffices. The new argument works
directly with the brick over its faithful quotient, without an intrinsic
projective generator of its extension category or ordinary rigidity.

Use finite right modules. The main theorem assumes an algebraically closed
field of arbitrary characteristic; the first two lemmas work over any field.
A stability weight is evaluated by the projective-module pairing, with
negative weight on nonzero proper submodules.

## 1. Minimum images with a prescribed annihilator

Let M be an A-module and J a two-sided ideal. Suppose a nonzero map
M -> tau M has image annihilated by J. Choose such a map with minimum
positive image dimension r, and denote its image by Q. Then:

    QJ=0,             M -->> Q,             Ext^1_A(M,Q)!=0.

The module Q is a stable brick. Every nonzero map M -> Q is epic,
every nonzero map Q -> tau M is monic, and the isomorphism classes of
all images attaining this restricted minimum form a semibrick.

For the proof, write M ->> Q -> tau M for the chosen factorization.
A nonzero noninvertible endomorphism of Q would produce a smaller
nonzero image, still annihilated by J. Thus Q is a brick. The same
composition argument proves the epi and mono assertions. For two
minimum images Q,Q', compose any nonzero Q -> Q' with the given
epimorphism from M and embedding into tau M. Its rank must be r, so
it is an isomorphism. This proves the semibrick assertion.

Take a minimal projective presentation P_1 -> P_0 -> M -> 0 and set

    sigma=[P_0]-[P_1],       ell=[A],
    theta_Q=(dim Q)sigma-sigma(Q)ell.

For a nonzero proper submodule L of Q, both L and Q/L are annihilated
by J. A nonzero map M -> L or Q/L -> tau M would therefore give a
smaller allowed image. Hence both Hom spaces vanish. The usual
presentation-weight formula gives

    sigma(L)=-dim Hom(L,tau M)<0,
    sigma(Q/L)=dim Hom(M,Q/L)>0.

Consequently

    theta_Q(L)=(dim Q/L)sigma(L)-(dim L)sigma(Q/L)<0,

whereas theta_Q(Q)=0. This proves stability. The argument only needs
the allowed image class to be closed under submodules and quotients;
extension closure is unnecessary.

Finally, the inclusion Q -> tau M has nonzero class modulo maps
factoring through injectives. A monomorphism into a module with no
injective summands cannot factor through an injective: extend the first
factor along the essential injective envelope of Q, obtaining a split
injective submodule of the target. Auslander--Reiten duality therefore
gives Ext^1(M,Q)!=0. This is the same costable argument used in
[Claim 44's bounded-witness proof](2026-09-28-182124-bounded-stable-quotients-detect-failure-of-tau-rigidity.md).

This is a restricted version of the minimum-image stability construction
of Mousavand--Paquette. It does not assert that Q attains the minimum
among maps whose images have arbitrary annihilators.

## 2. Faithfulness supplies a bounded image without ordinary rigidity

Put

    S=soc(A_A),       b_A=max_I dim(I/soc I),

where I ranges over indecomposable right injectives. If M is faithful
and pd_A M>1, including infinite projective dimension, there is a
stable brick quotient Q of M satisfying

    QS=0,       dim Q<=b_A,       Ext^1_A(M,Q)!=0.          (1)

Every nonzero M -> Q is epic. Dually, if M is faithful and id_A M>1,
there is a stable subbrick R with

    R soc(_A A)=0,       dim R<=max_P dim rad P,
    Ext^1_A(R,M)!=0,                                      (2)

and every nonzero R -> M is monic. Here P ranges over indecomposable
right projectives.

To prove (1), first recall the elementary presentation criterion

    pd_A M<=1  iff  Hom_A(DA,tau M)=0.                     (3)

It follows directly from tau M=D Tr M. If f:P_1 -> P_0 is a minimal
projective presentation map, dualizing its transpose presentation gives

    Hom_A(DA,tau M)
      = Hom_(A^op)(Tr M,A)
      = ker(P_1 -> P_0)

as vector spaces, using projective biduality for the last identification.
The kernel is zero exactly when pd M<=1.

By (3), choose a nonzero map v:I -> tau M from an indecomposable
injective. Faithfulness of M gives an epimorphism M^s -> DA: dualize
an embedding of the left regular module into a finite sum of copies
of the faithful left module DM. Composing with a projection DA -> I,
some component u:M -> I has vu nonzero.

Every map I -> tau M kills soc I. Otherwise it is monic, because soc I
is simple and essential, and would split an injective summand off tau M.
For I=D(Ae), the quotient I/soc I is D((rad A)e). It is annihilated
by S={a : a rad A=0}. Thus vu has nonzero image annihilated by S and
rank at most b_A. Apply Section 1 with J=S to obtain (1).
Duality proves (2), negating the transported stability weight.

The restricted minimum in Section 1 is useful here: arbitrary minimum
images need not inherit the socle annihilator from one bounded
injective-factor map. No such inheritance is assumed.

## 3. The theorem under E-finiteness

For every integer d>=1 there is an integer N_d, independent of the
algebraically closed field and its characteristic, such that the
following holds. Let dim_k A<=d and assume A is E-finite. Every brick
B with dim B>N_d has a proper stable quotient Q and a proper stable
submodule R such that

    dim R, dim Q <= d-1,
    Ext^1_A(B,Q)!=0,          Ext^1_A(R,B)!=0,             (4)
    Hom_A(Q,B)=Hom_A(B,R)=Hom_A(Q,R)=0.                   (5)

Every nonzero B -> Q is epic and every nonzero R -> B is monic.
Both witnesses are unfaithful A-modules. More precisely, with
C=A/ann_A B, they satisfy

    Q soc(C_C)=0,             R soc(_C C)=0.              (6)

For each fixed A all the witnesses can be selected from one finite
set of unfaithful stable bricks of dimension at most dim A-1.

Use the uniform Euler gap already proved in
[the earlier Claim 72 note](2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md#a-uniform-euler-gap-at-bounded-algebra-dimension):
there is epsilon_d>0 such that every E-finite algebra C of dimension
at most d and every module X with pd_C X<=1 satisfy

    dim End_C(X)-dim Ext^1_C(X,X)
        >= epsilon_d (dim X)^2.                          (7)

The dual bound holds for id_C X<=1. Its construction in that note
uses only E-finiteness, not the all-wide hypothesis. Choose N_d>d
with epsilon_d N_d^2>1.

E-finiteness descends to quotients: a fixed-weight stable family in a
quotient inflates to one in A. Thus C=A/ann B is E-finite. The brick
B is faithful over C. If pd_C B<=1, (7) would give

    epsilon_d (dim B)^2 <= 1-dim Ext^1_C(B,B) <= 1,

a contradiction. The dual argument gives id_C B>1 as well. Apply
Section 2 over C. An indecomposable C-injective has dimension at most
dim C and nonzero socle, so b_C<=dim C-1; the projective radical
bound is the same. This gives (4) and (6), with properness from
dim B>N_d>d.

Inflation preserves Hom spaces, submodules, and integral stability,
and injects Ext^1_C into Ext^1_A. The nonzero ideals soc(C_C) and
soc(_C C) prove unfaithfulness of Q and R over A; their inverse images
in A annihilate the respective modules. A map from a proper brick
quotient Q back to B would produce a nonzero invertible endomorphism
of B, which is impossible. Dually Hom(B,R)=0. Composing Q -> R with
R -> B gives the final vanishing in (5).

For completeness, E-finiteness gives finiteness of stable bricks in
each bounded dimension even when their weights vary. For a fixed
dimension vector v, the finitely many hyperplanes theta(w)=0 for
0<=w<=v divide the weight space into finitely many sign strata.
The set of theta-stable modules of vector v is constant on each
stratum. Choose one integral representative for each stratum that
meets the integral lattice. An infinite set of integral-weight stable
bricks of vector v would therefore contain an infinite subset stable
for one fixed weight, contrary to the stable-discreteness
characterization of E-finiteness. There are only finitely many vectors
of bounded total dimension. This proves the final finiteness assertion.

## 4. Consequence for finite-size uniqueness and its remaining gap

U(A) implies E-finiteness by the recorded E-infinite stable-family
theorem. Hence (4)--(6) apply directly in every rank under U(A).
There is no need first to prove U(A)=>P(A), where P(A) is all-wide
functorial finiteness, and no need to establish ordinary rigidity of B.

In a minimal counterexample over C, the finitely many unfaithful
bricks supplied by Claim 58 therefore include stable witnesses R,Q
for every sufficiently large brick. An infinite subfamily shares one
ordered pair, with R and Q distinct by (5). If there are u unfaithful
brick classes, at most u(u-1) ordered pairs can occur.

For a fixed pair these source bricks lie in

    {X : Hom(Q,X)=0=Hom(X,R)},

and admit R -> B -> Q with the two nonzero extension groups in (4).
This finite partition does not bound their dimensions. In particular,
Hom(R,Q) is not asserted to vanish, the two stability weights need not
agree, and the displayed Hom intersection is not asserted to be wide.
No descent to a smaller algebra or competing n-element semibrick has
been proved. The target remains open at unrestricted scope.

## Inputs and provenance

- The minimum-image stability calculation extends Mousavand--Paquette,
  *A Proof of the Second brick-Brauer-Thrall Conjecture for E-infinite
  algebras*, arXiv:2609.31417v1, local
  `source/ArxiV_Sept2026_1_.tex`, lines 310--355. The prescribed-annihilator
  version in Section 1 is the new constructing-agent deduction.
- The same paper's stable-discreteness characterization is recorded in
  [brick-conjectures:5](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).
- The transpose and Auslander--Reiten conventions are in Adachi--Iyama--Reiten,
  *tau-tilting theory*, arXiv:1210.1036v4, local `source/TAUTILTING5.tex`,
  lines 430--454. Section 2 supplies the presentation calculation for (3).
- The uniform Euler gap and its field-independent bounded-dimension
  version retain the proved/agent provenance of Claims 35--36 and the
  earlier Claim 72 note. They have not been independently reaudited.

## Canonical implications

Strengthen Claim 72 from all-wide approximation to E-finiteness, retaining
the uniform threshold and adding the unfaithful witnesses with their
socle annihilators. Update the arbitrary-rank route: the unresolved step
is control of bricks sharing one finite witness pair, without an
intermediate U=>P or ordinary-rigidity assumption. No computations, data
outputs, or manuscript edits are part of this checkpoint.
