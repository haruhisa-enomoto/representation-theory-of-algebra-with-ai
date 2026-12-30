# Thin-module rank-inequality screen

Date: 2026-09-13T16:30:37+09:00
Agent: /root
Status: verified-computationally at the finite scope below

The [proof and interpretation](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-163037-rank-inequalities-and-thin-star-modules.md)
construct 25 Hom comparisons from Ingleton and Dougherty–Freiling–Zeger
inequalities 1–24, arXiv:0910.0284v3, `source/ingleton15.tex`.
All endpoints are sums of thin coordinate representations of the
inward four- or five-leaf star. Their dimensions are at most 48.

The complete finite screen found:

| Check | Exact scope | Result |
|---|---:|---|
| Submodule capacity containment | 8,478 capacity vectors across 25 pairs | No missing dimension pattern |
| Thin Hom tests for potential target submodules | 12,064 distinct full-summand selections in the source | An integer allocation exists in every case |
| QPA check of the Hom translation | 1,568 Hom dimensions over Q | All agree with the subset-containment formula |

Every Z3 SAT allocation was independently checked with ordinary exact
integer arithmetic for nonnegativity, column availability, equal
dimension vectors and all thin-source Hom inequalities. These allocations
are preserved, not just solver status codes. No assertion of full Hom
order for the allocated submodules is made.

The submodule dimension result uses the field-independent combinatorial
criterion proved in the note, valid over every algebraically closed
field. The QPA calculation itself is over Q. No virtual degeneration
is certified by the finite screen. The note separately proves the
Ingleton pair virtually comparable by constructing a finitely presented
functor. FDA23-066 remains unresolved.

Commands, run from the repository root:

```bash
uv run python experiments/fd-atlas-problem-resolution/rank_inequality_thin_modules.py --output data/fd-atlas-problem-resolution/rank-inequality-thin-modules
uv run python experiments/fd-atlas-problem-resolution/check_rank_inequality_thin_modules_qpa.py --data data/fd-atlas-problem-resolution/rank-inequality-thin-modules
```

Software: Python 3.12.11, Z3 5.0.0, qpa-rust Python binding 0.1.0.
The session's QPA preflight had passed. The check uses
`hom_basis_to`, which handles zero Hom spaces; an initial call through
the generic Hom wrapper stopped on its empty-nullspace case and produced
no completed verification output. No engine change was made.

QPA conventions: right modules over the inward star path algebra,
equivalently left modules over its opposite; center vertex first;
arrow actions on row vectors by coordinate-inclusion matrices;
coefficient field Q. The main screen is integer multiset enumeration
and allocation, not a second implementation of module operations.

Artifacts under `data/fd-atlas-problem-resolution/rank-inequality-thin-modules/`:

- `submodule-screen.jsonl`: all 25 coefficient vectors, endpoint columns,
  dimensions, counts and obstruction results.
- `subhom-screen.jsonl`: exact selection counts and outcomes.
- `subhom-allocations.jsonl`: all 12,064 checked integer allocations.
- `summary.json`: completed scope, versions and invocation.
- `qpa-check.json`: every checked Hom dimension, conventions and version.

The retained execution completed once with allocation verification enabled.
Earlier disposable probes established the same finite counts without
retaining allocation witnesses. No process remains active.
