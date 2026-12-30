# Framing after the natural-map audit

Note (2026-10-07): historical handoff snapshot; claim numbers are pre-2026-10-07 (see the [claim-catalog curation note](notes/2026-10-07-080521-claim-catalog-curation.md)).

Updated: 2026-09-13T18:56:25+09:00
Agent: /root

Universal Boundedness is parked after the owner's pivot to the
[Tachikawa I proof campaign](../tachikawa-i-proof/LEDGER.md).
This is a preserved handoff, not a live construction assignment.
The last Boundedness audit made progress by proving that the matched-data route
cannot produce self-orthogonal lifts. The numerical data are correct;
their proposed cancellation maps are impossible.

## Closed current construction

Claim 115 now contains the first-Ext gate for any triangular algebra:
if Q_j is the image of V_j→Hom_H(L,M_j), then

    dim Ext¹_Γ(U_i,U_j)
      ≥ dim Ext¹_C(V_i,V_j)−dim Ext¹_C(V_i,Q_j).

The six wild framing modules have dimensions 37 and 6+δ_ij in
these two terms when Q_j=R_j. Every such lift therefore has
self-Ext¹ dimension at least 30. Constructing the previously proposed
N, its Ext¹ tails, or new off-diagonal maps cannot repair this.

The [audit note](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)
also proves a broader exclusion. For a global-dimension-two old
corner, equal-class nonzero individually self-orthogonal modules that
are pairwise Hom-orthogonal admit at most two mutually self-orthogonal
lifts over a hereditary framing algebra with at most two simples.
The framing modules may have different classes. Equal framing classes
force at most one lift for any hereditary framing rank.

The old constant-off-diagonal-column obstruction remains valid in
its evidence note, but the canonical claim now records the stronger
natural-map constraints used for research allocation.

## Evidence retained

Claim 116's GF(7) old modules have Hom, Ext¹ and Ext² matrices
I,0,J−I. Its explicit C-modules Z_j and projective maps P_2→P_0
have the checked profiles and parameter ratios recorded there.
These are valid module constructions, not evidence of a realizable
self-orthogonal triangular lift. The result JSON now has a separate
proved/agent realization-exclusion field; its computed matrices and
original computation date are unchanged.

The proposed component ansatz L_1=P_2⊕S_1, L_0=P_0⊕N is no longer
a live target. Its exploratory socle-quotient calculations were not
promoted because the new arbitrary-bimodule gate already excludes
the intended output.

## Next construction requirements

Before a new framing search, require the quotient-induced maps

    Ext¹_C(V_i,V_j)→Ext¹_C(V_i,Q_j)

to be injective. This is a map condition, not just a favorable
dimension count. Prescribing Q_j=V_j automatically passes it but,
with Hom-orthogonal old restrictions, leaves no cross-Hom in the
final lifts and invokes the ordinary finite-pd Euler rank bound.

For the current type of old restriction, changing only the sizes of
the framing modules over a two-simple hereditary algebra is excluded.
Possible changes still in scope are genuinely nonhereditary framing,
hereditary framing of rank at least three with unequal module classes,
or old restrictions outside the Hom-orthogonal equal-class setup.
None is claimed to supply a witness.

A scratch test added one reverse arrow b to the three-arrow framing
and relations bx=by=bz=0. The inflated V_i,R_i still have first-Ext
dimensions 37 and 7, so this simple inflation does not escape the
gate. That diagnostic is not a durable new mathematical claim.

## Process state

No jobs are running. All earlier exec handles, including 36210 and
74949, are closed. The old cycle search was interrupted before its
length-ten decision and must not be reported as UNSAT. The two fixed
wild-framing verification programs completed successfully; their
outputs certify their stated modules and dimensions only.
