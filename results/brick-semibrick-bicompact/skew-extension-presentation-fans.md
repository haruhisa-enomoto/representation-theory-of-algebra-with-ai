# Fixed skew/Jordan presentation-fan certificates

Date: 2026-10-11T08:17:08+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally for the finite tables; the finite-fan and brick-count deductions are proved/agent using those tables. Not independently audited or owner-checked.

## Question and result

Can the specified quantum or non-split Jordan extensions supply a
brick-infinite, E-finite algebra? **No for these examples:** the checked
complexes give a complete eight-cone g-fan and exactly six ordinary bricks
in each case, after extension to the named algebraically closed field.
No Demonet counterexample is claimed.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-11-081356-skew-extensions-and-finite-presentation-fan-covers.md)
states all algebras and differentials, proves the finite-to-global
inference, and separately proves g-fan invariance for every vertex-fixing
skew nilpotent extension. The general theorem is not inferred from these
finite checks.

## Exact scope

The base B has a:s->r, a loop y at r, and y^3=0. The extensions add loops
z at s and x at r, with

    z^N=x^N=y^3=0,  za=ax,  xy=qyx+t y^2.

| Case | Computation field | Parameters (N,q,t) | Dimension | Field for the geometric conclusion |
|---|---|---|---|---|
| base-Q | Q | base B | 7 | C |
| base-F2 | F_2 | base B | 7 | algebraic closure of F_2 |
| base-F3 | F_3 | base B | 7 | algebraic closure of F_3 |
| quantum-Q | Q | (2,2,0) | 14 | C |
| Jordan-Q | Q | (2,1,1) | 12 | C |
| Jordan-F2 | F_2 | (2,1,1) | 14 | algebraic closure of F_2 |
| Jordan-F3 | F_3 | (3,1,1) | 21 | algebraic closure of F_3 |

For each case the program constructs eight fixed two-term projective
complexes with cyclic g-vectors

    (1,0), (0,1), (-1,0), (0,-1),
    (1,-1), (3,-2), (2,-1), (3,-1).

All 448 directed shifted-Hom dimensions are computed by QPA. The checks
comprise 56 self-vanishings, 112 directed adjacent vanishings, and 56
incompatibilities between the two neighbors of an individual ray, as well
as projective g-vectors and algebra dimensions. The quantum-Q table is
exactly twice the base-Q table. No random inputs, searches, module-length
bounds or g-vector cutoffs enter this verifier.

The consecutive cones cover R^2, not just a sampled lattice region.
Neighbor incompatibility proves that each displayed complex is
indecomposable; the fan intersection property then proves that these are
exactly the eight maximal cones. The finite brick--tau-rigid correspondence
gives the six-brick count. This inference, including its scalar-extension
step, is in Section 5 of the proof note.

## Regeneration manifest

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_skew_extension_presentation_fans.py
uv run pytest -q tests/test_two_term_complexes_qpa.py
```

- Engine: source-faithful QPA Python binding, qpa-rust **0.2.0**, read at
  runtime with `importlib.metadata.version`.
- Coefficients: exact Q, F_2 and F_3, as in the table.
- Conventions: right modules, row-action matrices and traversal-order path
  products; complexes in degrees -1 and 0. Projective-map matrix rows are
  range summands and columns are source summands.
- Checked-in verifier:
  `experiments/brick-semibrick-bicompact/verify_skew_extension_presentation_fans.py`.
- Maintained calculation:
  `lib/two_term_complexes_qpa.py::two_term_shifted_hom_dimension`.
  All Hom bases, compositions, coordinates and span tests are QPA
  operations. Path maps are assembled from primitive-arrow maps by QPA
  composition, including when quotient reduction of a path is nonmonomial.
- Local, Git-ignored output:
  `data/brick-semibrick-bicompact/skew-extension-presentation-fans.json`.
- Successful run timestamp: **2026-10-11T08:13:44+09:00**.
- SHA-256 of that run's output:
  `2d847f63ec6b2f885317c81f596050635a16600dcbe3d5d72f70e1f842ee2bdd`.
  The mathematical inputs and tables are deterministic; the timestamp is
  regenerated and therefore the whole-file hash can change.
- Expected result: all seven cases pass; `all_checks_passed` is true and
  `counterexample_claimed` is false. All 19 targeted helper tests passed.

## Evidence boundary

The computation is a finite certificate for precisely these seven
presentations and their stated scalar extensions. It is not a module
census, a proof for arbitrary Jordan parameters, or a counterexample.
The exact g-fan conclusion follows from the accompanying finite-cover
argument, not an extrapolation from successful small presentations.
