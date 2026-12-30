Date: 2026-07-16T17:48:25+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Mixed-E program: the top-simple absorption target

Scoping the extension of the singleton theorem (note 191648) to
|E| >= 2, with A2 sanity data.

## Where the singleton collision legitimately dies

For E = {P_1, S_1} over A2 (genuinely quotient-closed, P_1 nonsimple):
the collision pair of P_1 is (soc, top) = (S_2, S_1), and S_1 lies IN
E — the Schur gate ranges over E-complement pairs only, so no
constraint fires.  Verified numerically: H_EE = [[1,0],[1,1]], det 1,
gates pass, exactly as they must.  For E = {P_1} alone the collision
fires as a SCHUR failure ([S_2,S_1] = 0 < 1) — note End(P_1) = k
there, so on non-self-injective algebras the collision's second
branch (End >= 2) is replaced by outright Schur failure.  The
singleton theorem's proof covers both branches uniformly.

## The absorption formulation

Quotient-closure forces: every top simple of every E-member lies in E
(X ->> S_t is an epi onto an indecomposable).  Iterating tops of
kernels/radical layers, closure is equivalent to a chain of such
absorptions.  So the mixed-E knitting converse factors into:

    ABSORPTION LEMMA (target): if E passes the gates and X in E has a
    top simple S not in E, then a Schur/gate violation exists.

The singleton case is the instance E = {X} (there S notin E is
automatic for nonsimple X).  Obstacles identified for |E| >= 2:
(i) the Schur correction runs through H_EE^{-1} with mixed signs — the
collision pair must be chosen so the correction telescopes (candidate:
pass to mod A/[E_0], E_0 = E minus the gate-critical member, via the
claim-94 Schur identification, and re-run the singleton collision on
the image of X — needs nested unimodularity, i.e. a pivot ORDER on E);
(ii) theta: X ->> S iso S_s c--> X now factors through an outside
module, so it contradicts nothing by itself — the contradiction must
come from S's fake trace u(S) >= 0 combined with [X,S] >= 1 pushing a
negative entry into gate 1 (in A2/{P_1}: u(S_1) through {P_1} is
[P_1,S_1]/1 = 1, and delta_{S_1}(S_2)-type entries went negative).

Next concrete step (fresh window): compute, in 2-3 small false-E
examples with |E| = 2, WHICH gate entry breaks and express it as a
function of the absorption failure; then formulate the telescoping
collision.

## Proposed ledger changes

- Record the absorption formulation as gate A's mixed-E target; A2
  boundary data as above.
