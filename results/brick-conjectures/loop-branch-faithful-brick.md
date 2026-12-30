# A faithful finite-type brick with nonsimple top and socle

Date: 2026-10-04T16:38:06+09:00
Agent: /root/brick_nogap_search (certificate), Codex /root (construction and integration)
Status: verified-computationally over F₅; scalar extension gives the same
census over its algebraic closure as explained in the mathematical note.

[Mathematical note](../../threads/brick-conjectures/notes/2026-10-04-163806-faithful-bricks-with-nonsimple-top-and-socle.md). This example excludes a proposed reduction
of the residual no-gap case to representation-directed algebras.

## Input and verified scope

The algebra has vertices 0,1,2,3, arrows x:0→0, u:1→0, v:2→0, w:1→3,
and traversal-order relations x²=vx=0. It has dimension nine. Modules
are right modules with row actions. The faithful brick has dimensions
(2,1,1,1), with x=[[0,1],[0,0]], u=[[1,0]], v=[[0,1]], w=[[1]].

The saved complete census contains 57 indecomposables, including 17 bricks
with dimensions exactly 1 through 7. Replay verifies all End/rad dimensions
are one, pairwise nonisomorphism, all projective/injective/simple seeds,
and closure under every irreducible predecessor and successor.
It verifies the candidate's End dimension one and zero annihilator,
top vector (0,1,1,0), and socle vector (1,0,0,1).
The loop-only projective P₀ is indecomposable with End dimension two and
radical End dimension one. Hence the algebra is not representation-directed
and its indecomposables are not all bricks. No dimension gap is present.

## Certificate and regeneration

Program: [verify_loop_branch_faithful_brick.py](../../experiments/brick-conjectures/verify_loop_branch_faithful_brick.py).
Local ignored certificate: `data/brick-conjectures/loop-branch-faithful-brick.certificate.json`.
SHA-256: `2515bfc7ae6ca7bf89aa8b719337ede3d1f9d0de3662ec4f40608ddf8e76cc71`.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_loop_branch_faithful_brick.py --generate --output data/brick-conjectures/loop-branch-faithful-brick.certificate.json
uv run python experiments/brick-conjectures/verify_loop_branch_faithful_brick.py --verify data/brick-conjectures/loop-branch-faithful-brick.certificate.json
```

Generation closes the AR queue without a cap; replay checks the fixed census
and does not discover a new one. The original guarded diagnostic exhausted
at 57, and generation and replay both passed. Timestamp metadata may change
the byte hash on regeneration. Backend: qpa-rust 0.1.0
Python binding, F₅, deterministic inputs with no random seed. No shared
engine or library was modified. Certificate replay is not an independent
mathematical audit. No characteristic other than five is certified here.
