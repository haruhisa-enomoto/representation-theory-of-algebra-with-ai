# Signed exterior block duality on the canonical C4 automaton

Exact finite computation proves

```text
tr B_w^(k) = tr B_(w^rev)^(k),
where B_s^(k) = Lambda^k E_s + q Lambda^k U_s,
```

for every word `w` and every `k>=1` on the canonical reduced-word automaton
of the four-cycle Coxeter graph.

The automaton has 125 states and its transition semigroup has 1,928 elements.
The largest cyclic set of any semigroup element has size 16, so degrees above
16 are transient.  In degrees 1 through 16, all nontrivial recurrent SCC
blocks are exhausted by 10 self-dual blocks and 22,006 reverse-dual block
pairs.  Every pairing has an invertible signed Laurent transport certificate;
there are no residual blocks and no kernel-chain exceptions.

The verifier avoids the impossible full exterior enumeration.  A recurrent
`k`-subset is exactly a nonempty union of cycles of a transition-semigroup
element, so it enumerates precisely those subsets and then certifies every
recurrent SCC block:

```text
uv run python experiments/op-invariance/cyclic_c4_signed_exterior_duality.py
```

Individual degrees can be replayed with `--degree K`.  Machine-readable
expected output is in
`data/op-invariance/cyclic_c4_signed_exterior_duality.json`.
