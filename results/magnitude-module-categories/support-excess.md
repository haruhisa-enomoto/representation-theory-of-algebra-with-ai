# Vertex-support coefficients of positive magnitude excess

Date: 2026-09-12T18:17:52+09:00
Agent: Codex (GPT-6)

For a basic representation-finite algebra A with vertex set V, let A_S be the
quotient obtained by deleting vertices outside S. The computation evaluates
f(S)=chi(mod A_S)-|S| and its Boolean Möbius coefficients
mu(T)=sum_(S subset T)(-1)^(|T|-|S|)f(S). The
[mathematical note](../../threads/magnitude-module-categories/notes/2026-09-12-181432-positive-excess-support-and-stability.md)
distinguishes proved cases, the general positivity conjecture, and the proposed
quadratic bound on nonthin indecomposables. The
[nonstandard family proof](../../threads/magnitude-module-categories/notes/2026-09-12-181432-global-excess-nonstandard-family.md)
establishes its full-support formula for all ranks using literature and an
explicit arrow change; the finite checks below support that proof.

## Reproduction

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_support_excess.py
uv run python experiments/magnitude-module-categories/verify_support_excess.py --stratum nonstandard --output data/magnitude-module-categories/support-excess-nonstandard.json
```

Engine: QPA Rust port through its Python binding, qpa-rust 0.1.0. Python
3.12.11, SymPy 1.14.0. The base run uses GF(5), the additional family run
GF(2). Modules are right modules with row actions. Paths multiply in traversal
order. Bit i in a support mask denotes vertex i. The preflight passed.
The nonstandard presentation realizes the opposite of Dugas's function-order
representative; the linked proof explains this convention and its invariance.

The checked-in program regenerates these ignored machine-readable files:

- `data/magnitude-module-categories/support-excess.json` (1,647 algebras);
- `data/magnitude-module-categories/support-excess-nonstandard.json` (six algebras).

Each row contains the presentation or an exact reconstruction key, the complete
indecomposable dimension-vector list, Hom matrix, AR arrows and translation,
all quotient excesses, and all support coefficients. Completeness means
uncapped AR knitting exhausted. Every full Hom matrix H satisfies H Phi=I
for the independently assembled mesh matrix Phi. Quotient magnitudes come
from the inverses of the full submatrices on modules supported inside S;
inflation preserves these Hom spaces. Every magnitude is checked for exact
integrality before conversion to an integer. Möbius inversion is reversed to
check every support value. Directedness in the base strata is checked by
acyclicity of the full AR quiver. These checks operate on QPA module data;
there is no host-language implementation of module operations.

The discovery runs used a cap of 120 only for the positive-definite poset
filter; none of the selected cases hit it. The durable run used no cap.
It took about 108 seconds for the base scope. Later metadata and graph checks
used the saved exact matrices and arrows; they did not repeat the algebra run.

## Exact scope and results

| Family over GF(5) | Algebras |
| --- | ---: |
| All monomial quotients of all orientations of D_4 | 26 |
| All monomial quotients of all orientations of D_5 | 96 |
| All monomial quotients of all orientations of D_6 | 354 |
| All monomial quotients of all orientations of E_6 | 372 |
| Incidence algebras of selected posets of sizes 1,2,3,4,5,6,7 | 1,2,5,15,47,165,552 |
| Trivial extensions of kD_4, all eight orientations | 8 |
| Trivial extensions of kD_5, orientation masks 0 and 5 | 2 |
| Trivial extensions of kE_6, orientation masks 0 and 10 | 2 |
| Total | 1,647 |

The poset scope consists of **all** unlabeled posets with at most seven points
whose symmetrized Euler matrix Z^(-1)+Z^(-T) is positive definite, where Z is
the zeta matrix. Exact Sylvester tests perform the filter. It excludes
1,16,153,1493 posets at sizes 4,5,6,7 respectively; this is not a census of all
representation-finite incidence algebras. All 787 selected algebras have
exhausted knitting and acyclic AR quivers.

Across the base run's 133,282 support coefficients there is no negative
coefficient. Positive values have counts 1:2440, 2:250, 3:24, 4:74. The 848
Dynkin monomial cases also satisfy the **exact** predicted formula: coefficient
1 for a relation-free connected D subdiagram, coefficient 2 for a relation-free
E_6 subdiagram, and zero otherwise. Relation-free means no minimal monomial
relation is wholly supported on that vertex subset. This exact formula is
conjectural for the general Dynkin-monomial class.

There are 1,635 directed algebras in the base run. Each satisfies

```
number of nonthin indecomposables <= sigma(A)(sigma(A)+1)/2.
```

All 202 directed cases with excess one have exactly one nonthin indecomposable.
These are finite-scope observations, not proofs of the quadratic conjecture.

The GF(2) run treats the nonstandard cyclic presentation of Claim 94 and the
undeformed presentation control, each for m=2,3,4. The nonstandard algebras have
20,48,88 indecomposables, respectively. Every proper support has excess zero;
the full coefficients are 2,4,6. The controls have the same support functions.
For m>=3 the controls are **not** the standard self-injective partners: they
only replace the deformation relation by its quadratic zero version. This
presentation caution is recorded in the September 1 note and respected here.

## Validation limits

The computations are over the stated finite fields. They do not by themselves
establish all-characteristic claims or certify literature novelty. The proved
hereditary, radical-square-zero, and all-m nonstandard statements have separate
mathematical arguments in the linked notes.

The research catalog's heading syntax for old entries 100–116 was normalized
so the audit can parse them individually. The strict catalog audit still flags
four pre-existing oversized entries (28,76,89,92) and the already-superseded
entry 105. These are older catalog cleanup issues; the changed mathematical
entries and new entries 117–119 introduce no structural diagnostics. The
frozen research proof, manuscript, and formalization were not edited.
