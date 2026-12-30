# Complete finite local-obstruction certificate

Date: 2026-08-29T09:24:39+09:00
Agent: Codex
Status: verified-computationally for the exact finite scope below

## Command and environment

Run from the repository root:

```text
uv run python experiments/multiplicative-basis-away-from-two/local-obstruction-certificate/certificate.py
```

The completed run used Python 3.12.11.  The implementation uses only finite
combinatorics and exact standard-library arithmetic.  It has no random seed,
coverage bound, coefficient field, QPA call, or floating-point calculation.

## Exact output summary

```text
tree_layer {
  trees: 26,
  occurrence_tests: 182,
  label_signatures: 175,
  retained_conclusion_alternatives: 22,
  terminal_hypothesis_occurrences: 160,
  semantic_terminal_kinds: 9,
  local_semantic_packages: 24,
  hereditary_null_roots: 24,
  orbit_checks: 3,
  bound_source_path_checks: 2
}
crown_layer {
  fixed_cycles: 10,
  directed_comparisons: 92,
  proof_DAG_directions: 84,
  direct_graph_directions: 8,
  maximum_DAG_steps: 5
}
separated_graph_layer {
  fold_supplement_pairs: 6,
  diamond_endpoint_supplements: 16,
  nonpositive_graph_certificates: 22
}
final_eight_object_source {
  raw_paths: 24,
  source_Hom_dimension: 23,
  branch_tests: 10,
  residual_cases: 4
}
four_object_diamond {
  single_supplement_candidates: 6,
  non_Dynkin_supplement_graphs: 19,
  target_dimension: 21,
  pair_identifications: 18,
  triple_extensions: 210,
  long_arm_naturality_equations: 321
}
complete_finite_local_delegation PASS
```

## Mathematical scope

The certificate covers every fixed tree, fixed crown or separated cycle,
supplementary-edge census, final eight-object branch comparison, and
four-object diamond/overlap calculation in the bounded diagram layer
identified in Sections 4, 6, and 7 of the manuscript.  It preserves edge
occurrence identities before grouping repeated target labels.

The 160 terminal-hypothesis occurrences are not asserted as facts about an
arbitrary ray category by the program.  The human proof supplies their nine
conceptual types and the path-survival hypotheses; the program proves that
these inputs exhaust every generated finite comparison.  The two
arbitrary-length graph families remain uniform human lemmas.

The mathematical explanation and the corrected zero-product source are in
[the thread note](../../threads/multiplicative-basis-away-from-two/notes/2026-08-29-092439-complete-finite-delegation-and-zero-source-repair.md).
