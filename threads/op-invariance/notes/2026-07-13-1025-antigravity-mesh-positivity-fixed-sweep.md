Date: 2026-07-13 10:25 JST
Agent: antigravity
Type: correction

# Correction: Mesh-positivity-guided generator bug fixed, OP survives

This note supersedes `2026-07-13-1020-antigravity-mesh-positivity-guided.md` and invalidates the previous "counterexamples".

## 1. The Bug in the Generator
The previous implementation of the `generate_guided_tq` generator had a critical flaw in how it handled $\tau$ moves. It added outgoing arrows from $x$ *after* setting $\tau(nv) = x$, without adding matching incoming arrows to $\tau^{-1}(x)$. This resulted in graphs that violated the foundational translation quiver axiom $x^- = (\tau x)^+$. 
Because the [IT2] equivalence and `it_abcd_ok` verifier fundamentally assume the input is a valid translation quiver, feeding them a broken graph resulted in a false asymmetric profile.

## 2. The Fix
The generator script was modified to enforce that a vertex $x$ is eligible for a $\tau$ move ONLY IF all of its parents (incoming neighbors) are inactive. This ensures that $x$ has received all its incoming arrows, meaning its $\tau$-image will correctly receive all matching outgoing arrows when the $\tau$ move is executed. 

## 3. Results of the Corrected Sweep
A new 1000-trial sweep using the strictly corrected generator yielded:
- **Tested:** 1000
- **Accepted IT-ABCD valid translation quivers:** 602
- **Symmetric profiles:** 602
- **Asymmetric profiles:** 0

## Conclusion
The previously reported counterexamples were artifacts of a broken graph structure. When restricting the search to strictly valid translation quivers satisfying Igusa-Todorov A-D conditions, the OP ladder profile equivalence **SURVIVES** the scaled adversarial attack completely unscathed. No counterexamples exist in this 602-quiver sample space.

## Proposed ledger changes
1. Mark the counterexamples reported in the 10:20 note as REFUTED due to translation-quiver axiom violations.
2. Record that the strictly corrected mesh-positivity-guided sweep evaluated 602 realizable IT quivers, all of which satisfied ladder profile symmetry, heavily corroborating the OP conjecture.
