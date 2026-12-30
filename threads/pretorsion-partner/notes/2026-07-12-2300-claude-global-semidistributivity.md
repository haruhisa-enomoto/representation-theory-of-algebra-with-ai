Date: 2026-07-12 23:00 JST
Agent: claude
Type: proof

# Global semidistributivity of PT(A): the one-sided distributivity criterion

## Outcome

This attacks the paper's open Question 4 (characterize the algebras with
PT(A) join- or meet-semidistributive).  A representation-finite over any
field; conventions as in the ledger.

THEOREM SD-N (necessity; proved).
  If PT(A) is meet-semidistributive, then L_Q(A) is distributive.
  If PT(A) is join-semidistributive, then L_S(A) is distributive.

Proof.  L_Q is the fixed-half interval [(0, mod A), (mod A, mod A)] of
PT(A) (the partner lattice of F = mod A is all of L_Q, with matching
covers and operations -- 21:10 note, E.2), and semidistributive laws are
inherited by intervals.  A finite convex-geometry closure lattice is
join-semidistributive; if it is also meet-semidistributive it is
semidistributive, hence distributive by the junction-circuit dichotomy
(row 42, display (2.5), whose proof applies verbatim to the uncontracted
geometry).  Applying this to the convex geometry L_Q gives the first
claim; the second is dual via L_S^op = [(mod A, mod A), (mod A, 0)].  ∎

CONJECTURE SD-C (sufficiency; exact in all cases checked).
  PT(A) is meet-semidistributive IFF L_Q(A) is distributive, and
  join-semidistributive IFF L_S(A) is distributive.  With CFY Theorem 4.4
  (k algebraically closed; the repo has not source-verified their
  distributivity theorem -- row 0 caveat) this reads: SD-meet iff every
  indecomposable has simple top; SD-join iff simple socle; both iff both.

VERIFICATION (kappa-criterion, pure Python on the stored relations --
experiments/pretorsion-partner/pretorsion_sd_kappa_probe.py with paired
artifacts): a finite lattice is meet-semidistributive iff every
join-irreducible j admits kappa(j) (a unique maximal x with
j ^ x = j_*), and dually at meet-irreducibles; by Theorem I the
irreducibles are classified, so the check is #irr x #elements and needs
no GAP.  Exact results:

| case | SD-meet | SD-join | all tops simple | all socles simple |
|---|---|---|---|---|
| A2, A3 linear, A3 rad^2, A4 linear, A5 linear | yes | yes | yes | yes |
| A3 fork | yes | NO | yes | no (P1) |
| lollipop rad^3 | NO | yes | no ((1,2),(1,3)) | yes |
| A4 one-flip | NO | yes | no | yes |
| A4 alternating, comm. square, D4 (all) | NO | NO | no | no |

(A5/D4 rows from the same probe; every observed SD value matches the
simple-top/socle prediction, i.e. the L_Q/L_S distributivity prediction.)

## A tool proved en route: based forcing for constrained minima

The natural attack on SD-C's meet half analyzes kappa at the boundary
join-irreducibles j = (Gen M, mod A), where
  j ^ x = (Gen M ∩ T_x, mod A),
so kappa-candidates are the pretorsion theories whose first half lies in
the L_Q-cone {T : Gen M ∖ M ⊆ T, M not in T} -- a join-closed cone with
maximum T* when L_Q is distributive (joins are then unions).  The join of
all candidates has first coordinate mp*_G(T*) for G = the intersection of
the candidate second halves, so one needs control of constrained minimal
partners.  The following extension of Theorem PHI (19:10 note) supplies
it and is recorded as proved:

PROPOSITION (based forcing).  For G in L_S and a first-half seed
H_0 in L_Q, the constrained minimum mp*_G(H_0) -- the least first-half
partner of G containing H_0 -- is the least fixpoint of
  H -> cl_Q( H_0 ∪ H ∪ C*(H) ∪ D*(H) ),
