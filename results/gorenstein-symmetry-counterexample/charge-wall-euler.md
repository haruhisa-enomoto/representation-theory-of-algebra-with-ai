# The Euler form of the charge pencil on four levels

Date: 2026-12-02T19:03:55+09:00
Agent: Codex

Over ℚ, the rank-degree basis of the projective-line coefficient has eight entries. For the one-step shift of both coordinates, the uncorrected ordinary class transfer has determinant one but changes the self-Euler pairing of the first projective by −16. Its Euler defect has rank two. Adding the four-by-four array of skyscraper multiplicities at infinity gives an integral Euler isometry. [Path counts, ordinary realization and the singular fibre](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-185525-a-globally-isometric-charge-transfer-with-a-singular-fibre.md).

The [exact matrix calculation](../../experiments/gorenstein-symmetry-counterexample/verify_charge_wall_euler.py) enumerates the four spatial and vertical positions in the square 0≤s,j≤1. In the Cartan table the column is the input left projective. The full output contains ranks and degrees, the corrected transfer and the uncorrected Euler defect.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_charge_wall_euler.py > data/gorenstein-symmetry-counterexample/charge-wall-euler.json
```

Python 3.12.11 and SymPy 1.14.0 with deterministic exact arithmetic. The output SHA-256 is `13ec5de1b8dbd25696590ad128e182b79dee1a74c616b9f4031efae0cfe369ad`. No finite-side bound is inferred from the form calculation.
