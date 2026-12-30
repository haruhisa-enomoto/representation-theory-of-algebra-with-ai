# Long-pivot hull-plateau fiber audit

Date: 2026-07-15T10:51:59+09:00

Command:

```bash
uv run python experiments/op-invariance/long_pivot_plateau_fiber_audit.py
```

Conventions: finite-dimensional right modules over `GF(2)` in QPA
oracle order. Coordinate length is composition length, computed as
the sum of the stored dimension vector. The source certificate
already verifies heredity, hull admissibility, and hull equality for
every plateau candidate used here.

The controlled repair keeps every strict hull-monotone edge and adds
an equal-hull one-object edge only when total coordinate length
strictly decreases.

| case | hereditary | Q/S | strict edges | raw plateau | selected | repaired components | boundary-aligned | literal USO | critical pairs | confluent |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|
| asymmetric_nakayama | 11 | 6 / 6 | 4 | 0 | 0 | 7 | True | True | 0 | True |
| commutative_diamond | 70 | 24 / 24 | 51 | 0 | 0 | 25 | True | True | 6 | True |
| targeted_lollipop | 16 | 6 / 6 | 8 | 2 | 2 | 6 | True | True | 0 | True |

Every repaired graph is acyclic, every quotient-boundary state
remains a source, and every submodule-boundary state remains a
sink. Nakayama and diamond have no equal-hull one-object moves.
The lollipop has exactly the two previously isolated moves; both
drop total coordinate length by two, so the controlled rule keeps
both and restores its six boundary-aligned components.
The separately exhaustive lollipop block audit has four distinct
reduced block edges, two new beyond the one-object graph. Adding those
as well gives twelve edges, the same six boundary-aligned components,
and preserves local confluence.

Contracting each weak component of the full plateau graph is an
order-free alternative on these controls. The contracted strict
graph is acyclic in every case; no plateau fiber contains multiple
Q boundaries or multiple S boundaries, and every nontrivial
plateau fiber is boundary-free. Some singleton states are both Q
and S boundaries, as they already were before contraction. The
aggressive weak-fiber contraction preserves boundary extrema here;
that boundary-purity statement is only a bounded check.

The finite termination lemma itself is formal: strict edges rise
in the primary hull-pair poset, while a selected plateau edge keeps
that pair fixed and raises the secondary potential `-length(R)`.
Their lexicographic pair therefore strictly increases on every
edge.

## Source integrity

Input: `data/op-invariance/long_approximation_pivot_audit.json`

SHA-256: `38f883d16c3a578d3259d951514512a678dddb3db2ea93ae2d65e80fac55ffd0`
