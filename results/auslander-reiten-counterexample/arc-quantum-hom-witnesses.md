# Natural Hom-module ARC tests over the 19- and 35-dimensional algebras

Date: 2026-10-13
Agent: OpenAI coding agent; constructing subagent `/root/char_p`
Status: verified-computationally over Q for the fourteen exceptional modules;
proved/agent for the all-integer reduction in the linked note

Put B=Q<x,y,z>/(x^2,y^2,z^2,yx+2xy,zx+4xz,zy+2yz),
M_t=B/(x+2^t y+4^t z)B, G_I=B direct-sum (direct sum of M_i for i in I),
and E_I=End_B(G_I). The tested generators have I={0} or I={0,1}, giving
dimensions 19 and 35. Write C_t=Hom_B(G_I,M_t) and H_t=Hom_B(M_t,G_I).
With native composition order, C_t is right E_I^op and H_t is right E_I;
their duals are on the opposite sides.

None of these four families supplies an ARC witness for any integer t.
Outside the exceptional indices a two-dimensional space injects into self-Ext^1. Six raw Hom modules at summand indices are projective.
The remaining fourteen nonprojective modules have the following first
nonzero regular-target Ext. Coordinates index (B,M0) or (B,M0,M1).

| I | Module | Dimension vector | First degree | Regular Ext vector |
|---|---|---|---:|---|
| {0} | C_(-1) | (4,3) | 2 | (0,3) |
| {0} | D C_(-1) | (4,3) | 2 | (0,1) |
| {0} | H_1 | (4,3) | 2 | (0,3) |
| {0} | D H_1 | (4,3) | 2 | (0,1) |
| {0} | D C_0 | (4,3) | 4 | (0,3) |
| {0} | D H_0 | (4,3) | 4 | (0,3) |
| {0,1} | C_(-1) | (4,3,2) | 3 | (0,0,4) |
| {0,1} | D C_(-1) | (4,3,2) | 1 | (0,0,1) |
| {0,1} | H_2 | (4,2,3) | 3 | (0,4,0) |
| {0,1} | D H_2 | (4,2,3) | 1 | (0,1,0) |
| {0,1} | D C_0 | (4,3,3) | 2 | (0,0,1) |
| {0,1} | D C_1 | (4,2,3) | 5 | (0,4,0) |
| {0,1} | D H_0 | (4,3,2) | 5 | (0,0,4) |
| {0,1} | D H_1 | (4,3,3) | 2 | (0,1,0) |

Every evaluated self-Ext entry is zero; this is only a finite observation.
The positive regular Ext entries already exclude ARC and require no
extrapolation. Neither Gorensteinness nor Gorenstein-projectivity is assumed.

## Reproduction

Program: [check_arc_quantum_hom_witnesses.py](../../experiments/auslander-reiten-counterexample/check_arc_quantum_hom_witnesses.py).
Backend: Python 3.12.11, native `qpa-rust` 0.2.1, exact Q, right modules,
row actions and traversal-order paths. All inputs are generated from the
displayed rational presentation. No local input artifact is required.

The program constructs the native endomorphism algebra and extracts an
arrow complement to radical squared, retaining native arrow maps. Every
relation is checked in the native multiplication table, and the quotient
dimension agrees with the full Hom dimension, certifying presentation
completeness. Hom bases and coefficients of native compositions give the
candidate matrices; checked native constructors verify their relations.
Native projectivity, syzygy and batched Ext routines supply the table.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_arc_quantum_hom_witnesses.py \
  --indices 0 --output-dir data/auslander-reiten-counterexample/arc-quantum-hom-witnesses
uv run python experiments/auslander-reiten-counterexample/check_arc_quantum_hom_witnesses.py \
  --indices 0 1 --output-dir data/auslander-reiten-counterexample/arc-quantum-hom-witnesses
```

The local ignored outputs are `hom-witnesses-0.jsonl` and
`hom-witnesses-0-1.jsonl` under that directory. They record setup metadata,
complete-presentation dimensions, theoretical pruning labels, all twenty
constructed modules including the six projectives, and every computed Ext
row. Both default runs terminate with `type: done` and assert an explicit
regular-Ext obstruction for each nonprojective case. They take less than
two seconds in total. This is not an independent engine or proof audit.
