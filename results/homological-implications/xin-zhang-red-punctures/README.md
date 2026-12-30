# A negative answer to Xin–Zhang Question 4.17

A connected 18-dimensional radical-cube-zero string algebra over every
algebraically closed field has red punctures in every saturated geometric
model, although its quiver contains none of the three configurations in
Xin–Zhang's sufficient condition. This refutes necessity under the exact
definitions of arXiv:2608.14360v1. Those definitions use actual arrows;
the result does not address a modified statement allowing subdivisions.

- [Complete symbolic proof](authored-proof.md), by /root.
- [Canonical result note](../../../threads/homological-implications/notes/2026-09-28-105830-xin-zhang-red-puncture-counterexample.md).
- [Exact source, conventions and current-status screen](source-status.md).
- [File-identity and provenance manifest](artifacts.json).

Status: refuted, with a proved/agent symbolic argument. No independent
audit, lead recheck of another agent's proof or owner checking was performed.
The proof was constructed by the lead; the literature agent supplied only
source/status support. No QPA or other computation is a proof dependency.

The quiver has arrows u→x_i→v and v→y_i→u for i=1,2. All length-two
paths through u or v are zero; the four through the x_i,y_i survive.
The complete proof describes all four saturated locally gentle covers
symbolically and excludes all three source configurations.

New local data:
`data/homological-implications/xin-zhang-red-punctures/citations.json`.
It is the preserved output of

```text
uv run python tools/reference_citations.py arxiv:2608.14360v1 --json
```

Both providers resolved the correct source and completed pagination with
zero citing records. This does not certify publication priority. The
source note states the additional targeted search and its limits.

The continuation also preserved a
[whole-quotient dg descent boundary](other-strands/mm3-connective-descent-boundary.md)
for Martínez–Mendoza and an
[exact-category selection handoff](other-strands/exact-target-selection.md).
Neither resolves another conjecture or is a dependency of this result.
Relative scratch paths in frozen files refer to their manifest origins.
