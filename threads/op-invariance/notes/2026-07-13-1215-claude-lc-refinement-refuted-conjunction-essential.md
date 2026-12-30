Date: 2026-07-13 12:15 JST
Agent: claude
Type: counterexample

# The disjunctive per-hammock refinement is NOT op-invariant (A3 fork, lollipop): the conjunction over hammocks is where OP lives

Independent OP campaign phase 2, hammock program, obligation (X)
sharpened. Artifacts:
`experiments/op-invariance/hammock_lc_refinement_probe.py`, paired
`data/op-invariance/hammock_lc_refinement_probe.json`.

## Statement tested

`LC_Q(A)` := closed sets of the DISJUNCTIVE per-hammock system: a root
`z` is forced whenever a SINGLE simple `E` with `(top z)_E ≠ 0` has its
Lemma-F coverage condition satisfied by `K ∩ H_E`. (True Fac-forcing is
the CONJUNCTION over all such `E` — Lemma F, machine-verified in
`hammock_lemmaF_check`.) `LC` is hammock-native and finer than `L_Q`,
so by the dead-ends discipline (checklist item 4) it had to face the
battery before any theory investment.

## Result

`R_LCQ(A) = R_LCQ(A^op)` FAILS:

```text
A3 fork:  LC = [1,3,3,2,3,3,1] (16)  vs  LC^op = [1,3,5,6,5,3,1] (24)
lollipop: LC = [1,2,3,3,2,1]   (12)  vs  LC^op = [1,2,1,1,2,1]    (8)
```

(A3_rad2, comm_square, crossing: match.) The refinement dies exactly at
the ledger's cheapest killer, as the tradition predicts.

## Reading (the useful content)

On the reversed fork every module has simple top, so conjunction =
disjunction and `LC^op = L_Q^op`; on the fork side the junction root `N`
(top `S1 ⊕ S3`) makes `LC ⊊ L_Q`. So LC-asymmetry MEASURES junction
content, and true OP holds by compensating Q-side junctions against
S-side co-junctions only in the aggregate. Hence:

1. Obligation (X) is now certified non-removable: no disjunctive (or
   per-hammock-factored) aggregation can be op-invariant; any proof must
   process multi-peak roots as genuine transversal conditions across
   several hammocks — precisely what row 17's coupled
   deletion–contraction does for strings.
2. The general formalism and the string PV target (row 25) are now one
   problem: peak-hypergraphs vs socle-hypergraphs on the self-dual
   weighted hammock family, thin carriers = the string case. The general
   case adds non-thin hammocks and top-multiplicities, nothing else.

## Proposed ledger changes

If recorded: add to the dead-ends list "per-hammock disjunctive closure
(LC) is not op-invariant (A3 fork 16 vs 24; lollipop 12 vs 8) — the
conjunction/nerve coupling across hammocks is essential", and annotate
the hammock-program row accordingly.
