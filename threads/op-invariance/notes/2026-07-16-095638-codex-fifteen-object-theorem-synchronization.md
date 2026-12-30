Date: 2026-07-16T09:56:38+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, Tits-roots

# Synchronization: graded OP through fifteen indecomposables

## Coverage

This synchronization covers the package after
`2026-07-16-094649-codex-fifteen-object-five-simple-cyclic-synchronization.md`
through
`2026-07-16-095539-codex-fifteen-object-representation-directed-op-theorem.md`.
There are no other notes in this interval.

## Consolidated result

Every representation-directed finite-dimensional algebra over an
algebraically closed field with at most fifteen indecomposable modules satisfies
graded OP. Claims 82--86 handle every connected fifteen-object algebra with at
least five simples. With at most four simples, every connected underlying graph
is a Dynkin tree or `C_4`. Dynkin quotients have at most twelve indecomposables.
For `C_4`, exact enumeration modulo graph automorphism and opposite gives eight
monomial presentations with root-closure histogram

```text
8:1, 10:2, 11:2, 12:3
```

and one genuinely binomial commutative-diamond presentation with eleven roots.
Under the weak positivity forced by representation-directedness these closures
are exhaustive, so no connected at-most-four-simple algebra occurs at `n=15`.
Disconnected algebras reduce multiplicatively to components with at most
fourteen indecomposables, covered by claim 81.

The exact four-cycle certificate triplet is

```text
experiments/op-invariance/representation_directed_n15_four_simple.py
data/op-invariance/representation_directed_n15_four_simple.json
results/op-invariance/representation_directed_n15_four_simple.md.
```

No prior claim is corrected. The first possible representation-directed
counterexample size rises from fifteen to sixteen.

## Intentionally note-only detail

The nine small `C_4` presentation records and their complete root lists remain
in the paired JSON. The catalog needs only the exact histogram and the
exhaustiveness argument.

## Proposed ledger changes

1. Add claim 87 for graded OP through fifteen indecomposables.
2. Raise the established first possible size to sixteen in the theory map,
   opportunity O11, and route R1.
3. Advance the shared synchronization cutoff to this note. Leave the parallel
   universal active state and its working files untouched.
