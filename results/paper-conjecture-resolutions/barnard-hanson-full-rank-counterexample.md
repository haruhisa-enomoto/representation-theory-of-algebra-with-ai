# Computation: Barnard--Hanson full-rank semibrick counterexample

Date: 2026-08-17T20:24:49+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

For the radical-square-zero diamond algebra

```text
A=k(0->1,0->2,1->3,2->3)/(all length-two paths),
```

verify that the four arrow modules form a full-rank semibrick pair which is
not a two-term simple-minded collection.  The exact computation is run over
`Q`, `GF(2)`, and `GF(5)`.  The accompanying mathematical proof establishes
the counterexample over every field.

## Conventions and encoding

- Right modules.
- Vertices are ordered `(0,1,2,3)`.
- Paths multiply left-to-right; the relations are `ac=0=bd`.
- `D=([0->1],[0->2])` and `U=([1->3],[2->3])`.
- Each module is encoded by its dimension vector and integral arrow matrices.

## Implementation

- Program:
  `experiments/paper-conjecture-resolutions/verify-barnard-hanson-full-rank-counterexample.py`
- Backend: repository `qpa` Python binding; QPA preflight passed at incidental
  Rust-port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Exact command from the repository root:

  ```text
  UV_CACHE_DIR=/tmp/uv-cache-paper-conj uv run python experiments/paper-conjecture-resolutions/verify-barnard-hanson-full-rank-counterexample.py
  ```

- Deterministic; no seed or randomized choice.

## Output

- Local ignored certificate:
  `data/paper-conjecture-resolutions/barnard-hanson-full-rank-counterexample.json`
- Verifier:
  [`verify-barnard-hanson-full-rank-counterexample.py`](../../experiments/paper-conjecture-resolutions/verify-barnard-hanson-full-rank-counterexample.py)
- Decisive invariants over each recorded field:

  ```text
  dim A = 8
  indecomposable modules = 10
  support-tau-tilting states = 42
  full-rank semibrick pairs = 43
  full-rank pairs not two-term simple-minded = 1
  ```

  The unique exceptional pair is the certified `D disjoint-union U[1]`.
  The verifier also checks

  ```text
  Hom(Di,Dj)=delta_ij,
  Hom(Ui,Uj)=delta_ij,
  Hom(Di,Uj)=0=Ext^1(Di,Uj),
  Hom(P0,Uj)=0.
  ```

  Over `GF(2)` and `GF(5)`, AR knitting within the same QPA engine separately
  recovers the full ten-module catalog.

## Result

The computation verifies the exact counterexample over `Q`, `GF(2)`, and
`GF(5)`.  It is supporting evidence rather than the source of unrestricted
field scope; the field-independent proof is in
[`2026-08-17-202449-barnard-hanson-full-rank-counterexample.md`](../../threads/paper-conjecture-resolutions/notes/2026-08-17-202449-barnard-hanson-full-rank-counterexample.md).

## Canonical implications

Barnard--Hanson's formal conjecture at arXiv:2010.08645v3, TeX lines
2408--2415, and the stronger full-rank expectation immediately preceding it
are false.
