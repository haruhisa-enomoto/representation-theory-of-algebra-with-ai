# Balanced cyclic input over a three-simple algebra

Date: 2026-10-07T19:37:38+09:00
Agent: /root
Status: verified-computationally for eight ordered pairs and one full
projective resolution; the all-pair transfer is proved in the linked note.

Over GF(17), q=2, the program constructs the 114-dimensional directed
algebra B with three vertices, eleven arrows in each layer, and 32
quadratic relations described in the
[proof note](../../threads/boundedness-counterexample/notes/2026-10-07-193738-endomorphism-action-obstruction-and-balanced-input.md).
It encodes eight projectives from the p-corner of an 88-dimensional
algebra C. Every encoded module V_i has dimension vector (9,9,9).
The matrix constructor checks the defining relations.

For each j=0,...,7, QPA computed

    dim Hom_B(V_0,V_j)=1,
    dim Ext¹_B(V_0,V_j)=0,
    dim Ext²_B(V_0,V_j)=1052.

Ext² is computed as Ext¹ of the first syzygy. The full minimal
projective resolution of V_0 has successive dimension vectors

    (9,99,801), (0,90,990), (0,0,198), (0,0,0).

The simple modules have projective dimensions 2,1,0. Thus the
higher degrees vanish. The simultaneous rotation of all colour
indices, explicitly proved in the note, transfers these eight pairs
to all 64 ordered pairs and the resolution to all eight modules.
The other 56 pairs were not independently recomputed.

The direct sum has endomorphism algebra R_8. Its underlying left
R_8-module is three copies of R_8⊕R_8/rad R_8, so it has infinite
left projective dimension. The note proves the same failure of
perfection on every cyclic full corner of size at least two.
That statement is a symbolic deduction from the construction, not
a further QPA calculation.

The family is not self-orthogonal: every pair has the stated nonzero
second Ext. No counterexample is claimed.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/boundedness-counterexample/cyclic-eight-balanced-encoding.py \
  --output data/boundedness-counterexample/cyclic-eight-balanced-encoding.json
```

Backend: qpa-rust 0.1.0 through its Python binding; Python 3.12.11.
Right modules, row action, and path products in traversal order.
All inputs are deterministic. The run completed on 2026-10-07 in
about 289 seconds; the exact completion timestamp, eight records,
resolution, and all module matrices are in the local JSON.
Preflight and all assertions passed. The output was promoted from
scratch without rerunning the computation. The displayed data path
is local and Git-ignored.
