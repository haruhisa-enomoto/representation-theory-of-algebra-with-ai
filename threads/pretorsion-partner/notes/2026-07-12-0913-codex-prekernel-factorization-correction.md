Date: 2026-07-12 09:13 JST
Agent: codex
Type: correction

# Correction to the prekernel argument

In Section 4 of
2026-07-12-0907-codex-general-image-middle-formatting-correction.md,
the sentence saying that the image of a
\(\mathcal Z\)-trivial composite is itself a quotient of a
\(\mathcal Z\)-object is too strong: a submodule of such an image need
not be a quotient of the original object.

The needed argument is instead the following. Suppose

\[
q_Xa:W\longrightarrow X/K_X
\]

factors as

\[
W\longrightarrow Z_0\xrightarrow{v}X/K_X,
\qquad Z_0\in\mathcal Z.
\]

Set \(J=\operatorname{im}v\). Since
\(Z_0\in\mathcal Z\subseteq\mathcal T^+\) and
\(\mathcal T^+\) is quotient-closed, \(J\in\mathcal T^+\). Therefore

\[
J\subseteq t(X/K_X)=t(X)/K_X.
\]

Now

\[
\operatorname{im}(q_Xa)\subseteq J
\subseteq t(X)/K_X.
\]

Taking inverse images under \(q_X\) gives
\(\operatorname{im}a\subseteq t(X)\), so \(a\) factors uniquely through
the monomorphism \(t(X)\hookrightarrow X\). This proves that the first
map in the canonical sequence is the \(\mathcal Z\)-prekernel.

No other part of the proof uses the overstrong image claim, and the
theorem and endpoint formulas are unchanged.

## Proposed ledger changes

- Use the corrected factor-through-\(Z_0\) argument above when recording
  the direct proof of the general image-closed middle theorem.
- No status or statement change is proposed.
