# Universal SNC and Wakamatsu implication attack: transpose obstruction

Date: 2026-09-16T19:39:37+09:00
Agent: /root
Status: proved/agent for the calculations below; the three target implications remain open
Scope: finite modules over Artin algebras; no independent audit

## Target and outcome

The owner authorized attacking universal SNC=>S-tau, WTC=>SNC, and
WTC=>S-tau. Here SNC includes degree-zero vanishing, S-tau is the
self-orthogonal tau-tilting conjecture, and WTC retains finite projective
dimension. No one of these three implications was established.

The useful outcome is an explicit accounting of what the transpose route
does and does not supply. It replaces an infinite-projective-dimension
SNC witness by a projective-dimension-one module, but does not supply
self-orthogonality or a Wakamatsu coresolution. A canonical Hom-exactness
defect can be identified with the endomorphism module of the original
witness. These are elementary calculations, not a claim of publication
novelty or a new named universal arrow.

## Transpose calculation

Let M be a nonzero finite left A-module satisfying

    Ext_A^i(M,A)=0 for every i>=0.

Choose a minimal projective resolution

    ... -> P2 -> P1 -> P0 -> M -> 0,

and put X*=Hom_A(X,A) on left modules. Dualizing gives an exact
sequence of right modules

    0 -> P0* -> P1* -> P2* -> P3* -> ... .                 (1)

Set

    N_j=coker(P_j* -> P_(j+1)*)   (j>=0),
    N=N_0=Tr_A M.

For every j>=0,

    pd_(A^op) N_j=j+1,
    Ext_(A^op)^(j+1)(N_j,A)=M.                            (2)

Indeed, the initial segment of (1) is a projective resolution of N_j
of length j+1. Dualizing that finite resolution identifies its last
cokernel with coker(P1->P0)=M, proving both assertions. In particular N
has projective dimension exactly one. The usual transpose criterion
also makes N infinitely torsionfree: Tr_(A^op) N is M, up to projective
summands, and its positive Ext into A vanishes. This is the familiar
SNC reduction in Huang's Proposition 5.19, not a new reduction.

There are natural isomorphisms of modules over the commutative artinian
base

    Ext_(A^op)^1(N,N) = N tensor_A M,                     (3)
    Tor_1^A(N,M) = End_A(M).                              (4)

To prove (3), apply Hom_(A^op)(-,N) to
0->P0*->P1*->N->0. For a finite projective left module P, evaluation
identifies Hom_(A^op)(P*,N) with N tensor_A P. Its last cokernel is
therefore N tensor_A M. For (4), tensor the same projective resolution
with M, using P* tensor_A M=Hom_A(P,M). The resulting kernel is

    ker[Hom_A(P0,M)->Hom_A(P1,M)] = Hom_A(M,M).

Consequently N is self-orthogonal if and only if N tensor_A M=0.
Under Artin duality this is equivalent to Hom_A(M,tau_A M)=0, since
tau_A M=D Tr_A M=D N. Thus the extra self-orthogonality needed even
to begin a Wakamatsu argument is precisely tau-rigidity of the SNC
witness M; it does not follow from its vanishing into A by this argument.

More generally, for j>=1 the same finite projective resolution gives

    Ext_(A^op)^i(N_j,N)=0                  (1<=i<j),
    Ext_(A^op)^j(N_j,N)=End_A(M),
    Ext_(A^op)^(j+1)(N_j,N)=N tensor_A M.                 (5)

In degrees 1 through j the Hom complex computes
Tor_(j+1-i)^A(N,M). Now use pd_(A^op) N=1 and (4).
The top degree is ordinary tensor, as in (3).

In particular the first sequence in the canonical projective
coresolution of N is

    0 -> N -> P2* -> N_1 -> 0.

Its Hom_(A^op)(-,N)-exactness defect is

    coker[Hom_(A^op)(P2*,N)->End_(A^op)(N)]
      = Ext_(A^op)^1(N_1,N)
      = End_A(M) != 0.                                   (6)

Thus this coresolution cannot be declared Hom(-,N)-exact. Nonvanishing
also follows from the elementary observation that lifting id_N through
a projective would split the embedding and make N projective; (6)
identifies the entire defect. This is a projective coresolution of N,
not the add(N)-coresolution of A demanded by WTC. The calculation
does not rule out some different Wakamatsu construction or prove N
cannot be Wakamatsu tilting.

## Why the existing triangular transfer does not invoke WTC

The smaller construction in the
[Artin-base transfer](2026-09-16-185647-artin-base-strong-nakayama-tau-tilting-transfer.md)
has

    pd_B S2 = pd_A M+2,
    U=P0 direct_sum P2 direct_sum S2.

A nonzero SNC witness M has infinite projective dimension: a finite
minimal projective resolution of length d has nonzero last dual
cokernel Ext_A^d(M,A), including Hom when d=0. Therefore pd_B U is
infinite. Moreover its nonzero annihilator excludes the embedding of
the regular module into add(U) required for Wakamatsu tilting. Passing
to the faithful quotient makes U classical 1-tilting and removes the
annihilator carrying the original obstruction.

This construction proves S-tau=>SNC, but it cannot simply be reused
to prove WTC=>SNC. The transpose calculation explains the missing
conditions in a natural attempted finite-pd replacement.

## The unrestricted reverse remains a layer problem

For a hypothetical S-tau counterexample T, put I=Ann_A T and R=A/I.
Existing results give complete vanishing RHom_A(I,R)=0 and, for
R-modules X, RHom_A(X,R)=RHom_R(X,R). If I^2=0, this immediately
makes I a nonzero SNC witness over R.

Already for I^3=0, writing Q=I/I^2 and J=I^2, the sequence
0->J->I->Q->0 instead gives

    Ext_R^n(J,R) = Ext_R^(n+1)(Q,R)  (n>=0).              (7)

Degree zero and the known Hom vanishing imply Ext_R^1(Q,R)=0.
If both nonzero layers satisfy SNC, their first nonvanishing degrees
are allowed to be finite and one apart; (7) supplies no contradiction.
In particular all-degree vanishing of the whole annihilator cannot
be replaced by all-degree vanishing of a layer without a further
argument. This is an obstruction to this descent proof, not a
counterexample to universal SNC=>S-tau.

The attempted split-extension and two-term-silting changes of algebra
did not furnish a finite ordinary module with the required all-degree
vanishing over a new algebra. Their unproved compatibility steps are
not used here. A further attack needs either a genuine annihilator
descent/transport theorem or a different finite-pd Wakamatsu witness.

## Sources and validation

The local catalog and primary TeX sources were checked before web
discovery. Huang, *Homological Dimensions Relative to Preresolving
Subcategories*,
[arXiv:1502.02354v1](https://arxiv.org/abs/1502.02354v1), Proposition
5.19 (local source/arxiv-source.tex, lines 2056-2095), gives the
equivalence between SNC and projectivity of infinitely torsionfree
modules of projective dimension at most one on the opposite side.
Equations (2)-(6) were checked directly using the displayed resolutions;
no independence or novelty certification is attached to them.

The annihilator inputs and their scope are in
[self-orthogonal-tau-tilting claim 1 and the layer note](../../self-orthogonal-tau-tilting/notes/2026-07-21-085314-annihilator-graded-layers.md).
No computation, manuscript edit, or new mathematical thread was made.

## Canonical implications

Keep all three target arrows open. Link this exact obstruction from
the active implication ledger to prevent a repeat of the transpose
argument with missing self-orthogonality or Hom exactness. No new
claim-catalog entry or universal implication is warranted.
