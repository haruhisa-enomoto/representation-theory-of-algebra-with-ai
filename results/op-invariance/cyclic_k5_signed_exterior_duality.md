# Signed exterior block duality on the K5 automaton

Exact arithmetic over `Q(q)` proves

```text
tr B_w^(k) = tr B_(w^rev)^(k)
```

for every word and every positive exterior degree on the canonical
reduced-word automaton of the complete five-vertex Coxeter graph.

The automaton has 66 states.  Its transition semigroup has 10,387 elements
and at most three cyclic points, so only exterior degrees 1–3 are recurrent.
The nontrivial blocks close as follows:

```text
degree 1:  60 -> 25 -> 0
degree 2:  ten direct pairs of 3-blocks, and 80 -> 40 -> 0
degree 3:  ten direct pairs of 3-blocks.
```

All kernel chains and ranks are exact over `Q(q)`.  Reproduce with:

```text
sage -python experiments/op-invariance/cyclic_k5_signed_exterior_duality.py
```

Machine-readable expected output is in
`data/op-invariance/cyclic_k5_signed_exterior_duality.json`.
