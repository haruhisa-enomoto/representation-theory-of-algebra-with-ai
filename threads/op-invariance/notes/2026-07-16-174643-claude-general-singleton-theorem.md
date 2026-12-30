Date: 2026-07-16T17:46:43+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# THEOREM: the knitting converse holds for ALL singleton subsets

The top-socle collision of note 190312 needs neither projectivity nor
injectivity: it proves the criterion's exactness for every singleton,
over every representation-finite algebra (algebraically closed field).

## Theorem

For any indecomposable X:  E = {X} passes the pivot criterion
(det H_EE = +-1, gate 1, Schur H/H_EE >= 0)  IF AND ONLY IF  X is
simple, IF AND ONLY IF {X} is quotient-closed (equivalently
submodule-closed).  The same holds on the submodule side by the
mirror argument.

## Proof

(<=) Simples: add S is closed under quotients and submodules of sums;
the criterion's forward direction (proved, claims 92-93) gives the
gates.  (=>) Unimodularity on the 1x1 block gives End(X) = k.  Suppose
X nonsimple; let S_t = a top simple and S_s = a socle simple of X
(both exist, both are simple hence not equal to X, so both lie outside
E).  [S_s, X] >= 1 (socle inclusion), [X, S_t] >= 1 (top projection).
The Schur gate at the pair (S_s, S_t):

    [S_s, S_t] >= [S_s, X] . (End X = k)^{-1} . [X, S_t] >= 1,

so Hom(S_s, S_t) != 0 and S_s iso S_t =: S.  The composite

    theta : X ->> top X ->> S iso S c--> soc X c--> X

is then a nonzero endomorphism which is not an isomorphism (it kills
rad X and X != S), so dim End(X) >= 2 — contradicting End(X) = k.
Hence X is simple.  QED

Consequences:
1. Singleton Lemma A' (note 190312) and singleton Lemma B (the mouth
   Schur block of note 152144) are both special cases: the D6 mouth
   witnesses' singleton failure IS this theorem.
2. The knitting converse — the campaign's gate A — is now fully
   settled on the |E| = 1 stratum for every representation-finite
   algebra: the first unconditional, algebra-independent stratum.
3. The proof shape (locate two boundary simples whose Hom must
   connect through E, collide with unimodularity of End) is the
   candidate engine for the mixed-E induction: in mod A/[E_0] the
   same collision should apply to the image of X, provided the
   localized Schur matrix is the Hom matrix of the quotient category
   (the claim-94 identification) — route: induct via localization,
   PROVIDED nested unimodularity can be arranged (pivot order
   matters: choose E_0 = E minus a gate-critical element).

## Proposed ledger changes

- Record the singleton exactness THEOREM at proved/agent; Lemma B
  singleton case closed; mixed-E localization induction is the
  remaining reach of gate A's E-layer program.
