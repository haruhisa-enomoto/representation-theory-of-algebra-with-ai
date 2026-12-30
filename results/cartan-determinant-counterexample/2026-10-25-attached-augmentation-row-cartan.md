# Exact Cartan borders for the attached augmentation row

Date: 2026-10-25T01:23:30+09:00
Agent: /root
Status: verified-computationally for the three displayed integer matrices.
The Hom formulas and basicness are proved/agent, not independently audited
or owner-checked. No projective-resolution computation is performed.

The [attached-row construction](../../threads/cartan-determinant-counterexample/notes/2026-10-25-012243-the-attached-augmentation-row-has-an-exact-nonunit-cartan-border.md)
adds the actual 893-dimensional module A=J_f+kc+kd to the repaired
encoded generator G, or replaces one specified summand by A. Work is over
Q with right modules and source-row Hom matrices. The module's full
endomorphism ring is local with residue field Q; every resulting listed
generator is basic.

| Operation | Simples | Dimension | Cartan rank | Determinant |
|---|---:|---:|---:|---:|
| Adjoin A | 12 | 13474143014123 | 12 | 954158 |
| Replace E_f by A | 11 | 11790477372129 | 10 | 0 |
| Replace Z by A | 11 | 13474143004919 | 11 | 953271 |

All three determinants exclude finite global dimension. These are three
specified operations, not a module search. The original eleven-object
matrix has determinant −1, and the adjunction's exact scalar Schur
complement is −954158. Every border entry is derived from actual maps in
the linked proof; the program checks scalar assembly and the indicated
principal deletions.

Regenerate both input and output from the repository root:

```text
uv run python experiments/cartan-determinant-counterexample/encoded_regular_tor_carrier_cartan.py
uv run python experiments/cartan-determinant-counterexample/attached_augmentation_row_cartan.py
```

The [program](../../experiments/cartan-determinant-counterexample/attached_augmentation_row_cartan.py)
reads `data/cartan-determinant-counterexample/2026-10-25-encoded-regular-tor-carrier-cartan.json` and writes
`data/cartan-determinant-counterexample/2026-10-25-attached-augmentation-row-cartan.json`. Both local data files are untracked and reproducible from
the tracked programs. The preceding input is constructed entirely from
embedded exact matrices and formulas.

Backend: Python 3.12.11, SymPy 1.14.0, exact integer arithmetic.
Input SHA256: `f8c7e94c4c5e64b9abe2efda5a7c3a2f3a236ae61f9e6fb5ff6de32cbfc0047a`.
Program SHA256: `5e59a3b8c928afb717234d2f18094483e087ef8963ac146049b5cb30c4eaef39`.
Output SHA256: `9af8368b6c7d605092d0c0e032113ba1e53324bb76e54b93e8304a6830bbfcc7`.
