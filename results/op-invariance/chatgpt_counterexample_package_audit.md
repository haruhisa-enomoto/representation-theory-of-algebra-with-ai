# Audit of the ChatGPT OP counterexample-search package

Script: `experiments/op-invariance/chatgpt_counterexample_package_audit.py`
Command: `uv run python experiments/op-invariance/chatgpt_counterexample_package_audit.py`
Date: 2026-07-16T18:15:30+09:00
Conventions: left representations exactly as implemented in the supplied package; linear algebra and closure tests over GF(2); quotient closure by the span of traces of all maps from a selected direct sum, submodule closure by the joint kernel of all maps to a selected direct sum; retained JSON is audited separately from README-only reports; permanent package path is references/derived/chatgpt-op-counterexample-search/op_counterexample_search

## Retained records

| family | retained scope | mismatch count |
|---|---:|---:|
| gentle/string full polynomials | 300 presentations, n=7--18 | 0 |
| tilted D4 full polynomials | 20 choices, n=11--12 | 0 |
| tilted D5 ranks/coranks 3,4 | 77 choices, n=14--20 | 0 |

## Independent reruns

All 20 tilted-D4 choices reproduce the retained polynomials exactly after ignoring timings. The two orbit-enumeration controls each recover 12 indecomposables:

| control | Q closed | S closed | common | Q=S |
|---|---:|---:|---:|---|
| preprojective A3 | 147 | 147 | 42 | True |
| three-edge Brauer line | 147 | 147 | 44 | True |

Both controls have polynomial

`[1, 3, 7, 13, 18, 23, 23, 21, 17, 11, 6, 3, 1]`.

## Scope cautions

The README headline (613 full runs and 196 additional nonoverlapping profiles) is a report, not a fully retained certificate. The archive retains full JSON only for the 300 gentle and 20 D4 runs, and profile JSON only for the 77 D5 choices. The other listed families have code or prose but no retained per-run output in the archive.

The included pointwise Hom-matrix numerical-criterion routine occurs only in `tilted_d4_search.py`, uses floating-point determinant and inverse calls, and has no retained output. Accordingly the README's 127-category numerical-criterion statement is not independently certified by this package. In the representation-directed, algebraically closed scope the criterion is already proved separately as `op-invariance:93`.

For the preprojective and Brauer controls, the rerun verifies the bounded orbit enumeration used by the scripts. Exhaustiveness and preservation of indecomposability after extension to `overline{GF(2)}` still rely on the stated standard 12-object classifications; the scripts alone do not certify those steps.
