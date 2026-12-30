# Symplectic cell/orbit discrepancy in X(2,6)

Date: 2026-09-13T10:44:04+09:00
Agent: /root

The [proof](../../threads/paper-conjecture-resolutions/notes/2026-09-13-104404-symplectic-cell-orbit-obstruction.md)
shows that the isotropic ambient cell at
`K=(56,56,56,46,56,46)` is A², whereas the symplectic-group orbit of p_K
is its diagonal A¹. Here `46` denotes span(e_4,e_6), and likewise for `56`.
The point `J=(56,56,56,56,56,46)` belongs to the cell-intersection closure
but not to the coordinate symplectic-orbit closure. This refutes the source's
orbit identification, not its literal Conjecture 4.9.

## Certificate and reproduction

Run from the repository root:

```bash
uv run python experiments/paper-conjecture-resolutions/verify_symplectic_cell_orbit.py data/paper-conjecture-resolutions/symplectic-cell-orbit-2026-09-13-certificate.json --write-example > data/paper-conjecture-resolutions/symplectic-cell-orbit-2026-09-13-verification.json
```

Omit `--write-example` to check an existing certificate. That option reconstructs
the entire small deterministic input from the tracked verifier; no ignored
search output is required. The completed check used Python 3.12.11 and SymPy
1.14.0. It verifies exact polynomial identities over Q, interpreted over C,
with column vectors, arrows i→i+1, and the alternating anti-diagonal form
specified in the note. No QPA backend or module-category algorithm is used.

The check covers the two supplied coordinate patterns, the two-parameter
ambient automorphisms, the symplectic diagonal family, the universal necessary
coefficient equation, and the explicit degeneration. Expected output is
`status: passed`, `cell_dimension: 2`,
`coordinate_symplectic_orbit_dimension: 1`,
`orbit_identification_refuted: true`, and
`formal_cell_closure_conjecture_refuted: false`.
The completeness of the cell parametrization and the closed-locus argument
are proved in the note; a symbolic check alone is not their replacement.

Local data files:

- `data/paper-conjecture-resolutions/symplectic-cell-orbit-2026-09-13-certificate.json`
- `data/paper-conjecture-resolutions/symplectic-cell-orbit-2026-09-13-verification.json`
- `data/paper-conjecture-resolutions/symplectic-cell-orbit-2026-09-13-citations.json`

The citation snapshot was generated with:

```bash
uv run python tools/reference_citations.py doi:10.1007/s10231-024-01506-3 --json
```

Both providers completed pagination: Semantic Scholar returned one work,
Micheli arXiv:2507.15841, and OpenAlex returned zero. The stored snapshot is
historical; rerunning the command queries current provider data.
