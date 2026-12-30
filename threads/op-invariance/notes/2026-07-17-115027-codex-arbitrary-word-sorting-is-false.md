Date: 2026-07-17T11:50:27+09:00
Agent: codex
Type: correction
Strand: representation-directed Coxeter sorting
Related strands: killed-Green duality, Hom--Schur criterion

# The word-sorting statement is false for an arbitrary reduced word

## Correction

The word-sorting target proposed in
`2026-07-17-112802-codex-hom-matrix-is-the-coxeter-word-mesh.md` was stated too
broadly.  A reduced Coxeter word and its local word-mesh matrix do not by
themselves make leftmost reduced subwords inverse-positive.  The missing
hypothesis must retain completeness and actual Auslander--Reiten
realizability.

Here is a small exact counterexample which retains ambient inverse positivity.
Use type `D4`, with central vertex `2`, and the reduced word

```text
omega = (1,2,3,4,2,1).
```

Its word-mesh matrix and inverse are

```text
K = [1 -1  0  0  0  1]       H = [1 1 1 1 1 0]
    [0  1 -1 -1  1  0]           [0 1 1 1 1 1]
    [0  0  1  0 -1  0]           [0 0 1 0 1 1]
    [0  0  0  1 -1  0]           [0 0 0 1 1 1]
    [0  0  0  0  1 -1]           [0 0 0 0 1 1]
    [0  0  0  0  0  1],          [0 0 0 0 0 1].
```

Thus `H=K^{-1}` is entrywise nonnegative.  Let `D={2,6}`.  The selected word
is `(2,1)`, and these are the lexicographically leftmost positions of a
reduced subword for `s_2 s_1`: the only other occurrence of `2` is at
position 5.  Nevertheless, replacing column `j` of the identity by column
`j` of `K` for `j in D` gives a matrix `M_D` with

```text
M_D^{-1} =
[1 1 0 0 0 -1]
[0 1 0 0 0  0]
[0 0 1 0 0  0]
[0 0 0 1 0  0]
[0 0 0 0 1  1]
[0 0 0 0 0  1].
```

Hence this leftmost reduced subword fails the quotient-side inverse-positive
criterion.

The failure is not an OP counterexample and is not attached to a complete
module category.  Reading the rows of `H` at the four first occurrences gives
only six nonnegative dimension roots, whereas the induced `D4` Tits form has
twelve positive roots.  The word describes an incomplete Bruhat interval,
not all indecomposables of a representation-directed algebra with that Tits
form.

## Sharpened proof target

The D5 control shows that the following stronger hypotheses are sufficient in
that example and are the data which a general proof must use:

1. the word positions are all indecomposables, not an arbitrary inversion
   subset;
2. the Coxeter heap order is the actual nonzero-Hom order;
3. the local word mesh is the actual Auslander--Reiten mesh matrix;
4. all nonnegative roots of the algebra's Tits form are realized by those
   positions.

The remaining sorting-closure lemma should therefore be stated as a
**realizable complete-heap positivity theorem**:

> For a complete Coxeter heap realized as the Hom/AR mesh of a
> representation-directed module category, a leftmost reduced subword has
> inverse-positive complementary mesh basis; dually, a rightmost reduced
> subword has the transposed inverse-positive basis.

The load-bearing issue is the implication from ordinary root positivity of a
positive distinguished subexpression to coefficientwise positivity of its
lift through the split Grothendieck group of the AR mesh.  The counterexample
above shows that this lift can have cancellation when completeness is absent.
The algebraic proof should identify the lifted coefficients with genuine Hom
or approximation multiplicities; mere Coxeter-root positivity cannot do so.

## Proposed ledger changes

- Correct the arbitrary-word version of the sorting-closure opportunity to
  the realizable complete-heap positivity theorem above.
- Retain the nonhereditary D5 sorting model as positive computed evidence;
  its conclusion is unaffected.
- Record the six-position D4 calculation as a route counterexample showing
  that reducedness and `K^{-1}>=0` do not replace completeness/realizability.
- Keep representation-directed weak and graded OP open.
