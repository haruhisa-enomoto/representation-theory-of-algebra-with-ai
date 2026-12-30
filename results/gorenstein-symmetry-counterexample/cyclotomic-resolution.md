# A length-four projective resolution on six arms

Codex and receiver computed the specified rational presentation on 2026-12-02 using Python 3.12.11 and qpa-rust 0.2.1. Paths are written in travel order. QPA right modules over the opposite algebra realize the left modules in the calculation. The inputs are deterministic.

The algebra has dimension 43. Eleven of the twelve left injectives have the finite projective dimensions 0, 3 and 4 with multiplicities 4, 1 and 6. In the minimal resolution of the sink injective the two old projectives occur in degrees (2,3,4) and (1,2,3), respectively. The infinite dimension of the remaining injective follows from restriction to the two-vertex corner.

[Algebra, conventions and proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-062754-a-length-four-resolution-realizes-the-nonabelian-cartan-coefficient.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_cyclotomic_resolution.py) · Local certificate

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_cyclotomic_resolution.py > data/gorenstein-symmetry-counterexample/cyclotomic-resolution.json
```
