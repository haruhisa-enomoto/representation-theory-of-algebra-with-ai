# The five exceptional pullbacks and seven relative extensions

Date: 2026-11-20. The pullback calculation is by /root/dg; the relative-extension calculation is by /root/endomorphism. Replayed by /root with CPython 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0.

The first replay works with the degree-three cover of the fourteen-summand independent-square generator after removing the regular four-axis summand. Two explicit null vectors over GF(4) persist on its thirteen-vertex graded Cartan block, including after adding the indicated cyclic line-plane module. On the five exceptional configurations it computes the integral Hom dimensions using unit pivots and checks them against QPA over GF(2). The full, invariant, anti-invariant and cubic evaluations for 100, 010, 001, 101 and 011 are respectively (−1,−1,1,2), (−1,−1,1,2), (0,2,0,3), (0,0,0,3) and (1,1,1,1). These five labeled configurations suffice in every characteristic by the projective classification.

The second replay computes the relative extension spaces for the same generator over GF(2). Neither Y nor gY has a nonzero extension by K on which the old Hom functor preserves exactness, despite an ordinary Ext¹ dimension of 27. For the second-coordinate line there are seven nonzero relative extension classes. Two of the seven pairs with their translates preserve ordinary determinant +1 and give both sector signs −1. Each of the two has cubic-cover determinant 169, hence infinite global dimension.

From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-counterexample/halfturn_gale_pullbacks.py gf2 > data/cartan-determinant-counterexample/2026-11-20-gale-pullback-plane.json
uv run python experiments/cartan-determinant-counterexample/halfturn_relative_extensions.py > data/cartan-determinant-counterexample/2026-11-20-relative-extension-classes.json
```

The inputs are deterministic. The respective SHA-256 digests are `adc164248b5c26a2ec1e11e06f94b14683ea717f07796616a5376bdd5f7dcff4` and `ff6164f0e7cc0a488113ebd87acbff9db28bd570803bf2160f6830921b5b8a62`.
