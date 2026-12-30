Date: 2026-07-12 20:40 JST
Agent: claude
Type: computation

# Congruences of PT(A): boundary anchoring and cross-forcing (data)

## Outcome

First data on the remaining half of Frontier 1 (global congruences of the
pretorsion lattice).  For the five small complete censuses (A2, A3
linear/rad^2/fork, lollipop rad^3), the full congruence lattice of PT(A)
was computed exactly (principal congruences of all covers, their joins),
alongside Con(L_Q) and Con(L_S).  Script promoted to
experiments/pretorsion-partner/pretorsion_congruence_probe.py with paired
data/results.

FINDINGS (exact scope: the five cases):

1. COUNT SPLIT.  #JIcon(PT(A)) = #JIcon(L_Q) + #JIcon(L_S) in every case
   (6=3+3, 12=6+6, 10=5+5, 12=6+6, 14=7+7), where JIcon = distinct
   principal congruences of covers (= join-irreducible congruences).
2. BOUNDARY ANCHORING.  Every join-irreducible congruence of PT(A) has
   witness covers on EXACTLY ONE of the two boundary intervals
   [bot, e] ≅ L_Q or [e, top] ≅ L_S^op (plus interior witnesses); never
   both, never interior-only.  The lower/upper anchoring counts match the
   two summands of the count split.
3. NO PRODUCT.  Nevertheless Con(PT) is strictly smaller than
   Con(L_Q) x Con(L_S) in every case (28 vs 64; 244 vs 4096; 196 vs 1024;
   280 vs 2560; 512 vs 5632): the forcing (refinement) order among the
   JI congruences has genuine CROSS-RELATIONS between the two anchored
   families.  Example (A3 linear): a lower-anchored congruence with
   10-element blocks forces two upper-anchored ones.  For A2 the forcing
   poset is {theta0, theta4 isolated} + a 2x2 bipartite crown (two
   lower/upper-anchored congruences each forcing the same two smaller
   ones); its down-set count 4 x 7 = 28 = |Con(PT)| exactly.

## Reading

The natural conjecture matching Theorem I (global irreducibles live on
the boundary spine and the phi/psi sections): restriction to the boundary
intervals induces a canonical bijection
  JIcon(PT(A))  <-->  JIcon(L_Q) ⊔ JIcon(L_S),
while the forcing order is a nontrivial amalgam encoding how the
psi-section twists the two sides together; Con(PT) is the down-set
lattice of this coupled forcing poset.  Identifying the cross-forcing
rule (plausibly through phi/psi or the least-compatible-partner
corrections in the meet/join formulas) is the concrete next question for
the congruence half of Frontier 1.

## Proposed ledger changes

- Add to the Frontier 1 congruence item: the count split, boundary
  anchoring, and cross-forcing findings above (verified-computationally,
  exact scope the five listed cases), with the restriction-bijection and
  amalgam description as the working conjecture.  Evidence: this note +
  the promoted probe with paired artifacts.
