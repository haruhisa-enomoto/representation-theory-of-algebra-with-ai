# Rank-two simple-free presentation census

This one-off exact census compares the former same-side-cycle decision with
the simple-free any-edge decision on a complete serialized homogeneous cover.
It recomputes every relation-valuation certificate from the stored
homogeneous signatures; it does not trust stored closure labels.

From the repository root, reproduce the D20/P20 result with:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-simple-free-screens/presentation_census.py \
  --source data/cartan-determinant-counterexample/\
rank-two-dimension20-p20-gf2-homogeneous.json \
  --output data/cartan-determinant-counterexample/\
cartan-d20-p20-any-relation-edge-census.json
```

The expected exact gains are:

```text
terminal orbits closed                         150
terminal raw tail assignments covered      246,784
penultimate parents closed                      59
representative child extensions avoided        177
raw child extensions avoided                 49,329
terminal descendants of those parents          150
```

The source records `GF(2)`, arrows `(3,2)`, radical layers
`(3,2);(2,3);(2,2);(1,2);(0,1)`, 680 terminal orbits, and 589 extendable
penultimate prefixes. All counts are exact finite enumeration counts.
