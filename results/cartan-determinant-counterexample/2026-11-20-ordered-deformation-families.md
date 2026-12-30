# Smooth leaf deformations and four graded quotient families

Date: 2026-11-20T06:10:17+09:00
Agent: /root/dg, /root/transport, /root

The two deterministic replays use Python 3.12.11 and the standard library. Arrows have their original ordered labels; successive entries of a word are traversed from left to right. Each run starts from the four vertices and the 39 ordered labels and applies the four primitive substitutions. From the repository root run

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_leaf_diamond_family.py > data/cartan-determinant-counterexample/2026-11-20-ordered-leaf-diamond-family.json
uv run python experiments/cartan-determinant-counterexample/ordered_graded_socle_families.py > data/cartan-determinant-counterexample/2026-11-20-ordered-graded-socle-families.json
```

The first replay checks 604 critical overlaps and the linear constraints on 21,588 first-order coefficients. The 2,503-dimensional deformation has four independent radical products at each leaf. Their respective orders at zero are two and one. Full radical length at a nonzero parameter is nine. The integral ranks of the corner action on XC, in leaf-major order with intermediate vertices 2 and 3, are 2,4,0,6.

The second replay checks normalized tensor contractions, minors on the parameter line, and membership in the two normal-word quotients at the endpoints. For dimensions 63, 93, 103 and 115, the pairs of ordinary and fixed-sector determinants are (52,26), (−28,−14), (+1,−1) and (+1,−1). The two unit examples have singularity certificates in the form of simple Tor in all positive even degrees. The exact computations apply in every characteristic by unit elimination or the disjoint-support minor arguments in the evidence.

- `2026-11-20-ordered-leaf-diamond-family.json` has SHA-256 `8ea092941e2aaab8763dcd608bf1497df7343faf252f1709ad0b58ff9d4d351f`.
- `2026-11-20-ordered-graded-socle-families.json` has SHA-256 `d76ec6c6dfd29fc48028f8532fdba18a5aeee78a57ded96815a0271d054568e3`.
