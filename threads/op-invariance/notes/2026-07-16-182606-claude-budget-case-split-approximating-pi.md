Date: 2026-07-16T18:26:06+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Budget endgame case split: does pi approximate?

Refining the budget program after the principal-trace theorem
(182441).  For a first-missing Q = X/A, split on whether the defining
epi pi: X ->> Q is itself a right add-E-approximation:

CASE 1 (pi approximates, right-minimally): then T_0 = X, K = A, the
cover form and the first-missing form coincide, u(Q) = e_X, and the
principal-trace theorem PROVES branch (b) whenever A is rigid.
Verified as exactly what happens on the A3 Schur-branch witnesses
(e.g. E = {[1,1],[1,3]}: T_0 = [1,3], K = A = [3,3], delta_A(K) = 1 >
0 = stable term — tau A undefined, A projective).  Sub-case open:
A non-rigid (then the bound weakens by dim Ext^1(A,A) =
dim Hombar(A, tau A); need the stable self-pairing controlled — the
campaign's non-rigidity/orbit identities are the tool).

CASE 2 (pi does not approximate): some phi: X' -> Q (X' in E) does
not factor through pi.  Then u(Q) != e_X in general and the cover
T_0 strictly enlarges the X-part.  BUT this case has its own
leverage: phi lifts against the cover g (g approximates), and the
X-component of g contains pi-like maps... the failure of pi to
approximate means the composite (X', Q)-space exceeds
(X', X) -> (X, Q)-composites — i.e. Q receives E-maps NOT routed
through X, which increases the through-E ladder term
H_{A,E}H_EE^{-1}H_{E,Q} without increasing [A,Q] (the routes avoid
A's neighborhood).  Conjecture: case 2 always fires branch (b)
through this surplus; the A3/Nakayama data is consistent (all
branch-(b) witnesses there are case 1 with equality, all case-2-like
configurations fire branch (a) instead).

Next window: permanent experiment computing actual minimal
E-approximations on the A3/Nakayama censuses (interval maps explicit)
to (1) verify the case split empirically, (2) census the case-2
surplus, (3) test the general inequality delta_A(K) > Hombar(K, tau A)
on every instance.  Then the non-rigid-A subcase via orbit identities.

## Proposed ledger changes

- Record the case split; case 1 + rigid A is proved; case 2 surplus
  conjecture and non-rigid-A subcase are the two remaining budget
  fronts.
