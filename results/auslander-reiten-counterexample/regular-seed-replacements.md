# First regular Ext for replacements in the tensor seed

Date: 2026-10-10T05:26:27+09:00
Agent: /root
Status: verified-computationally for the nine rational cases below

The eight displayed replacements for the regular summand fail the seed's
regular-duality condition in degree one. This does not give an ARC example
smaller than 7708, or exclude other modules over the resulting algebras.

## Scope and mathematical encoding

Use the sixteen-dimensional rational algebra, modules N1,N2,N, and nine
choices of M defined in
[the proof note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-052508-regular-seed-replacement-obstructions.md).
The endomorphism algebra of M⊕N1⊕N2⊕N uses row-order multiplication.
Its distinguished right simple corresponds to N. The coefficient field
is Q with quantum parameter 2; paths multiply in traversal order.

The program computes native QPA radical and list approximations on dual
modules, then dualizes, takes kernels, and computes Hom spaces. The proof
note explains why these give the four first regular-Ext dimensions. It
does not construct a bound-quiver presentation of each endomorphism algebra
or compute higher regular Ext.

| M | dim M | dim End(M⊕N1⊕N2⊕N) | First regular Ext dimensions |
|---|---:|---:|---|
| Original regular module | 16 | 100 | (0,0,0,0) |
| Kernel of N1⊕N2→N | 12 | 97 | (1,1,1,1) |
| Omega N | 12 | 87 | (2,1,1,1) |
| Omega^(-1) N | 12 | 87 | (5,5,5,5) |
| R0/rad I | 13 | 99 | (4,4,4,4) |
| R0/soc I | 15 | 100 | (5,5,5,5) |
| R0/I_0 | 14 | 99 | (2,2,2,2) |
| R0/I_1 | 14 | 99 | (2,2,2,2) |
| R0/I_infinity | 14 | 99 | (2,2,2,2) |

The entries are ordered by the four projectives corresponding to
(M,N1,N2,N). No claim covers other line parameters or arbitrary replacements.

## Reproduction and local output

From the repository root:

```text
uv run python experiments/auslander-reiten-counterexample/check_regular_seed_replacements.py --output data/auslander-reiten-counterexample/regular-seed-replacements.json
```

- Program: [check_regular_seed_replacements.py](../../experiments/auslander-reiten-counterexample/check_regular_seed_replacements.py).
- Engine: Python QPA, the source-faithful Rust port; `qpa-rust` 0.1.0.
- Python: 3.12.11.
- Run completed: 2026-10-10T05:26:27+09:00; elapsed 18.68 seconds.
- Local output: `data/auslander-reiten-counterexample/regular-seed-replacements.json`.
- Output size: 1,569,294 bytes.
- SHA-256: `bd447e894ac60270a9399f0353069a9a7865afe87b2162d55a1db44a015fd02b`.

The JSON contains every input module, both approximation maps, the
cokernel map and middle kernel inclusion, Hom dimensions, and the resulting
Ext dimensions. Arrow actions are sparse rational entries. Every first
approximation is checked injective; each pair of consecutive maps composes
to zero. The program checks all displayed dimensions and the zero original
control. These are deterministic exact calculations, with no random sampling.
The timestamp and run time change on regeneration, so the byte hash does too.

No GAP computation was used. No independent mathematical audit is claimed.
