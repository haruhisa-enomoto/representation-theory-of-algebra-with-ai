Date: 2026-07-16T20:09:32+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The E-orthogonality lemma in the functor category over Gamma_E

Structural home found for the new target (200649).  Set Gamma_E :=
End_A(sum of E-members) — a "partial Auslander algebra"; then
H_EE = its Cartan matrix, F_W := Hom_A(-, W)|_{add E} its modules.

## Proved translations (each a direct check)

1. The minimal right add-E-approximation of W is the PROJECTIVE COVER
   of F_W in mod Gamma_E, and Omega F_W = F_{ker rho}.  Hence the
   E-ORTHOGONALITY LEMMA <=> "F_W is a projective Gamma_E-module for
   every W" <=> "Hom_A(sum E, W) is projective over Gamma_E".
2. u(W) = Cartan-inverse image of [F_W]: gate 1 = nonnegativity of
   the Cartan-division of every F_W; unimodularity = unimodular
   Cartan matrix of Gamma_E.
3. For W notin E nonprojective, Hom(X', -) is exact on the AR
   sequence of W (X' never iso W), giving SHORT EXACT SEQUENCES

       0 -> F_{tau W} -> F_{Mid} -> F_W -> 0

   of Gamma_E-modules: the family {F_M} is mesh-exact over Gamma_E
   (the functor-level u-mesh recursion).
4. For genuinely CLOSED E: F_W = F_{t_E(W)} with t_E(W) in add E, so
   F_W is projective TRIVIALLY (trace identification) — the lemma is
   the exact numerical shadow of closure.  For E = ind A: Gamma_E =
   the Auslander algebra and every F_W is projective (classical).
   k[x]/x^2, E = {P}: F_S = simple non-projective and the Cartan
   matrix [2] is non-unimodular — the boundary case again.

## Honest difficulty assessment

The lemma implies most of the converse (with kernel End-dominance),
and closure implies the lemma — so it sits at converse-equivalent
difficulty and MUST be proved from the gates alone to avoid
circularity.  What the reformulation buys: the statement is now
about ONE algebra Gamma_E (unimodular Cartan, mesh-exact module
family, all Cartan-divisions nonneg => those modules are projective)
— a K-theoretic/homological statement in Auslander-algebra territory
where the campaign's tools (Iyama's tau-categories = precisely the
theory of these Gamma_E!) apply natively.  Next: (a) test the lemma
on Lambda(3,3)/Lambda(2,4) fully (bigger non-directed data);
(b) attack via Gamma_E-theory: mesh-exactness + unimodular Cartan
should force the projectivization (the tau-category rejection
calculus — Iyama's absorbed machinery — is designed for exactly such
"subcategory looks Auslander-like" statements).

## Proposed ledger changes

- Record the functor-category reformulation (translations 1-4);
  E-orthogonality = projectivity of restricted Hom functors; caution
  on circularity; Gamma_E-theoretic attack designated.
