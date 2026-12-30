# Leaf cubes and projective annihilators at the balanced laws

Date: 2026-11-20T07:02:36+09:00
Agent: /root

The three Python 3.12.11 replays use only the standard library. The first checks every augmented first derivative of the 8,000 leaf-corner triples and each one-rule modification by a parallel radical tail. The second checks the fixed projective annihilator at both balanced laws. The last checks the separate two-sided annihilator in the two-leaf corner, allowing all linear combinations, by integer unit pivots.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_leaf_cube_derivative.py > data/cartan-determinant-counterexample/2026-11-20-ordered-leaf-cube-derivative.json
```

SHA-256 `58a00f9f30e6aa3ab87032925a0a97a4245c72cf1aeb99585fea5cf705d0900e`.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_projective_annihilator.py > data/cartan-determinant-counterexample/2026-11-20-ordered-projective-annihilator.json
```

SHA-256 `d145c305f21f350ad7fd15325aa0b92fc9b3f3399f54908d7cf037f75e6ea2f7`.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_two_leaf_annihilators.py > data/cartan-determinant-counterexample/2026-11-20-ordered-two-leaf-annihilators.json
```

SHA-256 `22882b51581c35a3ed177a4b2ee8aa1f8490b0e5d1b3ba47b7ac56df519cb7bf`.
