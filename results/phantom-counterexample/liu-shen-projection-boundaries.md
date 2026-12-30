# Liu--Shen projection calculations

Date: 2026-09-25T12:49:15+09:00
Agent: codex /root

The exact rational computation verifies the finite inputs to the
[projection and deformation arguments](../../threads/phantom-counterexample/notes/2026-09-25-124915-liu-shen-projection-boundaries.md).
It is not a named-conjecture counterexample.

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/phantom-counterexample/verify_liu_shen_projection_boundaries.py
```

Backend: the source-faithful QPA Rust engine through `qpa-rust` 0.1.0's
Python binding. Field: Q. The source is Liu--Shen, arXiv:2609.27191v1.
The verifier embeds the mathematical input, so it does not require the
local reference archive or execute the paper's ancillary code.

The paper's left modules use column matrices. The verifier uses their
transposes as QPA right row representations with paths in traversal
order; paper b_j a_i becomes QPA a_i*b_j. Ext^2 is computed as
Ext^1 of the first syzygy. All module operations use QPA.

The complete run passed, verifying 59 ordered Hom/Ext triples, algebra
dimension 25, simple projective dimensions (2,1,0), and the indicated
cokernel isomorphism. The proved projection formulas then give:

| Input | Projected self-Hom dimensions in degrees 0,1,2,3 |
|---|---|
| S_1 | 1,31,100,70 |
| S_2 | 1,78,287,210 |
| S_3=P_3 | 1,19,53,35 |
| P_1 | 1,391,1020,630 |
| P_2 | 1,118,327,210 |
| H and C | 1,5,9,5 |

The weight-zero third-self-Hom dimensions for projected S_1,S_2,S_3
are (20,52,11); the weight-zero first-self-Hom dimension for projected H
is 2. These are arithmetic consequences of the graded Euler formula and
the purity checks, not a substitute for the degeneration proof in the note.

The machine-readable certificate is
`data/phantom-counterexample/liu-shen-projection-boundaries.json`.
It is local and untracked, and the command above regenerates it. It records
the backend version, conventions, all checked Ext dimensions, the derived
profiles, and the graded characters. Characteristic-zero extension of the
rational checks and all statements about infinitely many objects, common
shifts, deformations, or regradings come from the linked proofs.
