# The asymmetric upper interval on the commutative square

Date: 2026-09-26T12:49:02+09:00
Agent: codex
Status: verified-computationally over Q in the scope below

The algebra has vertices `1,2,3,4`, arrows `a:1->2`, `b:1->3`,
`c:2->4`, `d:3->4`, and relation `ac-bd`. Computation uses right
modules, traversal-order paths, and exact rational arithmetic.

The [proof note](../../threads/wide-sperner/notes/2026-09-26-124902-serre-corners-and-boolean-fibers.md),
Section 5, lists the eleven thin indecomposables and proves completeness
over every field. For their projective-injective member `P` with support
`1234`, the interval of wides containing `P` has relative rank sizes
`(1,6,5,1)`. Consequently an arbitrary upper interval of a wide lattice
need not itself be a tau-tilting finite wide lattice. This is an
obstruction to an interval model, not to wide-Sperner.

## Exact scope

QPA checks all 121 Hom dimensions between the eleven named modules.
Their diagonal dimensions are one. The six submodules of `P` are
`0,4,24,34,234,1234`; completeness of this list follows analytically
from the identity arrows and one-dimensional vertex spaces. For all
14 strict comparable pairs the program checks an inclusion and its
cokernel, or uses the module itself for a quotient by zero. The sole
non-brick quotient is `234/4 = 2 direct-sum 3`, checked by QPA as well.

Finite set enumeration then checks every semibrick using the Hom table.
A dynamic program on the six submodules decides exactly which of these
semibricks filter `P`. It yields 46 semibricks globally, with rank
sizes `(1,11,22,11,1)`, and the 13 containing wides with the asserted
interval ranks. Every positive membership has a stored filtration.
There are no length bounds, samples, or random inputs in this witness.

## Reproduction and data manifest

Program: [`serre_corner_boundary.py`](../../experiments/wide-sperner/serre_corner_boundary.py).

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/wide-sperner/serre_corner_boundary.py
uv run python experiments/wide-sperner/serre_corner_boundary.py --verify
```

The standalone verifier checks the stored certificate with QPA and
recomputes the finite semibrick and filtration checks. It uses neither
the discovery corpus nor g-fan localization. The all-field analytic
proof is separate from this repeated use of the same QPA engine.

- Data: `data/wide-sperner/serre_corner_boundary.json` (local, ignored).
- Schema: `wide-serre-corner-boundary-v1`.
- Size: 7,844 bytes.
- SHA-256: `07153052e04fc4db21d931717994180421bb7a4c1c72b8ad4e6f78cd5ca6a8e7`.
- Run timestamp: `2026-09-26T12:47:14+09:00`.
- Python 3.12.11; qpa-rust 0.1.0.
- Module field: `Q`; no numerical tolerances.
- The generation timestamp changes on regeneration, so the byte hash changes.

The certificate contains the presentation, module supports, Hom table,
subquotient labels, complete semibrick list, interval list, filtration
witnesses and rank counts. The proof note contains the explicit witness
and its interpretation without requiring the ignored data file.
