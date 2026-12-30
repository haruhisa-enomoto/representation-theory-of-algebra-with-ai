# Wakamatsu Ext antisymmetry and the implication-map pivot

Date: 2026-09-17T12:45:20+09:00
Agent: /root
Status: proved/agent for the equivalences; the other attacked arrows remain open
Scope: finite modules over Artin algebras over each fixed commutative artinian base; no independent audit

## The additional equivalence

For Wakamatsu tilting right A-modules define T >= U by
Ext_A^i(T,U)=0 for every i>0. Work with additive closures, or equivalently
with isomorphism classes of basic modules. Consider the following assertions:

- Antisymmetry: T >= U >= T implies add(T)=add(U).
- No proper Wakamatsu enlargement: if T and U are Wakamatsu tilting and
  add(T) is contained in add(U), then their additive closures are equal.

Universally over Artin algebras over any fixed commutative artinian base R,

    ARC <=> MSOC <=> Ext antisymmetry
                 <=> no proper Wakamatsu enlargement.                 (1)

This is a formal consequence of the full transfer in claim 177, not a
second algebra-changing construction or a resolution of these conjectures.

Proof. Universal ARC implies universal MSOC by claim 177. If T >= U >= T,
then T direct_sum U is self-orthogonal. MSOC applied to each of T and U
therefore gives equality of their additive closures. Antisymmetry implies
the no-enlargement assertion: if add(T) is contained in add(U), the
self-orthogonality of U supplies both mixed Ext vanishings.

Finally, suppose the no-enlargement assertion holds for A, and let M be
an ARC test module, so Ext_A^{>0}(M,A direct_sum M)=0. Both A and
A direct_sum M are Wakamatsu tilting. For the latter, self-orthogonality
holds and the identity sequence 0 -> A -> A -> 0 is a proper
add(A direct_sum M)-coresolution of A. The no-enlargement assertion makes
M projective. This proves ARC(A), and closes the universal cycle.

The last three implications are algebra-by-algebra implications. The
ARC-to-MSOC step is universal and uses the four-corner host; (1) does
not assert fixed-algebra ARC(A) => Ext antisymmetry for all Wakamatsu
modules over A.

In particular, Ext antisymmetry belongs to the already established
universal TC2--ARC--GNC--AGC--NC--MSOC--weakMSOC class. It therefore
follows from PIC, WTC, SNC, and the self-orthogonal tau-tilting conjecture
at the previously recorded scopes of those arrows. These are transitive
consequences, not new comparisons among those stronger conjectures.

Antisymmetry must not be called a partial-order theorem. Transitivity of
this Ext relation fails even for representation-finite algebras.

## Source comparison

Enomoto, *Maximal self-orthogonal modules and a new generalization of
tilting modules*, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2),
local source/arxiv-source.tex lines 770--814, defines this relation,
proves antisymmetry in the representation-finite case, explains its
dependence on maximal self-orthogonality, and distinguishes it from
Wakamatsu's stronger relation involving proper resolutions. The warning
about transitivity is at lines 780--790. The implication argument above
is direct; no publication-novelty claim is made.

## The other branch tested

The owner pivoted away from the Wakamatsu converse and authorized seeking
other universal implications. The strongest remaining candidate examined
here was SNC => unrestricted self-orthogonal tau-tilting. The existing
annihilator-layer obstruction is preserved in the
[transpose and layer note](2026-09-16-193937-snc-wakamatsu-transpose-obstruction.md).

A different attempted transport uses a minimal two-term projective
presentation P of a self-orthogonal tau-tilting module T. Put
B=End_{K^b(proj A)}(P) and Gamma=End_A(T). The map on zeroth cohomology
gives a surjection B -> Gamma. The module T lies in the silting heart,
and under its equivalence with mod-B its image is Gamma. Thus degree-one
self-Ext vanishing transports. The required all-positive-degree ordinary
Ext comparison was not established.

The dg formulation does not by itself close this gap. For
E=tau_{<=0} End_A^bullet(P), there is a derived equivalence using E,
whereas the ordinary algebra in this proposal is H^0(E)=B. Its negative
cohomology H^{-1}(E)=Hom(P,P[-1]) need not vanish for a silting complex.
An equivalence of hearts, or the dg derived equivalence, cannot simply
be substituted for an all-degree Ext comparison over B. Nor was a
square-zero assertion for ker(B -> Gamma) proved. Both would require
additional arguments before invoking the known square-annihilator
SNC transfer. This is an unfinished route, not a nonexistence theorem
for silting transports.

The primary sources checked were:

- Buan--Zhou, *A silting theorem*,
  [arXiv:1503.06129v2](https://arxiv.org/abs/1503.06129v2), local
  source/arxiv-source.tex lines 375--396 for the heart equivalence,
  472--489 for the comparison with H^0(P).
- Xie--Yang--Zhang, *A differential graded approach to the silting
  theorem*, [arXiv:2109.05657v2](https://arxiv.org/abs/2109.05657v2),
  local source/arxiv-source.tex lines 700--708 for the projection to
  H^0 and its induction/restriction functors. This supplies a realization
  functor, not an unqualified derived equivalence with H^0(E).

The additional rank and completion scan found no further valid universal
arrow. In particular the already refuted unrestricted full-rank and
faithful self-orthogonality assertions must not be reintroduced as live
sources or targets. No new implication SNC=>S-tau, WTC=>SNC,
WTC=>S-tau, C=>PIC, or (C and GSC)=>WTC is established here.

## Canonical implications

Extend claim 177 by the formal equivalences (1), and update the ledger
to the owner's broader implication-search direction. Keep the stronger
open arrows unchanged. No manuscript, computation, or data output is
part of this checkpoint.
