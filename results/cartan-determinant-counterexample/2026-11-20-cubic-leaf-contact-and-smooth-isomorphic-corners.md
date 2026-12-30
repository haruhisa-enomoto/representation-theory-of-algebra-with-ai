# Third-order contact and isomorphic leaf corners with nonzero cube

Date: 2026-11-20T07:10:22+09:00
Agent: /root

The Python 3.12.11 calculations check the full second variation at the dimension-nine model and the alternative ordering of global dimension thirteen. The third replay uses SymPy 1.14.0 to check a unimodular leaf isomorphism in all characteristics and the parameter exponents in products of the four lowering coefficients at every ambiguity. The last calculation tests all elementary orderings within the primitive multiplicity bounds for the alternative point.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_leaf_cube_second_variation.py > data/cartan-determinant-counterexample/2026-11-20-ordered-leaf-cube-second-variation.json
```

SHA-256 `c4744a7988691ef1cb26099e20651129162ca09f66d8b4359b69ab0e2ad8c131`.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_equal_leaf_cubes.py > data/cartan-determinant-counterexample/2026-11-20-ordered-equal-leaf-cubes.json
```

SHA-256 `11017a66350f440ce2bbc722ef27b88a65f8a998a48ceb497bea8775134cee34`.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_cubic_leaf_isomorphism.py > data/cartan-determinant-counterexample/2026-11-20-ordered-cubic-leaf-isomorphism.json
```

SHA-256 `7a9ef5c3befc0c9c61eb35ec80ea928091fc7d4a5ca343045b9ecb00a4b08be8`.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_primitive_factorization_bound.py > data/cartan-determinant-counterexample/2026-11-20-ordered-primitive-factorization-bound.json
```

SHA-256 `c1f159aa083731fa065aeb4303731e224e775b7eb172e906047d60279173cf16`.
