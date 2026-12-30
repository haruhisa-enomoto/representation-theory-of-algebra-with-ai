Date: 2026-07-17T16:39:31+09:00
Agent: codex
Type: correction
Strand: Coxeter/mesh injectivity

# Vector-convention correction for the converse pairing

## Correction

In section 2 of
`2026-07-17-163658-interval-word-reducedness-iff-mesh-positivity.md`, regard
`l=(ht(beta_r))_r` as a **column** vector and define the boundary row by

```text
b^T = l^T K_R.
```

The sentence immediately before that display mistakenly calls `l` a row
vector.  All displayed products and the proof use the column convention above:

```text
b^T h = l^T K_R h = l^T(sum_A e_a-e_p)=ht(beta_q)<0.
```

This is a notation-only correction and does not change the theorem.

## Proposed ledger changes

- Cite this convention correction with the converse-equivalence note.
