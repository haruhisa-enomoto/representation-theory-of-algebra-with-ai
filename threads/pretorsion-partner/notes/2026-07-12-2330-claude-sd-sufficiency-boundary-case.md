Date: 2026-07-12 23:30 JST
Agent: claude
Type: proof

# SD sufficiency at boundary irreducibles (Question 4, half of the converse)

## Outcome

Addendum to the 23:00 note (Theorem SD-N / Conjecture SD-C).  The
following completes the kappa-existence proof at the FIRST family of
join-irreducibles of PT(A) (Theorem I: boundary + psi-section).

THEOREM SD-B.  Suppose every indecomposable A-module has simple top.
Then for every indecomposable M, the join-irreducible j = (Gen M, mod A)
of PT(A) admits kappa: the set of x with j ^ x = j_* has a maximum.
(Dually with socles at the upper-boundary meet-irreducibles.)

Since every meet-semidistributivity failure observed in the fourteen
censuses occurs at a boundary irreducible, SD-B covers the empirically
active case; what remains of SD-C's converse is kappa at the psi-section
irreducibles (see the last section).

## Proof

Simple tops give: joins in L_Q are unions (23:00 note, fragment (i)); in
particular, for any indecomposable N, the class
  Omega_N := the largest quotient-closed class not containing N
exists.  Fix M and write j = (Gen M, mod A).  As computed in the 23:00
note, j ^ x = (Gen M ∩ T_x, mod A), so
  S_j = { (T,F) in PT(A) : Gen M \ M ⊆ T, M not in T }.
The T-cone is {T : Gen M \ M ⊆ T ⊆ Omega_M} -- note Gen M \ M ⊆ Omega_M
automatically, so the cone maximum is T* = Omega_M.

Let x-hat = (T-hat, G) be the join of S_j in PT(A), so
G = the intersection of all second halves = ⋂_{T in cone} phi(T)
(partners of a fixed T intersect to phi(T)), and T-hat = mp*_G(T*), the
least first-half partner of G containing T* (rows 39 + the based-forcing
Proposition of the 23:00 note).  SD-holds-at-j iff x-hat in S_j iff
M not in T-hat.

We show T-hat ⊆ Omega_M by proving Omega_M is invariant under the based
forcing operator computing mp*_G(T*): seed T* = Omega_M itself; cl_Q
preserves Omega_M by maximality; and the two forcing rules:

(1) M lies in G.  For every cone member T, every proper quotient of M
lies in Gen M \ {M} ⊆ T while M does not lie in T, so M is T-critical
and the critical-forcing lemma (19:10 note) puts M in every partner of
T; hence M in G.

(2) Reject transfer preserves Omega_M.  Suppose X/r_G(X) lies in the
current stage H ⊆ Omega_M but X not in Omega_M.  Maximality and
joins-are-unions give M in Gen(Omega_M ∪ X) = Omega_M ∪ Gen X, so
M in Gen X: some epimorphism X^k ->> M.  By (1) every map X -> M kills
r_G(X), so the epimorphism factors through (X/r_G(X))^k, giving
M in Gen H ⊆ Omega_M -- contradiction.

(3) Relative cocriticality preserves Omega_M.  Let X not in G satisfy:
every submodule N with t_H(X) ⊆ N < X lies in G (H ⊆ Omega_M the
current stage), and suppose X not in Omega_M.  Choose T0 in the cone
with X not in phi(T0) (possible since G is the intersection of the
phi(T)).  If t_{T0}(X) = X then X in T0, so M in Gen X ⊆ T0,
contradicting M not in T0.  So t0 := t_{T0}(X) is a proper submodule.
Also t_{Omega_M}(X) is proper (equality would put X in Omega_M), and
  t_H(X) + t0 ⊆ t_{Omega_M}(X) < X
because H and T0 both lie inside Omega_M.  Hence N := t_H(X) + t0 is an
admissible submodule, so N lies in G; G is submodule-closed, so t0 in G.
Then t0 in G ∩ T0 ⊆ phi(T0) ∩ T0 = Z0(T0), and the alpha-formula
phi(T0) = {Y : t_{T0}(Y) in Z0(T0)} puts X in phi(T0) -- contradiction.

So no forcing rule ever leaves Omega_M: T-hat = mp*_G(T*) ⊆ Omega_M,
hence M not in T-hat and kappa(j) = x-hat exists.  ∎

Remark.  Step (3) contains the answer to the (GAP) question of the
23:00 note: a G-cocritical module X (all proper submodules in G) with
M in Gen X cannot exist -- take H = 0 in the argument; the
simple-top hypothesis enters only through Omega_M and step (2).

## What remains for SD-C (converse)

kappa-existence at the psi-section irreducibles j = (psi(F0), F0), F0 a
copoint of L_S.  There S_j = {x >= j_* : F0 v F_x ⊆ G1, F_x not ⊆ F0}
with j_* = (psi(F0), G1), G1 the unique cover of F0 in the partner
lattice; the join x-hat automatically satisfies all conditions except
possibly F0 v G-hat != F0, and the natural approach is to show that the
cover label M1 (the middle indecomposable of j_* lost along j_* <* j,
Theorem C) lies in the middle of every candidate x.  Not completed in
this session; no census failure occurs at this type, consistent with
the conjecture.

## Proposed ledger changes

- Append to the SD-N/SD-C row: THEOREM SD-B (kappa at all boundary
  irreducibles under simple tops; dual form under simple socles),
  proved/agent; SD-C's converse now open only at psi-section
  irreducibles, with the M1-membership reduction recorded.
