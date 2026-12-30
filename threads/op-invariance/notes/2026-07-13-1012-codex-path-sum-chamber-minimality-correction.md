Date: 2026-07-13 10:12 JST
Agent: codex
Type: correction

# Correction: path-sum signatures determine forest fibers but are not minimal

This corrects one sentence in
`2026-07-13-1008-codex-forest-packet-path-sum-chambers.md`, Section 3.
The exact path-sum formula `(2.1)--(2.2)` and every monotone-forest result are
unchanged.

Equality of the complete sign signatures `Sigma(E)` is a **sufficient**, not
a necessary, condition for equality of two actual fibers.  Different sign
chambers can induce the same fiber because a later path sum is irrelevant
once an earlier coordinate on that selected component is nonpositive.

For example, on a three-vertex rooted chain `(r,a,b)`, the forcing vectors

```text
(-1,2,-1/2),                 (-3,2,-1/2)                (0.1)
```

have different signs for the path sum from `r` to `a`.  Nevertheless their
admissible subsets are the same:

```text
empty, {a}, {a,b}.                                      (0.2)
```

Every subset containing `r` already fails at its first coordinate, while
the component starting at `a` has positive successive sums `2,3/2`.

The precise statements are therefore:

1. for a fixed forcing vector, Theorem 2.1 of the 1008 note is a necessary-
   and-sufficient membership test for every packet subset;
2. the complete path-sum sign signature is a finite exact **determining
   state** for the fiber;
3. the minimal state is its quotient by equality of the resulting family of
   positive-prefix components.

Thus the proposed chamber stratification may safely over-refine the fiber,
but should not be advertised as the unique or minimal transfer state.

## Proposed ledger changes

None.  Cite this correction with the 1008 note if the chamber formulation is
used.
