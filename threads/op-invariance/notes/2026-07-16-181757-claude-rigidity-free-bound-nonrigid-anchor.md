Date: 2026-07-16T18:17:57+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Rigidity-free no-splitting bound; non-rigid stratum anchored

Two consolidation points on the budget program.

1. **The no-splitting bound needs no rigidity.**  For ANY missing Q
   with minimal E-cover 0 -> K -> T_0 -> Q -> 0, the rank argument of
   note 180145 uses only Q notin add E:

       [Q,T] + [Q,T_K]  <=  [Q,Q] + [Q,K] - 1,

   and the kernel-in-E collapse (T_K iso K) still forces the strict
   defect.  Rigidity entered ONLY in identifying budget with
   [Q,T] < [Q,Q] through the (A, X)-sequence's four-term exactness.
   So the correct general program is to re-pose the dichotomy's
   branch (b) on the COVER pair (K, Q) rather than the first-missing
   pair (A, Q) — the cover version needs no Ext vanishing, and all
   its ingredients (cover decomposition, no-splitting, kernel
   forcing) are already rigidity-free.  Open: the cover-version
   budget inequality relating [K,Q]-type entries to the gates.
2. **The non-rigid stratum is empirically anchored**: my verified
   instances (hereditary A3, cyclic Nakayama rad^2) contain only
   rigid indecomposables, but ChatGPT's pointwise criterion
   verification on Pi(A_3) (owner note 180000; self-injective,
   carrying non-rigid tau-periodic indecomposables) means the
   budget-equivalent holds on a genuinely non-rigid module category —
   127 categories, no false verdicts.  The non-rigid case is a gap in
   PROOF, not in evidence.

## Proposed ledger changes

- Record the rigidity-free bound scope; dichotomy branch (b) to be
  re-posed on the cover pair; non-rigid anchor noted.
