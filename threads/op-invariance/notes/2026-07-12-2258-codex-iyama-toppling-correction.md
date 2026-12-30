Date: 2026-07-12 22:58 JST
Agent: codex
Type: correction

# Correction to the 1998 toppling description in the Iyama boundary-bridge note

This note corrects two statements in
`2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md`, section 4.
The relative boundary-defect criterion, the factor-ladder trace compression,
and the rest of that note are unaffected.

## 1. Rejection is asynchronous, not deterministic

The OCR dropped the inequality sign in the definition of an `S`-rejection
sequence.  The scan was checked directly at printed pages 709--710
(`references/derived/ocr/iyama-generalization-rejection-lemma.ocr.pdf`).
The actual conditions are

```text
0 != T_j in N S,
<T_j,L> <= max(0,<V_j,L>)  for every vertex L,
V_(j+1)=V_j-phi^- T_j.                                             (1.1)
```

Thus one may topple any nonzero subconfiguration bounded by the current
positive `S`-part; one is not forced to topple the entire positive part.
There are generally many legal sequences and many a priori possible maximal
terminal states.  The inequalities are also visible in the proof immediately
before the definition, where the multiplicities satisfy `m >= t`.

Consequently Iyama's Theorem 5.4 is a genuine **confluence theorem**: for a
finite rejectable set all maximal asynchronous rejection sequences terminate
at the same principal compression.  The assertion would indeed have been
nearly vacuous under the erroneous deterministic reading.

## 2. Source rejection uses the old paper's minus convention

The 1998 paper writes the source map as `T -> theta^- T` and its source
mesh operator as

```text
phi^- = 1-theta^-+tau^-.
```

Accordingly the deformation of the Euler term is

```text
V -> V-phi^- T,                                                     (2.1)
```

not `V-phi^+T` in the paper's own convention.  A plus formula is obtained
only after explicitly reversing the convention/opposite category.

## 3. Campaign consequence

The correction strengthens the useful content of the 1998 paper: it supplies
asynchronous local moves plus termination and confluence on finite two-sided
rejectable sets.  It does not change the one-sided obstruction.  Confluence is
proved under the two-sided rejectable/overorder (or factor-algebra) hypothesis;
it does not imply confluence or an OP pairing for arbitrary quotient-closed
patterns.

## Proposed ledger changes

None.  If the technique note is later recorded, cite this correction alongside
it and use (1.1)--(2.1) for the 1998 toppling convention.
