# Moving jets over a twisted trivial extension

Date: 2026-12-02T08:19:32+09:00

The ordinary Frobenius algebra has dimension 30. The complete Hom matrices give dimensions 37, 61 and 115 at stages one through three. The two nontrivial checked projective resolutions at the proper vertices terminate after three steps. The general result and all infinite projective dimensions use the proof. The inputs in the verifier are deterministic, over ℚ with native qpa-rust 0.2.1. [Proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_point_tower.py) · Local certificate

```sh
uv run python tools/research_preflight.py --profile qpa-python
uv run python experiments/gorenstein-symmetry-counterexample/verify_point_tower.py --output data/gorenstein-symmetry-counterexample/moving-point-tower.json
```
