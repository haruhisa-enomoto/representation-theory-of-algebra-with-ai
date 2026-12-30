# Verification of a projective CHZ obstruction

Date: 2026-09-05T12:52:32+09:00
Agent: Codex (GPT-6)

Status: verified-computationally over GF(2) and GF(3). The
[mathematical proof](../../threads/ringel-brick-chain-filtrations/notes/2026-09-05-125232-relative-ext3-and-a-projective-chz-obstruction.md)
establishes the field-independent result and supplies the complete list of
seven indecomposables used by the verifier.

Engine: QPA Rust Python binding, package `qpa-rust` version 0.1.0.
The session's `qpa` preflight passed. All algebra, module, Hom, trace,
kernel, cokernel, reject, and resolution computations use this engine.
Python handles certificate input and assertions.

Conventions: finite-dimensional right modules, row-vector actions,
traversal-order paths. The algebra is
`k(1 --a--> 2 --b--> 3 --c--> 4)/(ab,bc)` of dimension seven. The
certificate records the quiver, torsion and torsion-free indecomposables,
sequence terms, and expected trace and resolution dimension vectors.

Local certificate:
`data/paper-conjecture-resolutions/hrs-ext3-obstruction.json`.
It is ignored by Git. The tracked verifier and proof specify the entire
witness and its expected invariants without relying on this file's availability.

Exact command:

```bash
uv run python experiments/paper-conjecture-resolutions/verify_hrs_ext3_obstruction.py --certificate data/paper-conjecture-resolutions/hrs-ext3-obstruction.json
```

Both fields passed every check:

- The simple projective dimensions are `[3,2,1,0]`.
- `T=add(S1,S3,P1)` and `F=add(S2,S4,P3)` are Hom-orthogonal and give
  torsion sequences for all seven indecomposables.
- The F-traces of `P1,P2,P3,P4` are `S2,S3,P3,P4`. Their quotients
  `S1,S2,0,0` all embed into finite sums of the T-generator.
- The sequence `0 -> S4 -> P3 -> P2 -> P1 -> S1 -> 0` is exact.
- The minimal projective resolution of S1 has terms `P1,P2,P3,P4,0`.
  Applying Hom(-,S4) gives dimensions `[0,1,0]` in degrees 2,3,4,
  certifying a one-dimensional Ext3 group and the nonzero resolution class.
- The middle module P2 is projective. The Hom spaces on either side of it
  have the dimensions used in the proof that every CHZ candidate retains
  the nonzero component.

The trace test passing is not reported as HRS equivalence. Non-equivalence
is proved by the unavoidable class in the note, and also follows from
Aoki's criterion since the torsion-simple set `{1,3}` violates `2->3`.
