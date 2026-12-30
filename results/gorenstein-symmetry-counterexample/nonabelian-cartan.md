# The five-vertex algebra with universal Baumslag–Solitar grading

Over ℚ on 2026-12-02, Codex and receiver formed the prescribed quiver with 23 arrows, 33 quadratic zero relations and 18 binomials, and determined its 25 corner dimensions with qpa-rust 0.2.1 and Python 3.12.11. The dimension is 50. The two source-to-sink spaces have dimensions one and ten, respectively. The [presentation and universal grading argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-055300-a-one-sided-obstruction-in-the-universal-arrow-grading.md) specify the surviving path classes and the ordinary regular dimensions. The [six-dimensional calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-055100-a-nonabelian-grading-detecting-infinite-regular-dimension-on-one-side.md) gives the one-sided group-ring obstruction and the exact growth in finite quotient gradings.

Run the [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_nonabelian_cartan.py) from the repository root.

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonabelian_cartan.py --output data/gorenstein-symmetry-counterexample/nonabelian-cartan.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonabelian_cartan.py --verify data/gorenstein-symmetry-counterexample/nonabelian-cartan.json
```

Identifying one or both sources with the sink and changing the indicated path relations gives a four-vertex algebra of dimension 50 and a three-vertex algebra of dimension 59. In each, the simple left module at the identified vertex splits off the first syzygy of its injective and twice from its own second syzygy. This proves that the right regular injective dimension is infinite. The selected nonabelian grading proves left infinity. The native checks identify the direct summand and the entire second syzygy by rational module maps. An additional version replaces αv₂ by an independent arrow, destroying projectivity of the old-to-v restriction. The merged certificate includes the seven copies of Sᵥ in its second syzygy and multiplicities 11, 15 and 118 in the first syzygies of the three left injectives.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonabelian_cartan.py --merged --output data/gorenstein-symmetry-counterexample/nonabelian-cartan-mergers.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_nonabelian_cartan.py --merged --verify data/gorenstein-symmetry-counterexample/nonabelian-cartan-mergers.json
```
