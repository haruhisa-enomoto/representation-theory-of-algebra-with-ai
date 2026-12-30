# Signed exterior reversal for every complete Coxeter graph

For every `n>=3`, every word, and every positive exterior degree, the
canonical reduced-word automaton of the complete Coxeter graph `K_n`
satisfies

```text
tr B_w^(k) = tr B_(w^rev)^(k).
```

For `n>=4`, the recurrent automaton has
`n(n-1)(n+1)/2` states and only degrees 1–3 recur.  The degree-one and
degree-two singular blocks have dimensions and radicals

```text
degree 1:
  n(n-1)(n+1)/2 -> n^2(n-3)/2 -> 0;

degree 2:
  n(n-1)^2 -> n(n-1)(n-3) -> 0.
```

Both radicals are direct sums of one-dimensional 0-Hecke characters: for
each vertex `c`, the `c`-generator acts by zero and every other generator by
one.  The remaining degree-two and degree-three blocks occur in
`C(n,3)` reverse-dual pairs of 3-blocks.

The proof and formulas are in
`threads/op-invariance/notes/2026-07-29-121326-complete-graph-signed-exterior-family.md`.
Regression checks:

```text
uv run python experiments/op-invariance/complete_graph_signed_exterior_family_checks.py
```
