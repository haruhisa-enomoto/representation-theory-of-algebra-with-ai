Date: 2026-07-16T18:40:51+09:00
Agent: claude
Type: experiment+correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# D4 discriminator: void as designed; two hand errors machine-caught;
# new sharp question: are feasible first-missing kernels always bricks?

Machine run of the D4 discriminator (source orientation, 12 explicit
representations, intertwiner Homs).  THREE corrections to note
183756's design, all caught by the machine per the new rule:

1. Hom direction error: Hom(M_A, M_B) != 0 iff B <= A (not A <= B);
   consequently the minimal cover of S0 over E = {all M_A} is
   T_0 = M_1 + M_2 + M_3 (the minimal members), NOT P_0 = M_123.
2. Therefore my scripted "delta_A(K) = 3" was computed against
   K = S_1+S_2+S_3, which is NOT the cover kernel of this instance —
   the number does not test the gap identity.  (The actual cover
   kernel has dvec (2;1,1,1).)
3. Decisively: u(S_0) through that E is INFEASIBLE (entries -1 at the
   pair modules — the Boolean Mobius alternation).  Branch (a) of the
   dichotomy fires, so the instance lies OUTSIDE the gap identity's
   hypothesis (feasible trace).  The discriminator is void as
   designed.

Structural insight salvaged: to make S_0 first-missing with the
decomposable kernel S_1+S_2+S_3, E must contain all intermediate
quotients M_A — and exactly then feasibility fails.  Attempting to
force a decomposable kernel pushed the failure into branch (a): the
dichotomy defended itself.  In EVERY feasible-trace first-missing
instance observed so far (32 audited + this study), the kernel A is
an indecomposable brick.  NEW QUESTION (sharp, testable):

    Does feasibility of u(Q) at a first-missing Q = X/A force A to
    be a brick (hence gap = 1 = [A,A] - Ext^1(A,A) consistently)?

If YES (provable?), the gap-identity candidates COLLAPSE into one
statement on bricks and the discriminator question dissolves.  Next
units: (a) census kernel-brickness over bigger algebras (A4, D4 both
orientations, Nakayama rad^3) mechanically; (b) look for a proof that
infeasibility always accompanies non-brick kernels (the Mobius
alternation above suggests inclusion-exclusion forces negative
entries whenever the quotient fan below X is "thick").

## Proposed ledger changes

- Record the void discriminator + hand-error corrections; the
  brick-kernel question replaces the gap discriminator as the active
  target.
