Date: 2026-07-13 00:10 JST
Agent: claude
Type: proof

# The semidistributivity theorem for PT(A) (Question 4 closed)

## Outcome

This completes the 23:00/23:30 notes.  A representation-finite over any
field.

PROPOSITION K (unconditional).  kappa exists at every psi-section
join-irreducible of PT(A).

THEOREM SD.  PT(A) is meet-semidistributive if and only if every
indecomposable A-module has simple top, if and only if L_Q(A) is
distributive.  Dually, PT(A) is join-semidistributive iff every
indecomposable has simple socle iff L_S(A) is distributive; and PT(A) is
semidistributive iff both hold.

Proof of the theorem from the proposition.  A finite lattice is
meet-semidistributive iff kappa exists at every join-irreducible.  By
Theorem I the join-irreducibles of PT(A) are the boundary elements
(Gen M, mod A) and the psi-section elements; Proposition K handles the
latter unconditionally, and Theorem SD-B (23:30 note) handles the former
under simple tops.  Simple tops imply L_Q distributive (23:00 note,
fragment (i), elementary), and conversely meet-semidistributivity forces
L_Q distributive (Theorem SD-N), which forces simple tops by
Campanini-Fedele-Yildirim Theorem 4.4 (literature leg; k algebraically
closed there, and their distributivity theorem is not yet
source-verified in the repo -- row 0 caveat.  Without that leg the
self-contained statement is: simple tops => SD-meet => L_Q
distributive).  The join half is module duality.  ∎

## Proof of Proposition K

Let j = (psi(F0), F0) be a psi-section join-irreducible (F0 a copoint of
L_S), with unique lower cover j_* = (psi(F0), G1), G1 the unique upper
cover of F0 in the partner lattice P_{psi(F0)} (cover fan, 19:00 note).
Write Z = psi(F0) ∩ F0 and Z1 = psi(F0) ∩ G1; by the cover-label theorem
(21:10 note, C.3) ind Z1 = ind Z ⊔ {M1} for a single indecomposable M1,
and M1 not in F0 (else M1 in Z).

Step 1: the kappa-candidate set.  For x = (T,F) in PT(A),
j ^ x = (psi(F0) ∩ T, mp_{psi(F0) ∩ T}(F0 v F)).  Hence j ^ x = j_*
forces psi(F0) ⊆ T, and then the second coordinate is the least partner
of psi(F0) containing W := F0 v F.  If F ⊆ F0 this is F0 ≠ G1; if
W ⊋ F0 then any partner containing W contains some cover of F0 in
P_{psi(F0)}, i.e. contains G1, so the least one is G1 exactly when
W ⊆ G1, equivalently F ⊆ G1.  Therefore
  S_j = { (T,F) in PT(A) : psi(F0) ⊆ T,  F ⊆ G1,  F not ⊆ F0 }.

Step 2: the label lies in every candidate.  Let (T,F) in S_j and choose
an indecomposable N in F outside F0; then N in G1.  The reconstruction
G1 = alpha_{Z1}(psi(F0)) gives t_{psi(F0)}(N) in Z1.  If every
indecomposable summand of this trace lay in Z, then N would lie in
alpha_Z(psi(F0)) = F0 -- contradiction.  So M1 is a summand of
t_{psi(F0)}(N), a submodule of N.  Since F is submodule-closed and
summand-closed, M1 in F.

Step 3: the join stays in the set.  Let x-hat = (T-hat, G-hat) be the
join of S_j in PT(A) (row 39), so G-hat = the intersection of the
candidate second halves and T-hat ⊇ psi(F0).  By Step 2, M1 in G-hat,
and M1 not in F0, so G-hat is not contained in F0; also G-hat ⊆ G1.
Hence x-hat in S_j, and kappa(j) = x-hat.  ∎

## Remarks

1. Proposition K needs no hypothesis on A beyond representation-finite:
   psi-section irreducibles NEVER obstruct meet-semidistributivity.
   This matches the fourteen-census kappa data exactly: every observed
   failure witness has second coordinate mod A, i.e. is a boundary
   irreducible.
2. The proof is another appearance of the cover-label calculus: the
   middle indecomposable of the unique lower cover acts as a "tracer"
   that every candidate must carry.  Compare the escape/pinch arguments
   of the relative brick label theorem (20:10 note) -- the same
   one-indecomposable rigidity drives both.
3. With Theorem SD, the paper's Question 4 is answered: the class of
   algebras with semidistributive pretorsion lattice = simple tops and
   simple socles for all indecomposables (by CFY's quiver classification
   a very restrictive class; it contains the equioriented A_n, whose
   PT is thus a semidistributive lattice with Genocchi many elements).

## Proposed ledger changes

- Upgrade the SD-N/SD-C/SD-B rows to THEOREM SD: the meet-half converse
  is proved (Proposition K + SD-B); Question 4 of the paper is resolved
  modulo only the CFY 4.4 literature leg (row 0 caveat).  Status:
  proved/agent (claude 2026-07-13; conditional on row 1 through the
  cited rows).
- Frontier: SD-C is closed; remove it, keep the CFY 4.4 source-check as
  the only literature debt of the package.
