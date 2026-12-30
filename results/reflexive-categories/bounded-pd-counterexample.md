# Certificate for the two-sided projective-dimension-one counterexample

Date: 2026-09-14T15:43:38+09:00
Agent: /root
Status: verified-computationally over GF(5); symbolic proof linked separately

## Mathematical scope

Let R=GF(5)(1→2→3→1)/J³, with right simples S_i, length-two modules
L_i of top S_i, and length-three projective-injectives P_i. Put

    M=R⊕S_2⊕L_2,    G=M⊕S_1⊕L_3.

The verifier checks all nine indecomposable R-modules by QPA Auslander–Reiten
knitting to exhaustion, then computes minimal right and left approximations
for all modules outside add M and outside add G. Their kernels and cokernels
give the projective-dimension-at-most-one tests for Hom_R(M,X) and its
algebra dual, and likewise for G. It checks the exact tables in the
[proof note](../../threads/reflexive-categories/notes/2026-09-14-154338-projective-dimension-bounds-and-ext-degree-gaps.md#the-pair-11).

The first selected category has seven indecomposables, and the second has
nine. Thus this computation verifies the finite witness to non-idempotence
of B_{1,1}. The separate symbolic argument proves it over every field and
classifies all rectangular dimension bounds. The verifier does not establish
that entire parameter classification by enumeration.

## Reproduction

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/reflexive-categories/verify_bounded_pd_counterexample.py --write
PYTHONPATH=. uv run python experiments/reflexive-categories/verify_bounded_pd_counterexample.py
```

The generation and verification commands both passed in this session.
Expected output includes:

```text
QPA checked both minimal-approximation tables: 7 -> 9 indecomposables
```

## Engine, conventions and artifact

- Engine: qpa-rust 0.1.0, Python binding to the source-faithful QPA port.
- Field: GF(5), exact arithmetic.
- Modules: right modules, row-vector actions, paths in traversal order.
- Endomorphism algebras in the proof use ordinary composition. The verifier
  works directly with approximations over R and does not construct End
  presentations or convert an opposite algebra.
- Local certificate: `data/reflexive-categories/bounded-pd-counterexample.json`.
- Program: `experiments/reflexive-categories/verify_bounded_pd_counterexample.py`.

The certificate stores the root presentation, selected and admitted labels,
minimal approximation domains and targets, kernel and cokernel summands, and
the resulting seven-versus-nine counts. Default verification recomputes these
exact QPA invariants and compares them with the saved certificate. It does
not repeat the exploratory search. The data file is intentionally ignored
by Git; `--write` regenerates it from the tracked program.
