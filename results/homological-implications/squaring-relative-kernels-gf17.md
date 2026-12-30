# Two relative kernels for the squaring family over GF(17)

Date: 2026-09-10T21:40:31+09:00
Agent: /root
Status: verified-computationally in the exact finite scope below

The Rust QPA Python binding 0.1.0, Python 3.12.11, computes over GF(17). Paper LEFT A-modules are encoded as RIGHT A^op-modules, using traversal-order paths and row-vector arrow actions. The opposite presentation is aa=ba=bb=bc=cc=0, ca=ab, cb=ac, with all cubic paths zero. The original algebra has basis 1,a,b,c,w0,w1 and only nonzero radical products ac=ba=w0, bc=ca=w1. The three-dimensional module M_t has first arrow rows (0,t,0), (0,1,t), (0,0,1), and other rows zero.

The session's qpa preflight passed. Exact reproduction command:

```sh
uv run python experiments/homological-implications/verify_squaring_relative_kernels_gf17.py --out data/homological-implications/squaring-relative-kernels/gf17.json
```

The experiment uses generator order A, DA, M_1 and computes two actual right add(G) approximations for t=16,4,2,3,0. These approximations need not be minimal. At each kernel K it computes the rank of soc(K)->K/rad(K), which equals the multiplicity of the simple direct summand over this split local algebra.

| Parameter | First source / kernel | Second source / kernel | Simple multiplicity in second kernel |
|---|---:|---:|---:|
| 16 = -1 | 21 / 18 | 90 / 72 | 4 |
| 4, 2, 3, 0 (each) | 18 / 15 | 66 / 51 | 3 |

The first kernel has simple multiplicity zero in all five cases. Every asserted finite check passed. The output is gf17.json; the verifier is [the experiment](../../experiments/homological-implications/verify_squaring_relative_kernels_gf17.py).

This is a finite verification of the pattern that suggested the [symbolic theorem](../../threads/homological-implications/notes/2026-09-10-214031-finite-endomorphism-enlargements-retain-infinite-projective-dimension.md). Infinite projective dimension and the all-field, arbitrary-finite-generator-family scope come from that theorem's explicit maps and integral Cartan obstruction, not from extrapolation of these two steps. The theorem has independent full audits. No GAP process was launched.
