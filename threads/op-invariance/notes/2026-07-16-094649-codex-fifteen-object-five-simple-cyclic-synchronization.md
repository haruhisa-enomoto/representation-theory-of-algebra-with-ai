Date: 2026-07-16T09:46:49+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, Tits-roots, parallel-relations

# Synchronization: the fifteen-object five-simple cyclic layer

## Coverage

This synchronization covers the package after
`2026-07-16-091719-codex-fifteen-object-five-simple-tree-synchronization.md`
through
`2026-07-16-094501-codex-fifteen-object-five-simple-cyclic-boundary.md`.
There are no other notes in this interval.

## Consolidated result

Every connected representation-directed algebra over an algebraically closed
field with fifteen indecomposable modules, five simples, and cyclic underlying
ordinary-quiver graph satisfies graded OP. The simple/arrow/wedge reduction
leaves `K_(2,3)`, which is radical-square-zero at equality, and the two
five-edge unicyclic graphs. Exact ideal enumeration gives `20+85` monomial
presentations and `1+9` genuinely binomial presentations modulo graph
automorphism and opposite.

Thirteen monomial presentations have formal additive root closure fifteen,
but each contains an explicit field-independent thin indecomposable whose
dimension vector has Tits value zero or two. Hence none is
representation-directed. Exactly one binomial presentation survives:

```text
0 -> 1 <- 2 <- 3 -> 0 <- 4,
(3->0->1)=(3->2->1),    (4->0->1)=0.
```

Its symmetrized Tits form is positive definite; the inverse-diagonal bound
makes all positive roots thin and leaves exactly fifteen. Their symbolic Hom
equations are only scalar equalities and zero conditions, so the direct-sum
trace/joint-kernel calculation is characteristic-independent. It gives

```text
R_Q=R_S=[2]_q[3]_q[4]_q[5]_q
          (q^5+q^4+q^3+2q^2+q+1).
```

The exact coefficient list is

```text
[1,5,15,33,58,86,110,123,121,105,80,53,30,14,5,1].
```

The nonzero-Hom graph is acyclic. Independent QPA controls over `GF(2)` and
`GF(3)` recover the same root set, directedness, and profile. The durable
certificate triplet is

```text
experiments/op-invariance/representation_directed_n15_five_cyclic.py
data/op-invariance/representation_directed_n15_five_cyclic.json
results/op-invariance/representation_directed_n15_five_cyclic.md.
```

No earlier claim is corrected or superseded. The established first boundary
narrows: an `n=15` counterexample must be connected and have at most four
simples.

## Intentionally note-only detail

The complete thirteen-row thin-nonroot witness table remains in the proof note
and JSON certificate. The catalog records its role in the presentation screen
without duplicating the table.

## Proposed ledger changes

1. Add claim 86 for the five-simple cyclic theorem and its characteristic-free
   profile.
2. Update the theory map, O11, and active route R1 so that the remaining
   fifteen-object zone is connected with at most four simples.
3. Advance the shared synchronization cutoff to this note. The parallel
   universal active state remains untouched.
