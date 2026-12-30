# Rank-two fractional-CY deformation screen

`verify_chart.py` exhausts one `GF(2)` graph chart of pairs of quadratic
relation spaces on the two-point quiver with two arrows `v1 -> v2` and three
arrows `v2 -> v1`.  The chart has `256 * 256 = 65,536` presentations.

Run from the repository root after the QPA preflight:

```text
UV_CACHE_DIR=/tmp/uv-cache uv run python \
  experiments/yamdom-counterexample/rank2-fcy-deformation-python-qpa/verify_chart.py
```

Before asking QPA for a quotient basis, the verifier detects arrow collapses
onto the unrestricted two-cycle path algebra.  Such a collapse is a proof of
infinite dimensionality and avoids nonterminating Gröbner work.  For the
remaining presentations QPA checks the Cartan matrix and the spaces
`Hom(I_i,P_j)`.  A twisted `7/3`-Calabi--Yau candidate must have determinant
one, off-diagonal Cartan difference one, and all four Hom spaces zero.

The complete September 25 run is recorded in
[`results/yamdom-counterexample/rank2-fcy-deformation-chart.md`](../../../results/yamdom-counterexample/rank2-fcy-deformation-chart.md).
All 65,536 presentations were processed, with no survivor of the necessary
Cartan and Hom tests. Pass `--output PATH` to save the aggregate JSON.
