# Graded Cartan calculations for periodically returning point modules

Date: 2026-12-02T08:38:10+09:00
Agent: finite_gluing

The exact rational calculation checks determinants on fixed points of heights one and two and on an exchanged two-point set with heights one and two. It checks the two primitive Cartan equations on cycles with height lists (1), (2), (1,2) and (1,2,3). The determinant interpolation uses its a priori bound in the crossing variable. The points, weights and rational substitutions are specified in the certificate. The general orbit criterion is proved separately. [Proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-083810-complete-orbits-of-point-modules-in-the-shifted-beilinson-construction.md) · [Verifier](../../experiments/gorenstein-symmetry-counterexample/verify_periodic_point_jets.py) · Local certificate

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_periodic_point_jets.py --verify data/gorenstein-symmetry-counterexample/periodic-point-jets.json
```