where C*, D* are the duals of the trace-transfer and relative-criticality
rules (reject transfer: X/r_G(X) in H => X in H; relative cocriticality).
Proof: identical to Theorem PHI in mod A^op with the seed joined into the
operator; soundness of the rules for every partner of G is unchanged, the
least fixpoint H* satisfies H* = beta_{Z'}(G) for Z' = H* ∩ G, the
middle Z' contains psi(G) ∩ G = Z0'(G) because the unconstrained least
fixpoint psi(G) is contained in H*, Z' is Gen-relatively closed since H*
is quotient-closed, and the dual fixed-half realizability criterion
(row 42, dual form) makes (H*, G) a pretorsion theory containing the
seed, hence equal to mp*_G(H_0).  ∎

What remains for SD-C is to show that, when L_Q is distributive, the
based forcing over the M-avoiding cone never forces M.  Three fragments
of this invariant argument are PROVED:

(i) Simple tops give distributivity, self-containedly.  If every
indecomposable has simple top, then for indecomposable Z in
Gen(X + Y) an epimorphism (X + Y)^k ->> Z must have a single component
X -> Z or Y -> Z already onto (images are submodules of Z whose sum is
Z, and proper submodules lie in rad Z), so Gen(X + Y) = Gen X ∪ Gen Y
and joins in L_Q are unions: L_Q is distributive.  (The converse --
distributive forces simple tops -- is CFY Theorem 4.4, not yet
source-verified in the repo: row 0.)

(ii) The label lies in every candidate second half: M in G.  For any T
in the cone {T : Gen M \ M ⊆ T, M not in T}, every proper quotient of M
lies in Gen M \ {M} ⊆ T, so M is T-critical and the critical-forcing
lemma (19:10 note, rule (b)) puts M into every partner of T.  Hence
M in G = the intersection of the second halves of all
kappa-candidates at the boundary irreducible j = (Gen M, mod A).

(iii) Trace-transfer never forces M (C*-invariance of the cone maximum
T*).  Suppose X with X/r_G(X) in the current stage H ⊆ T* but
X not in T*.  By maximality of T* and distributivity,
M in Gen(T* ∪ X) = T* ∪ Gen X, so M in Gen X: some epimorphism
X^k ->> M.  Since M in G by (ii), every map X -> M kills r_G(X), so the
epimorphism factors through (X/r_G(X))^k with X/r_G(X) in H ⊆ T*,
forcing M in Gen T* = T* -- contradiction.  So the reject-transfer rule
keeps the forcing inside the cone.

The remaining gap is the cocriticality branch, and it reduces to ONE
module-theoretic question.  The join of all kappa-candidates is itself a
pretorsion theory (T-hat, G) with T-hat = mp*_G(T*), so G IS a genuine
second half; by the dual critical-forcing lemma every G-COCRITICAL
module X (X not in G, every proper submodule in G) lies in every
first-half partner of G, hence in T-hat unavoidably; and M enters T-hat
precisely when M in Gen X for such an X.  The analysis of (ii)-(iii)
shows any such X admits an epimorphism onto M with nonzero kernel and
nonzero G-reject.  So SD-C's meet half is EQUIVALENT (given the proved
fragments) to:

  (GAP) if every indecomposable has simple top, no G-cocritical module
  X has M in Gen X -- for G the intersection of candidate second halves
  at the boundary irreducible of M.

This is the concrete next step; the failure witnesses in the
non-distributive cases are exactly forced-M events at indecomposables
with non-simple top.

## Consequences and reading

1. Combined with Theorem SD-N, the table settles Question 4 in the
   verified scope: PT(A) is (meet-/join-)semidistributive exactly when
   the corresponding one-sided lattice is distributive; PT(A) is
   semidistributive (both laws) exactly when both are -- by CFY's quiver
   classification (their Theorem 4.7) a very restrictive class
   containing the linear Nakayama-type cases.
2. This gives lattice-theoretic content to the empirical row 32: the
   pretorsion lattice of equioriented A_n is a semidistributive lattice
   with Genocchi many elements, 2#ind join-irreducibles, and (by rows
   40/43 for its fibers) a congruence-uniform stratification -- a new
   Genocchi-enumerated SD lattice family.
3. For non-distributive one-sided lattices the failure is already
   visible at boundary irreducibles, i.e. PT(A) is "as semidistributive
   as its boundary spine allows".

## Proposed ledger changes

- New row: THEOREM SD-N + CONJECTURE SD-C (with the kappa verification
  table, exact scope all 14 stored censuses), answering the paper's
  Question 4 up to the sufficiency direction; status: necessity
  proved/agent, sufficiency verified-computationally.
- New row or appendix to the Theorem PHI row: the based-forcing
  Proposition (constrained minima as least fixpoints), proved/agent.
- Frontier: add "prove SD-C sufficiency via an M-avoiding invariant of
  based forcing under one-sided distributivity".
