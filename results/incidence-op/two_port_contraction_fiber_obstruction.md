# Two-port contraction-fiber obstruction

Date: 2026-07-12

Command:

```text
bash tools/uv-run python experiments/incidence-op/two_port_contraction_fiber_obstruction.py
```

Conventions: right modules over `GF(2)`; FAC uses complete traces and
SUB uses complete joint kernels, both for arbitrary finite direct sums.

The fixed five-point incidence algebra has 18 indecomposables and 1,536
Q-closed/S-closed states. Removing the doubly irreducible point `x=1`
leaves the hereditary-A4 poset `0<2<3`, `0<4`, with 10 indecomposables
and 120 closed states.

The lower contraction copies coordinate `0` into coordinate `1`; the
upper contraction copies coordinate `3`. Intersections with their images
recover the independently computed A4 closure families exactly. Both the
same-rank FAC/SUB fiber aggregates and the multisets of individual fiber
polynomials differ in every base rank `0,...,10`.
Here the exact base-state statistic is `C cap im(F)`, and the coefficient
of fiber degree `j` counts full states with exactly `j` selected
indecomposables outside `im(F)`.

Already over the unique rank-zero base state:

```text
Q/lower fiber = [1, 2, 4, 4, 4, 2, 1, 0, 0]
S/upper fiber = [1, 2, 3, 2, 1, 0, 0, 0, 0]
```

Thus no rank-preserving pairing of base Q/S states can make the two-port
fibers agree. The full profiles nevertheless agree; their equality occurs
only after mixing different fiber responses and is not an induction from
the graded base profile. Any viable contraction recurrence must retain
richer attaching data, such as the relevant trace/joint-kernel response.

This is a fixed mechanism obstruction, not an OP counterexample.
