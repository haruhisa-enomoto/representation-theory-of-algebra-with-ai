Date: 2026-07-16T17:39:20+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Lemma A' singleton case: proved structure, one gap

Attack on Lemma A' for E = {P}, P projective-injective (= I_nu, top
vertex i), trace u = u_P >= 1, base case dvec Y = u . dvec P.  PROVED
consequences (exact, from the package alone):

1. Unimodularity forces **End(P) = k** (H_EE = [dim End P]); hence
   rad End P = 0 and S_i occurs EXACTLY once in P (from 4 below).
2. **Every map P -> Y kills soc P** (else it is mono on the simple
   socle, hence mono, hence split by injectivity: Y iso P, excluded).
   So Hom(P, Y) = Hom(P/soc P, Y), all u dimensions.
3. delta >= 0 at X = S_nu gives **soc Y contains S_nu^u**.
4. P-row of the E-equality gives **dim_i Y = u**, and dvec equality
   then forces dim_i P = 1.
5. delta(Y) >= 1 unwinds to **[Y,Y] >= 1 + u^2 . dim_nu P** — the
   violation has a large endomorphism algebra.
6. In the Zwara sequence 0 -> Z -> Z + P^u -> Y -> 0 (T in the middle,
   correct direction per note 160244), point 2 forces
   **soc P^u <= alpha(Z)**: the kernel copy of Z swallows the socle of
   the projective block, so [S_nu, Z] >= u.

GAP: derive the final contradiction from 6 (candidate: iterate the
socle-swallowing along the Riedtmann/Zwara minimal sequence — each
pass pushes S_nu^u deeper into Z, against dim Z finite; the iteration
step needs an endomorphism of the sequence realizing the push, not yet
constructed).  The k[x]/x^2 model: P = Lambda, u = 1, Y would need
[Y,Y] >= 2 with dvec Y = dvec P — no such module; consistent.

Alongside: strong-form evidence on five Nakayama models + exhaustive
D6 m=2 (notes 180420, 151304).

## Proposed ledger changes

- Record singleton-A' structure points 1-6 at proved/agent; the
  socle-iteration gap is the named remaining step.
