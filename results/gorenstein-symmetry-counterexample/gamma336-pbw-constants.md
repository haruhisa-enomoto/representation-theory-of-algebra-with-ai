# Cubic constraints on constant terms in the five-vertex relations

Date: 2026-12-01
Agent: Codex /root
Status: verified-computationally over ℚ for all 40 scalar parameters.

In the traversal presentation of the 336-dimensional algebra there are 97 quadratic relations. Exactly 40 have equal initial and final vertices, at indices 45 through 84 with zero-based indexing. In an increasing path-length filtration these relations may acquire idempotent constants. All degree-one corrections are excluded by the endpoints.

For each ordered pair of adjacent vertices the verifier forms the rational matrix of all left and right arrow multiples of the quadratic relations, in the basis of cubic paths in the free path algebra. A null vector is an identity between those cubic words. Replacing a loop relation by the corresponding unknown constant and all other relations by zero turns each such identity into one equation per remaining arrow. All four increasing pairs give cubic kernels of dimension 12, and all four decreasing pairs give dimension 20. Together the resulting 348 nonzero equations on 40 unknowns have a 40-row minor of determinant 274877906944. The certificate records its rows, entries and determinant. The [filtered-algebra argument](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-105130-the-lowering-resolutions-survive-nonsplit-algebra-extensions.md#two-path-length-filtrations) gives the consequence for the whole family.

## Reproduction

Use the traversal arrows and relations in the [original presentation record](../openai-homological-counterexample-audit/gamma336-verification.md). The calculation is exact rational linear algebra on formal words and uses Python 3.12.11 and SymPy 1.14.0.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/check_gamma336_regular_candidates.py --pbw-constants --output data/gorenstein-symmetry-counterexample/gamma336-pbw-constants.json
```

The input is `data/openai-homological-counterexample-audit/gamma336-verification.json`, SHA-256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The output named in the command includes the input and verifier hashes.
