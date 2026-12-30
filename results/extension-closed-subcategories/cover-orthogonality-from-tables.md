# Left Hom-orthogonal upper simples in the preserved D₂ cover lattices

Date: 2026-10-09T22:34:13+09:00
Agent: Codex /root
Status: verified-computationally for the four cases below.

For a cover C⋖D of extension- and summand-closed subcategories, a label
tested here is an intrinsic simple X of D, outside C, with Hom(X,C)=0.

| Algebra | Field | Closed supports | Covers | No label | One label | Two or more |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| D(2)' | F₂ | 146 | 384 | 357 | 27 | 0 |
| D(2) | F₂ | 146 | 384 | 357 | 27 | 0 |
| D(2)' | F₄ | 146 | 384 | 357 | 27 | 0 |
| D(2) | F₄ | 146 | 384 | 357 | 27 | 0 |

This does not prove general uniqueness or extend the conclusion to an
algebraic closure. The
[categorical note](../../threads/extension-closed-subcategories/notes/2026-10-09-223413-orthogonal-cover-labels-and-hom-cycles.md)
proves the independent necessary mutual-Hom condition.

## Inputs and conventions

Use the complete twenty-indecomposable tables documented in the
[original D₂ report](ar-extension-realization.md). These are right modules
with QPA traversal-order products. The quiver has a loop a at 1 and
b:1→2, c:2→1. The standard relations are a²=bc, cb=0; the nonstandard
relations are a²=bc, cb=cab, bcab=0, cabc=0. Each algebra has dimension 10.
All vertices and bit positions use the source's zero-based module indexing.
The incoming Hom matrix has source row and target column.

Input: `data/extension-closed-subcategories/d2-extension-tables.json`.
SHA-256: `6c1ce30d30fb8a616e042bb8c21c5afb130084b8ad6bd6aec90771b537e70e62`.
Its original module computations used the qpa-rust Python binding 0.1.0;
this run uses Python 3.12.11 integer/set postprocessing only. No new QPA
operations or independent backend check were performed.

## Completeness and checks

Claim 4 turns all recorded binary middles into a complete closure rule
set. Starting at the empty support, close every one-element enlargement
of each discovered support. This visits every closed support: to reach a
fixed target, add its elements one at a time, and every intermediate closure
remains inside that target. The minimal distinct enlargements are exactly
the upper covers, by claim 22.

For each upper support, claim 26 identifies nonsimple indecomposables
from actual table entries whose entire middle has one indecomposable
summand of multiplicity one. A middle with an extra summand is not used.
Remove lower-support objects, then test the Hom row against every lower
vertex. The output records every support, its simple mask, and every
cover with its selected label list.

The program checks all 400 ordered pairs per input, split entries,
nonnegative multiplicities, dimension-vector conservation, closure of all
reported supports, and cover minimality against the completed support list.
It also checks the proved mutual-Hom condition for every selected pair.
These are checks on the postprocessing and source schema, not an
independent verification of the original module tables.

## Reproduction and local data

From repository root:

```text
uv run python experiments/extension-closed-subcategories/cover_orthogonality_from_tables.py
```

The deterministic calculation has no cutoff or random seed. Dates may vary.
Output: `data/extension-closed-subcategories/cover-orthogonality-from-tables.json`.
This file is local and untracked; the tables and expected counts above,
together with the tracked program and source regeneration command in the
original report, preserve the reproducible record if it is absent.
