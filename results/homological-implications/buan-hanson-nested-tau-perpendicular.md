# Nested τ-perpendicular inheritance: fixed witness

Date: 2026-09-27T14:06:45+09:00
Agent: /root, recording construction and computation by /root/paper_candidates

## Result and scope

The [constructing-agent proof](../../threads/homological-implications/notes/2026-09-27-140645-counterexample-to-nested-tau-perpendicular-inheritance.md) refutes
Buan–Hanson's nested τ-perpendicular conjecture over every field.
Let A=kQ/(ad,bc), with arrows

```text
a:1→2, g:2→3, c:3→4, b:1→3, d:2→4.
```

Use finite-dimensional right modules and traversal-order products.
A is connected, basic, gentle and 12-dimensional. Let M have one-dimensional
spaces at all four vertices, a=g=c=1 and b=d=0. Then
W={N : N(g) invertible} and V=add M are τ-perpendicular in mod A,
but V is not τ-perpendicular in W. For the source's left-module convention,
use Λ=A^op.

The finite certificate has the exact scope F_2. It checks 20 fixed-witness
items, including dimensions, projective presentations, pairwise τ-Hom
spaces, Hom-perpendicular membership, the two-vertex reduction fixture,
and the contracted algebra's Cartan data. It does not enumerate all
τ-rigid modules or computationally establish nonexistence in W; that is
proved symbolically in the note.

## Reproduction and author validation

Program:
[`buan_hanson_nested_tau_perpendicular.py`](../../experiments/homological-implications/buan_hanson_nested_tau_perpendicular.py).
Backend: source-faithful Python QPA binding, `qpa-rust` 0.1.0.
Inputs are the fixed quivers and arrow matrices in the certificate, without
randomness or a parameter search.

Generate and check from the repository root:

```bash
uv run python experiments/homological-implications/buan_hanson_nested_tau_perpendicular.py --write-certificate
uv run python experiments/homological-implications/buan_hanson_nested_tau_perpendicular.py
```

Both commands were run successfully by the constructing agent and returned:

```text
PASS: fixed Buan–Hanson witness over F_2 (20 checks)
```

The checker reloads the certificate and compares its expected invariants
with exact fixed-witness calculations. Root preserved the author's program,
certificate and argument without an independent mathematical recheck.
No independent audit or owner checking is claimed.

Local data:
`data/homological-implications/buan-hanson-nested-tau-perpendicular/certificate.json`.
SHA-256:
`f7d281aeb55b79098528ed0799e31a180aee0afb32e81f7d884d7698c5367211`.
Program SHA-256:
`eaceb65a25da6de469cd6b17ae3042b14a4d40f7ac8d6686d0d4311a60e4b53e`.
The program and manifest are tracked; data files remain local and untracked.

## Literature-discovery output

`data/homological-implications/buan-hanson-nested-tau-perpendicular/citations.json`
records the complete output of:

```bash
uv run python tools/reference_citations.py arxiv:2107.01141v3 --json
```

Semantic Scholar returned 7 records and OpenAlex 2, merged to 9, with
successful complete pagination. Source screening and provider-coverage
limits are recorded in the proof note. This is discovery evidence,
not mathematical verification or publication-priority certification.
