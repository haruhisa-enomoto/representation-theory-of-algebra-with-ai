# Cross-Ext certificate manifest

Date: 2026-10-27
Agent: /root/canonical_engineering; promoted by /root.
Status: verified-computationally at the finite scope below.

Program: [js_mixed_cone_cross_ext.py](../../experiments/commutative-auslander-reiten/js_mixed_cone_cross_ext.py), 10931 bytes, SHA256
`c0c1a45dde8c47f45e9e78e836dd11394267117dd9452894354c65d0ed3dd18c`.

Certificate: `data/commutative-auslander-reiten/js-mixed-cone-cross-ext.json`, 17663 bytes, SHA256
`aabe5a91e937bd3fc9c79ae0e1ff195b50fae4016bd8282bdd790b2526b1a581`.

Engine: qpa-rust 0.2.1, rationals. Native right-module operations over the
commutative quotient algebra; displayed presentation matrices act by columns.
The current-session qpa preflight passed.

Generation command:

```bash
uv run python experiments/commutative-auslander-reiten/js_mixed_cone_cross_ext.py --generate data/commutative-auslander-reiten/js-mixed-cone-cross-ext.json
```

The successful checked generation exited 0 in 81.761 seconds, with empty
stderr. Exact ranks completed by 8.739 seconds; most later time extracted the
native quotient representatives for Ext2(N,A). The bases are sparse.

Targeted standalone verification:

```bash
uv run python experiments/commutative-auslander-reiten/js_mixed_cone_cross_ext.py --verify data/commutative-auslander-reiten/js-mixed-cone-cross-ext.json
```

This exited 0 in 10.662 seconds with empty stderr. It reconstructs all algebra
and module input, finite complex identities, Hom ranks, and distinguished
classes; each saved cohomology basis is verified by native cycle and augmented
rank tests rather than recomputing quotient bases. No source file, earlier
experiment, or external saved native object is needed.

The negative control `negative-control.json` replaces the first saved Ext1(A,N)
representative with zero. The verifier exited 1 at the augmented-rank independence test, immediately
after the 9.236-second distinguished-class stage. The log records the intended
AssertionError; no unrelated exception occurred.

The certificate remains local and ignored by Git. The commands regenerate it without scratch files.

## Exact result

Let A=U_A⊗_D B be the unchanged 96-dimensional summand and N the changed 96-dimensional pure-cone summand at s=1 over the ring R of dimension 96. Both source parameters are two over Q.

| Direction | Hom dimensions in degrees 0–3 | Differential ranks | Ext¹ | Ext² |
|---|---|---|---:|---:|
| A to N | 192,192,192,192 | 59,64,64 | 69 | 64 |
| N to A | 384,768,1152,1536 | 251,448,640 | 69 | 64 |

All four sparse cohomology bases are saved. Coordinates concatenate the images of the ordered free generators in the native target-module basis. Verification checks every saved representative is a cycle, and verifies independence and spanning by adjoining it to the preceding image and comparing ranks. The two distinguished classes τ⊗h and τ⊗e₁ increase the corresponding boundary ranks from 59 to 60 and 251 to 252. Their mutual products are zero; the finite check verifies the first two comparison components. A full 69-by-69 product table is not computed.

The input ring, modules and exact resolutions are in [the pure-cone note](../../threads/commutative-auslander-reiten/notes/2026-10-27-155837-pure-cone-specializations-and-first-ext.md). The [two-sided torsion construction](../../threads/commutative-auslander-reiten/notes/2026-10-27-162644-two-sided-torsion-couplings.md) proves the comparison and zero-product identities in every degree separately. The [positive-filtration theorem](../../threads/commutative-auslander-reiten/notes/2026-10-27-162644-positive-filtered-mixed-obstruction.md) shows that the full cross first-Ext spaces remain positively filtered. Neither all-degree conclusion is inferred by sampling these ranks. No counterexample or independent mathematical audit is claimed.
