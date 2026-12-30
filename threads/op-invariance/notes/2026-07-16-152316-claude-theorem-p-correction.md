Date: 2026-07-16T15:23:16+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# CORRECTION: Theorem P's proof is WRONG (Zwara direction); statement
# demoted to Conjecture P; partial descent salvaged

## The error

Note `2026-07-16-150319` used the sequence 0 -> Z -> Z + Y -> T -> 0.
That is the sequence for Y DEGENERATING TO T.  But the base case has
delta >= 0, i.e. [X, T] <= [X, Y] for all X: hom dimensions are LARGER
at Y, and homs jump UP at degeneration boundaries, so Y is the
degenerate one: T degenerates to Y, and Zwara's sequences are

    0 -> Z -> Z + T -> Y -> 0      and      0 -> Y -> T + Z' -> Z' -> 0

with T in the MIDDLE.  The committed double-strip proof collapses; the
theorem is hereby DEMOTED to **Conjecture P** (no projective-injective
summand in a base-case fake trace).  Evidence unchanged: complete
E-layer enumeration kills all projective traces on (D6, 1/3, 1) at
m=2; k[x]/x^n and Lambda(2,2) hand-checks show no counterexample
configuration exists there.

## Salvaged: partial descent (proved)

Work with 0 -> Y ->(j) P + T'' + Z ->(p) Z -> 0, P projective-injective,
Y indecomposable, Y not iso P.

- If j(Y) meets the P-summand in 0, then P -> Z (through the quotient)
  is mono; P injective makes it split, Z = P + Z1, and the composite
  phi = proj . p : middle -> P is iso on the P-summand, so the whole
  sequence splits off 0 -> 0 -> P -> P -> 0, leaving

      0 -> Y -> P + T'' + Z1 -> Z1 -> 0

  — the same shape with Z strictly smaller.  Descent terminates: at
  Z = 0 it gives Y iso P + T'', impossible for Y indecomposable
  (Y iso P excluded).  Hence WLOG:

- **Reduction (proved): soc P <= j(Y)** — in a minimal configuration
  the violation Y contains the socle of the projective-injective P
  through j, and (extending id_socP over j by injectivity of P) there
  is h: Y -> P nonzero on soc P with h NOT epi (epi would split Y iso
  P), so im h <= rad P.

The remaining gap: derive a contradiction from soc P <= j(Y),
im h <= rad P, and dvec Y = dvec P + dvec T''.  Open.

## Downstream effects (flagged, not yet re-proved)

1. Corollary "supp(u) lies in the stable component" is now CONDITIONAL
   on Conjecture P.  The freq1_full_trace_sweep (launched, running) is
   still a complete sweep of COMPONENT-SUPPORTED traces; projective-
   mass traces are covered only where a real-algebra E-layer check
   exists (currently: (D6,1/3,1) m=2 — complete kill there).
2. The D_{3m} general-m reduction "only Lemma B remains" weakens to
   "Lemma B + Conjecture P (or per-algebra projective-trace kills)".
3. Memory and ledger entries corrected alongside this note.

## Proposed ledger changes

- Demote Theorem P to Conjecture P (proof withdrawn, direction error);
  record the partial descent and the soc-P reduction as proved; the
  open gap is the soc-containment case.
