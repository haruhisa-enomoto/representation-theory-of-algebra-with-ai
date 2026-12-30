# A reciprocal-arrow repair and the size of a smooth sextic extension

Date: 2026-11-20T06:20:41+09:00
Agent: /root/transport, /root

Both deterministic replays use Python 3.12.11 and the standard library. The [123-dimensional construction](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062041-a-signed-unit-without-reciprocal-primitive-zero-products.md) has two added diagonal dimensions per vertex, signs (+1,−1,−1) and no geometrically generic reciprocal primitive zero-product pair. Its bipartite bar lower bound gives exponential simple Tor. The flag specifying the construction restricts the first command to this additional family.

The second command checks the [dimension bound](../../threads/cartan-determinant-counterexample/notes/2026-11-20-062041-directed-triangle-returns-and-a-lower-bound-for-sextic-extensions.md). It enumerates nonnegative integral Peirce increments of total at most 39 over the same 93-dimensional sextic base. After the reciprocal, triangle and folded determinant tests, the surviving counts at increments 24 through 39 are 0, 0, 0, 0, 0, 3, 5, 3, 13, 11, 52, 20, 61, 48, 142, 94. For every remaining profile the JSON records an arrow mask, positive rational test parameter and a nonnegative nonzero integer vector. The comparison matrix sends the vector into the nonpositive orthant. These 452 checks exclude finite global dimension in every characteristic, even when products in the extension are inhomogeneous. The bound on total dimension is 133.

Run from the repository root.

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_graded_socle_families.py --tight-diagonals > data/cartan-determinant-counterexample/2026-11-20-ordered-tight-diagonal-quotient.json
uv run python experiments/cartan-determinant-counterexample/ordered_sextic_extension_bound.py > data/cartan-determinant-counterexample/2026-11-20-ordered-sextic-extension-bound.json
```

- `2026-11-20-ordered-tight-diagonal-quotient.json` has SHA-256 `4ad1df152e98affcad4b7694563f16ead358c5806b215c8b2ef02d490569177f`.
- `2026-11-20-ordered-sextic-extension-bound.json` has SHA-256 `e6bc3118a2d63b6d08a5690592c7f25fbff1e9fcb680a95ee285c72f30cd2fc4`.
