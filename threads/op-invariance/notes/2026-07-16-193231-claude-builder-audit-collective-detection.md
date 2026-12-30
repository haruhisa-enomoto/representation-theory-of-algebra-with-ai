Date: 2026-07-16T19:32:31+09:00
Agent: claude
Type: experiment+correction
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# Builder audit; the criterion detects collective submodules

Deep-round continuation; three findings, one correction, one fence.

## 1. Criterion catches a hand error (collective closure)

On A3-source (1 -> 2, 1 -> 3; hand-built Boolean-poset Hom matrix,
trusted): my hand closure declared E = {S2, S3, M2, M3}
submodule-closed; the Schur gate rejected it.  The GATE IS RIGHT:
the diagonal embedding P1 c--> M2 + M3 is an indecomposable submodule
of a direct sum outside E — collective closure fails.  After the
correction the criterion is EXACT on A3-source (both sides), and
R_Q = R_S = (1,3,5,6,5,3,1).  This is the first hand-witnessed case
of the Schur gate detecting a purely COLLECTIVE phenomenon —
exactly the "collective epimorphisms/monomorphisms" subtlety the
ChatGPT campaign note emphasized.

## 2. Knitting-builder audit (fence)

ar_quiver_hereditary positive-root audit: A2 3/3, A3-linear 6/6,
D4-subspace 12/12, A4-linear 10/10, A5-linear 15/15 all CORRECT;
A3-INWARD BUILDS 5/6 (one module dropped) and mixed orientations
truncate badly (A4-mixed 8/10 etc.).  FENCE: results labeled
"A3_in"/mixed-orientation are counts on mislabeled (possibly
still-valid, H >= 0 checks pass) translation-quiver matrices — the
identity verifications on them remain evidence for the MATRIX
statements, but algebra labels are void; linear-chain and
pure-subspace builds are trustworthy.  Palindromicity of R_Q for
directed algebras remains UNDECIDED (my would-be counterexamples
were on truncated builds; trusted cases are all orientation-
symmetric).  Builder needs a root-count self-check before any
further use (next experiment revision).

## 3. Status

Cross-identity verified additionally on trusted A4/A5 linear builds
(10, 15 vertices).  Non-hereditary directed control (A3 rad^2,
hand-built): criterion exact, R_Q = R_S, consistent with codex's
directed theorem + reciprocity.  D5-subspace cross-identity and the
D5 base-case kill continue in background.

## Proposed ledger changes

- Record the collective-detection witness, the builder fence, and
  the undecided status of directed palindromicity.
