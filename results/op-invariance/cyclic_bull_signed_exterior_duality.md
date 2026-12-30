# Signed exterior block duality on the bull automaton

Exact Laurent and rational-function arithmetic proves

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_s^(k) = Lambda^k E_s + q Lambda^k U_s,
```

for every word and every positive exterior degree on the canonical
reduced-word automaton of the bull Coxeter graph.

The automaton has 236 states and its transition semigroup has 301,833
elements.  Its transformations have at most eight cyclic points, so only
degrees 1 through 8 can contain recurrent exterior states.  These degrees
contain 85 nontrivial recurrent SCC blocks.  Five blocks are directly
self-dual and 72 blocks form 36 direct reverse-dual pairs.  The remaining
eight self-blocks close by exact symmetric kernel chains over `Q(q)`:

```text
212 -> 28 -> 4  -> 0       (once)
178 -> 24 -> 10 -> 0       (five times)
436 -> 78 -> 18 -> 0       (once)
356 -> 48 -> 20 -> 0       (once)
```

There are no unmatched blocks.  Full reproduction requires Sage:

```text
sage -python experiments/op-invariance/cyclic_bull_signed_exterior_duality.py
```

Individual degrees can be replayed with `--degree K`.  Machine-readable
expected output is in
`data/op-invariance/cyclic_bull_signed_exterior_duality.json`.
