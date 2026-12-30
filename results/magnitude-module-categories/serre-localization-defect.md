# Splitting and the Serre-localization magnitude defect

Date: 2026-09-12T20:50:30+09:00
Agent: Codex (GPT-6)

Status: verified-computationally in the finite scopes below, over GF(2).
The QPA Rust Python binding is version 0.1.0; its session preflight passed.
Right modules use row actions and traversal-order path products. SymPy
performs exact rational matrix algebra; its version is recorded in the output.

For each class F, the script computes the multiplicity matrix of localization
from the Hom adjunction, R=H_{F,loc} H_loc^{-1}. It checks that R is integral
and nonnegative. Its row sums r(M) count the localized indecomposable
summands. With c^t=1^t H_F^{-1}, the script verifies the exact identity

    chi(F)-chi(F_loc)=sum_M (1-r(M))c(M).

The reanalysis uses exactly the 1,718 previously specified presentation/class
pairs: 96 hereditary orientations and 80 proper quadratic monomial quotients.
The overlapping hereditary D4,D5 cases are not repeated. It finds 631 classes
with zero defect and 1,087 with positive defect. Equality holds precisely
when every row sum of R is one. Among 33,667 object occurrences, 1,010
contributions are -1 and 34 are -2; a pointwise positivity argument fails.

Fresh QPA computations cover every orientation of the path on n vertices,
2<=n<=5, with a loop a at vertex 0 and the sole relation a*a=0. QPA computes
all modules by exact AR knitting, Hom matrices, socles, and Ext^1 against
excluded simples. Knitting matches n(3n+1)/2 indecomposables. The full module
magnitude equals n in every case, as expected for these representation-finite
string algebras. All faithful hereditary torsionfree classes are examined.

| Scope | Algebras | Classes | Equality | Positive defect |
| --- | ---: | ---: | ---: | ---: |
| Previous data, without overlap | 176 | 1,718 | 631 | 1,087 |
| Square-zero loop attached to a path | 30 | 230 | 120 | 110 |

In both rows equality is equivalent to preservation of indecomposability.
The new defects are 0 in 120 classes, 1 in 100 classes, and 2 in 10 classes.
The stronger numerical guess defect>=max r(M)-1 fails in 52 new cases.
This finite-field rejection is not asserted as an all-field counterexample.
The actual localization comparison and its equality criterion have no
failures in the displayed scope and remain open in general.

Commands:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/serre_localization_defect.py --input data/magnitude-module-categories/torsionfree-localization.json --output data/magnitude-module-categories/serre-localization-defect.json
```

Output: `data/magnitude-module-categories/serre-localization-defect.json`.
It records software versions, command, conventions, exact input paths,
localization multiplicities, coweightings, summand counts, contributions,
and failures of each tested assertion. The fresh cases also preserve their
Hom matrices, dimensions, socles, Ext^1 dimensions, and selected indices.
The previous cases reference the two earlier data files instead of copying
their module matrices. These files are local ignored data, not Git artifacts.

A preliminary loop probe used unsupported exponentiation for an algebra
element and failed before computing modules. The completed script uses the
supported product a*a. No failed probe is counted as evidence.

Proofs and interpretation:
[Serre localization, adjunction, and splitting](../../threads/magnitude-module-categories/notes/2026-09-12-205030-serre-localization-adjunction-and-splitting.md).
