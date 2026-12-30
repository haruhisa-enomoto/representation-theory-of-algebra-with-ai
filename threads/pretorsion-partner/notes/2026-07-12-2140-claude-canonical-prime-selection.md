Date: 2026-07-12 21:40 JST
Agent: claude
Type: proof

# Canonical prime selection: cover congruences of PT(A) see their label

## Outcome

This proves the selection statement left open in Remark 1 of the 21:10
note, completing all but one step of the signed-brick description of
Con(PT(A)).  A representation-finite (the statement is about covers and
uses the anti-exchange property of the quotient/submodule geometries;
conventions as in the ledger).

For M in ind A let Gen M denote the point closure in L_Q, with unique
L_Q-lower cover (Gen M) \ {M} (convex geometry), and define the CANONICAL
BOUNDARY PRIMES of PT(A):
  p_{+,M} : ((Gen M) \ {M}, mod A)  <*  (Gen M, mod A)
on the lower boundary, and dually p_{-,M} on the upper boundary via
Cogen M.  Write theta_{+,M} = con(p_{+,M}), theta_{-,M} = con(p_{-,M}).

THEOREM F (selection).  Every cover of PT(A) with signed middle label
(+, M) (Theorem C of the 21:10 note) has principal congruence exactly
theta_{+,M}; dually every (-, M)-cover has congruence theta_{-,M}.
Consequently
  JIcon(PT(A)) = { theta_{+,M} : M in ind A } ∪ { theta_{-,M} : M in ind A },
every join-irreducible congruence of PT(A) carries a canonical
point-closure witness, and #JIcon(PT(A)) <= 2 #ind A.  The only remaining
step toward JIcon(PT) <-> {+,-} x ind A is injectivity (pairwise
distinctness of the 2#ind theta's), which the 20:40/21:10 probe verifies
exactly in the five stored small censuses.

## Lemma 1 (admissible transposition)

Let x = (T,F) <* y = (T',F) be a fixed-F cover and U in L_Q with
U ⊆ T' and U ⊄ T.  Put w = (U, mod A).  Then
  x ∧ w = (T ∩ U, mod A)   and   x ∨ w = y,
and hence con(x,y) = con((T ∩ U, mod A), (U, mod A)).

Proof.  w <= y since U ⊆ T' and mod A ⊇ F.  The meet formula (rows
25/39) gives x ∧ w = (T ∩ U, mp_{T∩U}(F v mod A)) = (T ∩ U, mod A).
The join formula gives x ∨ w = (mp*_F(T v_{L_Q} U), F).  Now
T v U ⊆ T' (both lie in the quotient-closed T'), and T v U ⊄ T,
so the least partner of F containing T v U lies strictly between T
(excluded) and T' (a partner containing T v U); since T <* T' in the
partner lattice P_F, it equals T'.  So x ∨ w = y.

For the congruence identity: if theta collapses (x ∧ w, w) then
x = x v (x ∧ w) ≡ x v w = y; if theta collapses (x, y) then
x ∧ w ≡ y ∧ w = w.  So the two principal congruences coincide.  ∎

## Lemma 2 (descent: the label's generation cone lies below)

Let x = (T,F) <* y = (T',F) have middle label M, i.e.
ind(T' ∩ F) = ind(T ∩ F) ∪ {M}.  Then (Gen M) \ {M} ⊆ T.

Proof.  Let W in Gen M be indecomposable, W not iso to M; then
W in T'.  Write Z = T ∩ F and Z' = T' ∩ F for the two middles and
r = r_F.  By the fixed-F reconstruction (row 42, dual form),
T' = {X : X/r(X) in Z'}, and T = {X : X/r(X) in Z}.  The reject
quotient W-bar = W/r(W) lies in Z', so its indecomposable summands lie
in ind Z ∪ {M}.  If M were a summand of W-bar, then M in Gen W; with
W in Gen M this gives Gen W = Gen M, i.e. two distinct points of the
quotient convex geometry each in the closure of the other -- forbidden
by anti-exchange at the closed set 0.  So all summands of W-bar lie in
Z, W-bar in Z, and W in T.  ∎

## Proof of Theorem F

Let x <* y be a (+, M)-cover, notation as above.  M in T' ∩ F and
M not in T (else M would lie in the old middle), so U := Gen M
satisfies U ⊆ T' and U ⊄ T: admissible.  By Lemma 2,
T ∩ Gen M = (Gen M) \ {M}.  Lemma 1 then gives
  con(x, y) = con( ((Gen M)\{M}, mod A), (Gen M, mod A) ) = theta_{+,M}.
The (-, M) case is Theorem F in mod A^op under the duality
PT(A)^op ≅ PT(A^op), which sends fixed-T covers to fixed-F covers and
Cogen-point closures to Gen-point closures.

Since every join-irreducible congruence of a finite lattice is the
principal congruence of some cover (prime-interval congruences are
join-prime; 21:10 note, proof E.2), the displayed description of
JIcon(PT(A)) follows.  ∎

## Remarks

1. Theorem F strengthens the 21:10 note's Theorem E chain in two ways:
   the boundary prime is no longer merely "some" prime selected by
   join-primeness but the canonical point-closure prime of the cover's
   own label, and the same-label identification no longer needs the
   Theorem D perspectivity mechanism (though D retains intrinsic
   interest for L_Q, L_S).
2. The proof of Lemma 2 is another instance of the reconstruction +
   anti-exchange interplay that proved claim (*) in the 20:10 note; the
   quotient geometry's anti-exchange axiom is doing the module-theoretic
   work of "brick-like minimality" at the level of Gen-cones.
3. What remains for Con(PT(A)): (i) injectivity of
   (sign, M) -> theta_{sign,M} (exact in the five censuses); (ii) the
   cross-forcing order on the signed labels, of which Con(PT) is the
   down-set lattice.  Note the forcing data of the 20:40 note now reads
   as relations theta_{+,M} >= theta_{-,N} etc. between signed
   indecomposables -- a finite combinatorial object attached to A that
   deserves a name and a module-theoretic description.

## Proposed ledger changes

- Append to the proposed Theorem C/D/E row (21:10 note): THEOREM F
  (canonical prime selection), proved/agent (claude 2026-07-12), making
  the signed-label determination of cover congruences a theorem;
  JIcon(PT) consists of the point-closure congruences theta_{+-,M};
  only injectivity remains open (verified in the five censuses).
- Frontier 1 (congruence half): reduce to (i) injectivity and (ii) the
  module-theoretic description of the forcing order on signed
  indecomposables.
