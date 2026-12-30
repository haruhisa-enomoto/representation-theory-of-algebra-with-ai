# Faithful open brick and nonbrick inverse translate

Date: 2026-09-05T10:27:52+09:00
Agent: codex
Status: verified-computationally over Q and F_2 for the explicit pair below

The computation verifies one pair of modules over
`A=k(1 --b--> 2, loop a at 2)/(a^4)`, separately over `Q` and `F_2`.
It uses right modules, row-vector matrices, and path multiplication in
traversal order. With `R=k[a]/(a^4)`, the pair is

```text
B=(span{1,a+f} subset R direct-sum kf), af=0;
X=(span{u,av,au+a^3v} subset Ru direct-sum Rv).
```

The generator matrices have integer entries and are included in the
verifier and output. The symbolic all-field proof, including geometric
openness, is in
[`the mathematical note`](../../threads/brick-semibrick-bicompact/notes/2026-09-05-102752-faithful-open-bricks-and-ar-translation.md).

## Reproduction manifest

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_faithful_open_brick_translate.py
```

Engine: QPA Rust port through its Python binding, distribution `qpa-rust`
version `0.1.0`; Python `3.12.11`. The session preflight passed. The
successful run was on 2026-09-05 at 10:26:56 +09:00. There is no random
input or candidate search.

Machine-readable certificate, local and ignored by Git:
`data/brick-semibrick-bicompact/faithful-open-brick-translate.json`.
The verifier regenerates it and fails if an expected invariant differs.

Expected values, identical over both recorded fields:

| Invariant | Value |
| --- | --- |
| Dimension vector of B | (2,5) |
| dim End(B) | 1 |
| dim ann(B) | 0 |
| dim Ext^1(B,B) | 1 |
| tau X isomorphic to B | true |
| tau^(-1)B isomorphic to X | true |
| Dimension vector of X | (3,8) |
| dim End(X) | 3 |
| dim rad End(X) | 2 |
| Square of rad End(X) is zero | true |
| Dimension of endomorphisms through projectives | 2 |
| Projective dimension of X | 1 |
| dim Ext^1(X,X) | 2 |
| Projective-cover dimension vector of X | (3,16) |
| First-syzygy dimension vector of X | (0,8) |

The computation checks these finite instances. Openness and the all-field
refutation of brick preservation are established by the separate proof.
