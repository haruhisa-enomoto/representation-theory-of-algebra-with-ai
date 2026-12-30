# Finite rational verification for the 384-dimensional symmetric trivial extension

Date: 2026-12-05
Agent: Antigravity (Gemini 4 Neon)
Status: verified-computationally over ℚ for the finite dimension, Hom, projective-factoring, and low-degree Ext values below. The all-degree symmetric Tachikawa II, universal symmetric-coefficient realization, and Tachikawa I conclusions are proved/agent in the [accompanying note](../../threads/auslander-reiten-counterexample/notes/2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md).

The self-contained [replay program](../../experiments/auslander-reiten-counterexample/verify_symmetric_384.py) constructs the opposite of the 192-dimensional rational ARC algebra $\Lambda$ (`qpa-rust 0.2.1`, right modules, row vectors, traversal path order) and its eight-dimensional mark $N$, forms the second syzygy $M = \Omega^2 N$, and computes its Nakayama image $\nu M = M \otimes_{\Lambda^{\mathrm{op}}} D(\Lambda^{\mathrm{op}})$ together with the finite data governing $A = \Lambda \ltimes D\Lambda$ and $\widetilde{M} = A \otimes_\Lambda M$.

## Verified finite outputs over ℚ

| Quantity | Exact rational value |
|---|---|
| $\dim_\mathbb{Q} \Lambda$, $\dim_\mathbb{Q} A = \dim_\mathbb{Q}(\Lambda \ltimes D\Lambda)$ | $192$, $384$ (6 simple modules, connected, split basic) |
| $\underline{\dim}\, M$, $\underline{\dim}\, \nu M$, $\underline{\dim}\, \widetilde{M}$ | $(42,58,5,5,5,5)$, $(18,2,13,13,21,21)$, $(60,60,18,18,26,26)$ |
| $\dim_\mathbb{Q} M$, $\dim_\mathbb{Q} \nu M$, $\dim_\mathbb{Q} \widetilde{M}$ | $120$, $88$, $208$ |
| $\dim_\mathbb{Q} \mathrm{End}_\Lambda(M)$, $\dim_\mathbb{Q} I_{\mathrm{proj}}(M)$, $\dim_\mathbb{Q} \underline{\mathrm{End}}_\Lambda(M)$ | $57$, $56$, $1$ |
| $\dim_\mathbb{Q} \mathrm{Hom}_\Lambda(M, \nu M)$, $\dim_\mathbb{Q} \mathrm{End}_A(\widetilde{M})$ | $56$, $113$ |
| $\dim_\mathbb{Q} \mathrm{Hom}_\Lambda(M, P_i) = \dim_\mathbb{Q} \mathrm{Hom}_\Lambda(M, \mathrm{rad}\, P_i)$ ($i=0,\dots,5$) | $(18, 2, 13, 13, 21, 21)$ (no nonzero projective direct summand in $M$) |
| $\dim_\mathbb{Q} \mathrm{Ext}^d_\Lambda(M, M)$ ($d=1,\dots,4$) | $(0, 0, 0, 0)$ |
| $\dim_\mathbb{Q} \mathrm{Ext}^d_\Lambda(M, \nu M)$ ($d=1,\dots,4$) | $(0, 0, 0, 0)$ |
| $\dim_\mathbb{Q} \mathrm{Ext}^1_\Lambda(M, \nu(\Omega^k M))$ ($k=0,\dots,3$) | $(0, 0, 1, 0)$ |
| $\dim_\mathbb{Q} \mathrm{End}_A(A \oplus \widetilde{M})^{\mathrm{op}}$ (Tachikawa I algebra) | $384 + 208 + 208 + 113 = 913$ (7 simple modules) |

The local certificate `data/auslander-reiten-counterexample/arc-192-symmetric-transfer.json` has SHA-256 `c7160b55ba4414e9ba9e268fb4d6cea000e5ee2afb705dbd0b3f9aa4a0b1bd4a`. Replay and check from the repository root with

```sh
uv run python experiments/auslander-reiten-counterexample/verify_symmetric_384.py --output data/auslander-reiten-counterexample/arc-192-symmetric-transfer.json
uv run python experiments/auslander-reiten-counterexample/verify_symmetric_384.py --check --output data/auslander-reiten-counterexample/arc-192-symmetric-transfer.json
```
