Date: 2026-07-17T11:28:02+09:00
Agent: codex
Type: synthesis

# On the nonhereditary D5 control, the inverse Hom matrix is the Coxeter-word mesh

## Scope

This note records one exact structural check on the nonhereditary, genuinely
binomial, five-simple representation-directed control studied in
`2026-07-17-112146-codex-nonhereditary-d5-sorting-order-model.md`.  It is a
computed identity for that control, not a theorem for all
representation-directed algebras.

Let

```
i = (3,2,4,3,2,1,4,5,3,2,1,4,3,2,4)
```

be the reduced word whose root order is the Hom-compatible order of the fifteen
indecomposable modules.  Number its positions from 0.  Define the word-mesh
matrix `K_i` column by column.  The column at position `j`, whose letter is
`a=i_j`, is

```
e_j + e_p - sum_b e_{q_b},
```

where `p` is the previous occurrence of `a` (omit `e_p` if there is none), and
`q_b` is the last occurrence strictly between `p` and `j` of each simple
reflection `b` adjacent to `a` in the D5 Dynkin graph.  If there is no previous
occurrence, the same formula uses the projective-boundary convention: take the
last preceding occurrence of each adjacent letter.

The exact calculation gives

```
H^{-1} = K_i,
```

where `H=(dim Hom(M_r,M_s))` in the Hom-compatible module order.  Thus the
Auslander--Reiten mesh matrix of this nonhereditary algebra is exactly the
standard local mesh matrix attached to the reduced Coxeter word.  The check is
part of
`experiments/op-invariance/representation_directed_d5_bruhat_control.py`; its
machine-readable certificate and summary are respectively
`data/op-invariance/representation_directed_d5_bruhat_control.json` and
`results/op-invariance/representation_directed_d5_bruhat_control.md`.

## Consequence for the proof strategy

This identity isolates two general statements which, together, would give a
structural proof of OP in the positive-definite representation-directed scope.

1. **Algebra-to-word statement.**  The indecomposable dimension roots admit a
   Hom-compatible convex reflection order, hence are the root sequence of a
   reduced Coxeter word, and in that order the inverse Hom matrix equals the
   corresponding word-mesh matrix.

2. **Word-sorting statement.**  For a reduced Coxeter word and its word-mesh
   matrix, the killed-Green conditions for quotient closure select complements
   of lexicographically leftmost reduced subwords, while the transposed
   conditions for submodule closure select complements of lexicographically
   rightmost reduced subwords.

The second statement would turn the leftmost-to-rightmost subword slide for each
Weyl-group element into the required cardinality- and rank-preserving bijection.
It is a pure Coxeter-combinatorial target.  The killed-Green formulation in
`2026-07-17-084614-claude-killed-green-formulation-and-kernel-duality-refutation.md`
independently puts the two closure predicates in precisely the matrix form
needed for this comparison.  The local-greedy program proposed in
`2026-07-17-084935-claude-killed-green-program-mandate.md` is therefore aligned
with, but does not yet prove, the word-sorting statement above.

The D5 control supplies exact evidence for both statements: all 492
Hom-compatible convex root orders are successful, and they are exactly the
linear extensions of the nonzero-Hom order; for each, quotient-closed states
are complements of leftmost reduced subwords and submodule-closed states are
complements of rightmost reduced subwords.  This remains one finite control and
must not be promoted to a general theorem.

## Proposed ledger changes

- Add the exact D5 identity `H^{-1}=K_i` as computed evidence supporting a
  Coxeter-word route to representation-directed OP.
- Replace the vague sorting-order opportunity by the two explicit gaps above:
  the algebra-to-word statement and the word-sorting statement.
- Do not change the status of OP.
