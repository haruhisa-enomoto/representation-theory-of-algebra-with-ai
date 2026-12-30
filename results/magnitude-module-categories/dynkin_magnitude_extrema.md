# Dynkin magnitude extremum certificate

Date: 2026-10-02T19:22:28+09:00
Agent: Codex (Astra, high)
Executed field: GF(5)
Backend: Python 3.12.11; qpa-rust 0.1.0; SymPy 1.14.0.
The QPA preflight passed in this cycle.

Run from the repository root:

```bash
uv run python experiments/magnitude-module-categories/dynkin_magnitude_extrema.py
```

QPA supplies all module operations. AR knitting exhausts the hereditary
D4, D5 and E6 categories (12,20,36 indecomposables). The script verifies
their 144,400,1296 Hom/Ext pairs against the positive/negative Euler
pairings and checks unique root vectors and one-dimensional endomorphisms.

D4 checks all 495 four-root subsets. Shift compatibility and connectedness
leave 69 covering candidates, normalized by a global shift. The exact
distribution (magnitude, indecomposable count, global dimension) is:
(5,12,1):24; (4,8,2):18; (4,9,2):18; (4,11,2):9.
This is a covering-candidate count, not a Morita-class count.

Only three further tilting objects are checked, two in D5 and one in E6.
Direct QPA computations on their explicit endomorphism-opposite presentations
give (magnitude, global dimension, indecomposables, AR arrows):
D5 hereditary-value example (7,2,19,26);
D5 radical-square-zero example (5,3,10,10);
E6 hereditary-value example (11,2,35,53).
Simple projective resolutions are bounded at degree 6 and all terminate.
Actual irreducible-arrow multiplicities are counted using QPA and agree
with the AR formula. The direct algebras have dimensions 11,9,15.

The JSON stores the base matrices, every accepted D4 candidate and its
heart matrix and simples, the three selected tilting objects, and each
direct algebra's presentation, dimensions, Hom matrix, simple projective
dimensions and outgoing irreducible counts.

Certificate: `data/magnitude-module-categories/dynkin_magnitude_extrema.json`.
SHA-256: `5965f7747baf17b508ee237ae5ebf1dd91029740d06b73bbb6cbb243e9df07d6`.

The all-characteristic conclusions require the
[coverage and Euler-form proof](../../threads/magnitude-module-categories/notes/2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md).
They do not follow merely by extending the executed GF(5) calculation.
No global D5/E6 bound, E7/E8 check, or generic equality classification
is asserted. No independent verification program was commissioned.

Repository validation: git diff --check passes. The required strict catalog
audit reports only pre-existing issues: claim 105 contains a superseded
entry; claims 28,76,89,92 exceed the line-count review guard. Running the
same audit on HEAD's unmodified catalog reproduces the identical findings.
No unrelated claim cleanup or renumbering was performed in this cycle.

## Focused reconciliation, 2026-10-02T19:40:42+09:00

The old 20 classical D4 tilts were matched by root vectors to the complete
covering certificate. All shifts, heart objects and magnitudes agree exactly;
17 have (chi,gldim)=(5,1), and three have (4,2). These are precisely the
20 zero-shift covering records. Thus every old value-5 example is hereditary.
The earlier inference of nonhereditary equality examples in D4 was incorrect.

Reproduce, using the existing ignored certificates:

```bash
uv run python experiments/magnitude-module-categories/d4_old_scan_reconciliation.py
```

If needed, first generate the old certificate with
`uv run python experiments/magnitude-module-categories/tilting_magnitude_probe.py`
and the new one with the main command above. The reconciliation uses only
Python's standard library to compare stored exact data, not a second module
implementation. Output: `data/magnitude-module-categories/d4_old_scan_reconciliation.json`.
SHA-256: `597b69d94b90b7b04ee7c1f79bbd437b5b7e401305092dae7e9a87cfdd37eaac`.
The original complete certificate hash is unchanged.

[Focused coverage and correction note](../../threads/magnitude-module-categories/notes/2026-10-02-194042-focused-d4-coverage-and-old-scan-correction.md)
explains why arbitrary shifts are covered, why generator sufficiency is not
needed, and why the D4 proof uses neither reconstructed relations nor an
induced-subquiver assumption. D4 arrow counts remain formula-derived;
only the three explicit D5/E6 presentations have directly counted irreducibles.
No evidence status is upgraded by this constructing-agent review.
