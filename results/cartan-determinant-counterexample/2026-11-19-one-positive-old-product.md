# Incoming ranks after replacing two old leaf outputs and adding one positive product

Date: 2026-11-19T20:12:07+09:00
Agent: /root/dg (specialization), /root (integration and replay)
Status: verified-computationally for the indicated finite-field matrices.

On old arc 3→1 the [substitution](../../threads/cartan-determinant-counterexample/notes/2026-11-19-201207-substituting-one-old-product-that-detects-both-first-cuts.md) replaces two uncrossed old leaf outputs and adds an upper with exterior factors inducing isomorphisms on the two old first cuts. The [shared rank verifier](../../experiments/cartan-determinant-counterexample/verify_balanced_165.py) applies the altered products and extensions to the same five-sector comparison and the same [profile](../../experiments/cartan-determinant-counterexample/balanced_165_profile.json). The output records the three ranks at one simultaneous specialization over GF(256), the old-site indices and the two physical leaf copies. The degree-seven input has all 5680 columns independent.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_balanced_165.py --one-positive > data/cartan-determinant-counterexample/2026-11-19-one-positive-old-product.json
```
