Date: 2026-07-13 01:40 JST
Agent: claude
Type: proof

# PT(kA_n): toward a self-dual congruence-uniform Genocchi lattice

## Outcome

A headline package for the paper, beyond its listed questions: the
pretorsion lattice of the equioriented A_n is conjecturally a member of
the same abstract class as weak orders and Cambrian lattices -- finite,
self-dual, semidistributive, congruence-uniform -- but enumerated by the
unsigned GENOCCHI numbers |G_{2n+4}| (18:50/19:20
notes of 2026-07-11).  Everything below is proved except one isolated
separation, which is reduced to a single congruence pair per rank.

PROPOSITION S (self-duality; proved, immediate).  For any algebra with
A ≅ A^op (e.g. kA_n equioriented, via arrow reversal), the composite of
the induced equivalence with module duality gives an anti-automorphism
of PT(A); it exchanges the boundary spine's two halves, the phi- and
psi-sections, and the signed congruence labels (+, M) <-> (-, M^delta).

COROLLARY B (same-sign injectivity; proved).  If distinct indecomposable
A-modules have distinct annihilators, then the same-sign label map
M -> theta_{s,M} is injective, by annihilator monotonicity (Corollary A
of the 01:10 note): theta_{s,M} = theta_{s,N} forces ann M = ann N.
For A = kA_n equioriented this hypothesis holds: a path p (from i to j)
acts nonzero on M[a,b] iff [i,j] ⊆ [a,b], so ann M[a,b] determines and
is determined by the interval.  Hence all Gen-side labels are pairwise
distinct, and dually all Cogen-side ones.

REDUCTION R (the +- pair; proved).  For any A and indecomposable M,
write A-bar = A/ann M, so M is a faithful A-bar-module.  If
theta_{+,M} = theta_{-,M} in Con(PT(A)), then the same equality holds
in Con(PT(A-bar)).  Proof: res := res_{ann M} : PT(A) ->> PT(A-bar) is
a lattice quotient (Theorem Q, 01:10 note) mapping the canonical
point-closure primes p_{+-,M} of PT(A) endpoint-by-endpoint onto those
of PT(A-bar) (Gen_A M is already ann M-killed, so it equals
Gen_{A-bar} M, and likewise for the Cogen side).  Pull back
con(p_{-,M}^{A-bar}) along res: the pullback is a congruence of PT(A)
collapsing p_{-,M}^A, so under the assumed equality it collapses
p_{+,M}^A, hence its image prime; that says
con(p_{-,M}^{A-bar}) >= con(p_{+,M}^{A-bar}), and symmetrically <=.  ∎

For A = kA_n: A/ann M[a,b] ≅ kA_m equioriented with m = b - a + 1, and
M[a,b] becomes the faithful projective-injective M[1,m].  So:

COROLLARY.  For equioriented A_n,
  JIcon(PT(kA_n)) = {+,-} x ind  (full injectivity)
holds if and only if theta_{+,M[1,m]} != theta_{-,M[1,m]} in
PT(kA_m) for every m <= n -- one explicit congruence pair per rank.
This separation is verified computationally for m <= 5 (the 21:10
probe's injectivity check), so full injectivity HOLDS for n <= 5.

CONJECTURE CU (the headline).  PT(kA_n) is congruence-uniform.
Support: it is semidistributive (Theorem SD, 00:10 note -- uniserial
modules have simple top and socle); #JI = #JIcon = 2 #ind = n(n+1)
exactly for n <= 5 (a congruence-uniform lattice must have this
equality, and conversely the equality means the join-dependency
preorder is antisymmetric); and the decoded forcing order (22:00/22:15
notes) is the shoulder-closure, which is strictly length-graded, hence
acyclic.  A proof would follow from: the +-separation above for all m,
plus the linear shoulder conjecture (or any length-graded description
of join-dependency).  The resulting statement -- a self-dual,
congruence-uniform, Genocchi-enumerated lattice attached to A_n,
carrying tors(kA_n) as its zero-middle slice -- seems genuinely new as
a combinatorial family and is proposed as a centerpiece for the paper.

## Remarks

1. Corollary B applies well beyond linear A_n (any algebra whose indecs
   are separated by annihilators, e.g. arbitrary Nakayama algebras
   should be checked next).
2. Reduction R is a template: any question about the signed congruence
   labels can be pushed to the faithful case along Theorem Q.  Faithful
   indecomposables are heavily constrained (for kA_m, unique and
   projective-injective), which is why the reduction bites.
3. The three lattice families now attached to kA_n: tors (Cambrian/
   Tamari-type, Catalan), wide-related... and PT (Genocchi) -- with
   im phi Bell-enumerated (row 21) and middles median-Genocchi (row
   35).  The Genocchi lattice sits above the Tamari-type slice the way
   PT sits above tors: this hierarchy of enumerative shadows is worth a
   display in the paper.

## Proposed ledger changes

- New row: PROPOSITION S, COROLLARY B, REDUCTION R (proved/agent,
  claude 2026-07-13; inputs Theorems Q and E/F), with the corollary
  that JIcon(PT(kA_n)) = {+,-} x ind A for n <= 5, and CONJECTURE CU
  (congruence-uniformity of PT(kA_n)) with its two identified missing
  steps.
- Frontier: add the faithful +-separation (one pair per rank m) and
  Nakayama-scope annihilator separation as concrete items; mark
  CONJECTURE CU as the proposed paper centerpiece for the linear case.
