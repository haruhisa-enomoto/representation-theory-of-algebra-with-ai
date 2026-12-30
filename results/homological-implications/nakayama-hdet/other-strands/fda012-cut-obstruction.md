# The existing twisted-periodic example has no nonnegative arrow cut

Date: 2026-09-28. Constructing author: /root/fresh_candidates.
Scope: one proposed construction toward FDA23-012; no conjecture resolution.
No independent audit of the existing periodicity proof was performed.

The recorded target is FD Atlas Conjecture4.43, FDA23-012: a finite-global-
dimension twisted fractionally Calabi--Yau algebra should be fractionally
Calabi--Yau. Its CDIM trivial-extension characterization suggests looking
for a suitable degree-zero cut of an existing twisted-periodic algebra.

Take the already established 36-dimensional algebra Lambda(q) of
periodicity-conjecture-proof:7 as an input, without rechecking that claim.
Its displayed arrows are a,A:1→2, b,B:2→3, c,C:3→1, and two of its
defining relations are

    ab = q^(-1) AbCaB,
    AB = q aBcAb.

If these arrows are homogeneous for any grading in an abelian group,
the first relation forces deg(A)+deg(B)+deg(C)=0 and the second forces
deg(a)+deg(b)+deg(c)=0. In particular any nonnegative integer arrow
grading has all six degrees zero. Thus the displayed presentation admits
no nontrivial nonnegative arrow grading and no standard degree-one
admissible cut. In any abelian covering constructed from these homogeneous
arrow labels, both displayed oriented triangles have total degree zero,
so they still close upstairs.

The existing input algebra is also nonsymmetric, whereas an ordinary
trivial extension is symmetric. These are obstructions to the suggested
direct transfer, not proofs that no other graded model or more elaborate
construction can work. There is no constructed finite-global-dimension
counterexample to FDA23-012 here.

Other selection boundaries encountered in this pass:

- FDA23-002 belongs to the active large-indecomposable-modules program.
- Marczinzik--Owens' local-commutative cluster-tilting conjecture and the
  Böhmler--Marczinzik uniform Ext-window frontier belong to the explicitly
  parked boehmler-marczinzik-counterexample-campaign.
- Hernandez--Walton--Yadav's non-counital Frobenius conjecture and Miller's
  solvable-subgroup detection conjecture are already in the settled index.
- Orlov's finite-dimensional-DG phantom conjecture is already refuted in
  the settled index.
- Klapproth2111.03311 proves the primitive-idempotent Ingalls--Paquette
  statement in its semiperfect setting; that scope is not a fresh target.
