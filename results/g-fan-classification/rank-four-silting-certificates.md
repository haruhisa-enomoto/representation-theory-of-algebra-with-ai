# Finite silting certificates for the rank-four representatives

Date: 2026-09-06T12:59:54+09:00
Agent: Codex
Status: verified-computationally at the finite scope below

The [completeness and field-transfer lemmas](../../threads/g-fan-classification/notes/2026-09-06-125954-shorter-rank-four-proof.md)
reduce the realization argument to actual silting cones, two-cone incidence
at every codimension-one face, and specific string-module witnesses.

The check covers all 395 catalog representatives and the chosen module
certificates for all 307 connected examples. It verifies:

| Scope | Maximal cones | Codimension-one faces |
|---|---:|---:|
| All 395 representatives | 29,922 | 59,844 |
| 307 connected representatives | 25,922 | 51,844 |

Every codimension-one face occurs in exactly two distinct listed maximal
cones. Empty or duplicate cone lists, malformed indices, and unused rays
are rejected. Removing a cone or duplicating one in the first catalog
entry is rejected by the targeted sanity checks.

For each connected example, the program reads its existing GF(5) module
certificate, checks its digest against the catalog's recorded input, and
matches the ray/cone data and presentation to the catalog.
Its module witnesses biject with all rays other than the negative
projective rays. All 5,786 witnesses have partial-permutation arrow support
and a connected path as their basis-support graph. The program decodes the
path as a signed arrow word, checks reduction and the zero relations in
both directions, and saves that word with the order of the original basis
vectors. The longest supplied word has length nine; this is a property
of these witnesses, not an assumed search cutoff.
Targeted checks also decode a path with arrow coefficient 4 in GF(5) and
reject a path containing a zero relation.

Nonzero matrix entries are units in GF(5). Rescaling along a path identifies
the recorded representation with the corresponding standard string module.
The field-transfer lemma then applies to that specific word. This check
does not enumerate modules, recompute τ or Hom, or assume that the supplied
words exhaust all strings.

The actual silting-cone premise remains the existing algebraic evidence
identified by the [classification manifest](rank-four-classification.md):
QPA module certificates for connected examples and corner/product transport
for the decomposable examples. Counting faces alone would not prove that
arbitrary proposed cones form a fan. Neither the wall check nor the string
decoding independently verifies the algebraic certificates or the solver's
finite impossibility claims.

## Reproduction

The input is the existing complete catalog and the six module-certificate
files it selects. Run from the repository root:

```sh
uv run python experiments/g-fan-classification/verify_rank_four_silting_certificates.py
```

Output: `data/g-fan-classification/rank-four-silting-certificates.json`.
It records the runtime date, command, Python version, input digests, the
wall counts for every class, and all decoded connected string witnesses
with their source locations and original algebra-coordinate g-vectors.
The catalog retains the maps from those coordinates to its representatives.

Backend: Python 3.12.11, standard library, exact integer combinatorics.
The algebraic inputs use GF(5), right modules, row-action arrow matrices,
and paths multiplied left to right, as in their existing QPA certificates.
Signed word letters index the presentation's ordered arrows starting at
one; a negative letter traverses that arrow backwards. Basis indices and
vertices start at zero. This run performs no new QPA module operation.
