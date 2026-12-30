# Computation: projective cancellation in the current Tachikawa II bimodule

Date: 2026-10-09T10:58:49+09:00
Agent: /root
Status: verified-computationally, for the finite module calculations below

## Question and scope

Compute four right modules over the 200-dimensional rational core E that
represent the left tops of the bimodule I[−2]. Determine their projective
parts, the relevant simple summands of their minimal cosyzygies, and the tops
of universal extensions by two copies of the corresponding simple.

These finite results support the [bimodule minimality argument](../../threads/auslander-reiten-counterexample/notes/2026-10-09-105849-tachikawa-ii-minimality-obstructions.md).
The large bimodule F, final algebra, and all-degree counterexample assertion
are not computed here. Dimension consequences for those objects are deductions
in the note, not direct matrix calculations.

## Conventions and encoding

The field is Q. Use QPA right modules, traversal-order paths, and core vertex
order ee, ef, fe, ff. The input is the presentation in
`data/auslander-reiten-counterexample/tensor-first-core.json`.
Its first twelve arrows and first twenty-one relations give B=C⊗C; all
thirteen arrows and twenty-six relations give E.

For each right B-simple, induce differential 6 of its minimal projective
resolution to E. Take the cokernel and then three minimal injective
cosyzygies. The certificate stores the four resulting action matrices.
The standalone verifier reconstructs these as checked E-modules, confirms
projective-freeness by taking a minimal cosyzygy followed by a minimal syzygy,
and checks the socle-to-top map and universal-extension top.

The high-level QPA projective-matrix converter rejects certain nonunit
coefficients. The port documents this as its preserved source bug in
`QPA_rust_python/crates/qpa-gbnp/src/module/projectives.rs`, in
`element_in_v_a_as_element_in_indec_proj`. The generator instead uses QPA
module action on projective generators and `hom_from_projective`. No GAP
fallback or replacement module engine is used.

## Implementation and reproduction

Program: [check_tachikawa_bimodule_minimality.py](../../experiments/auslander-reiten-counterexample/check_tachikawa_bimodule_minimality.py).
Backend: Python QPA, distribution `qpa-rust` 0.1.0; Python 3.12.11.
All coefficients are exact rationals. No random choices are used.

If the predecessor data is absent, first regenerate it:

```bash
uv run python experiments/auslander-reiten-counterexample/check_tensor_first_core.py --output data/auslander-reiten-counterexample/tensor-first-core.json
```

Regenerate the four modules and all checks:

```bash
uv run python experiments/auslander-reiten-counterexample/check_tachikawa_bimodule_minimality.py --generate --output data/auslander-reiten-counterexample/tachikawa-bimodule-minimality.json
```

Verify the saved modules and finite conclusions without repeating their
resolution construction:

```bash
uv run python experiments/auslander-reiten-counterexample/check_tachikawa_bimodule_minimality.py --verify --output data/auslander-reiten-counterexample/tachikawa-bimodule-minimality.json
```

The initial run assembled the four completed resolution calculations with
`--collect-rows .research-scratch/auslander-reiten-counterexample/2026-10-09-minimize-ii`,
and performed the same verification checks before writing the certificate.
The scratch rows are not required by either durable reproduction command.
The row construction took approximately 448, 93, 97, and 31 seconds,
respectively, in this run; timings are not evidence invariants.

## Output and decisive invariants

Local, untracked artifact:
`data/auslander-reiten-counterexample/tachikawa-bimodule-minimality.json`.
It records the input hash, versions, module matrices, cosyzygy dimensions,
finite checks, and separately labeled dimension consequences.

The four final dimension vectors are

    (66,40,40,24), (48,34,32,24), (48,32,34,24), (48,32,32,18).

Their tops are

    (3,2,2,1), (2,1,1,2), (2,1,1,2), (1,2,2,0),

and their socles are

    (2,1,1,1), (1,2,1,2), (1,1,2,2), (1,2,2,0).

All four are projective-free. In row i, the corresponding minimal cosyzygy
has no simple S_i direct summand. The dimensions of Hom(S_i,Y_i) are
1,2,2,1. Each universal extension by S_i² has top equal to top G_i⊕S_i².

The proof's arithmetic consequences are

    dim V_3=29648,  dim F=30048,  dim A_II=60896,
    dim Omega_R F=60896,  dim Omega_R^(−1)F≥31072.

No unrestricted Ext vanishing is inferred from these computations. The
claim that every F in the specified extension family is projective-free
uses the mathematical lemmas in the linked note.
