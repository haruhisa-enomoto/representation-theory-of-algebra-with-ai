Date: 2026-07-16T18:52:35+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# TOGGLE THEOREM: the Q-side failure polynomial factors as (1+q)B_0(q)

Consolidated round (owner directive: deep work, checkpoint only real
progress).  Machine-first: the (STAR) identity was recast as the
factorization B(q) = (1+q)A(q) (B = Q-packages of the peeled quiver
failing C1^C2, A = S-packages failing C1); censuses on all six sinks
showed |B| = 2|A| exactly, a UNIQUE grade-shifting free involution on
B, and its toggle vertex = the SIMPLE PROJECTIVE.  Dissection showed:
Q-packages are toggle-closed (0 broken of 168+168+168+18+14+4), the
conjunction C1^C2 is toggle-invariant (168/168 etc.) while C1, C2
individually flip in compensating pairs.  Both facts are now PROVED.

## Theorem 1 (unit-column toggle on packages)

Let omega be a vertex whose mesh-matrix column is the unit vector
(equivalently H e_omega = e_omega; module meaning: a simple projective
— an epi onto it splits, so its H-column is unit).  Then for every E
not containing omega:

    E passes the Q-package gates  <=>  E u {omega} does.

Proof.  Order E' = (E, omega): H_{E'E'} = [[H_EE, 0],[r, 1]] with
r = H[omega, E], since H[e, omega] = 0 for e != omega.  Hence
det H_{E'E'} = det H_EE; the inverse is [[H_EE^{-1}, 0],
[-r H_EE^{-1}, 1]]; the E'-trace of any W is (u_E(W), delta_omega(W))
— the new coordinate is E's Schur value at (omega, W), nonneg by E's
Schur gate; and for V, W outside E u {omega} the E'-Schur complement
equals E's (H[V, omega] = 0 kills all new through-omega terms).  The
converse direction reads the same identities backwards, using
u_E(omega) = 0 and Schur_E(V, omega) = 0.  QED

## Theorem 2 (toggle invariance of the peeling conditions)

For a final sink z and omega as above (omega != z), on Q-packages:

    C1(F) ^ C2(E, F)  <=>  C1(F minus omega) ^ C2(E u omega, F minus omega).

Proof.  In K_FF, omega's column is unit, so with s = K[omega, F'],
F' = F minus omega, and v' = -K_{F'F'}^{-1}K_{F',z}: the C1-vector of
F is (rho, v') with rho = -K[omega, z] - s v'; so C1(F) = C1(F') ^
(rho >= 0).  The omega-row of C2(E u omega, F') is exactly rho, and
for e in E the C2-rows of the two sides differ only by the term
K[e, omega] rho = 0 (unit column).  The conjunction is invariant;
rho migrates between C1 and C2 — exactly the compensating individual
flips seen in the data.  QED

## Corollaries

1. B(q) = (1 + q) B_0(q), B_0 = the omega-free part: the free
   involution E <-> E u {omega} on the failure locus.
2. (STAR), hence the PEELING LEMMA, hence (with the verified
   recursion) gate B's directed case, is now EQUIVALENT to
   (T-b):  gradewise  #B_0(k) = #A(k)
   — verified on all six sinks; d(0) = 0 holds automatically, and
   (STAR) <=> d = B_0 - A alternates <=> d = 0.
3. omega exists on every relevant quiver: a directed algebra's quiver
   has a sink, hence a simple projective; final AR sinks z are
   injective-type endpoints, disjoint from omega in all test cases
   (verified) — coincidence only in a simple projective-injective
   block, which is the induction's base case.
4. For gate A: Theorem 1 says simple-projective vertices are free
   Boolean factors of the package lattice — L_Q gate-passing sets =
   (sets over the rest) x 2^{simple projectives}, matching
   quotient-closure (adding a simple projective to a quotient-closed
   set keeps it closed).

Honest remainders: (T-b) is open (the genuinely reciprocal step);
A3_lin shows an EXTRA empirical toggle (vertex P_1, non-unit column)
— an unexplained additional symmetry, noted; periodic (tube) sectors
of gate B untouched by peeling.

## Proposed ledger changes

- Record Theorems 1-2 + factorization at proved/agent; gate B
  directed case = (T-b) alone.
