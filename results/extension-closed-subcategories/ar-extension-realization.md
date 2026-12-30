# AR reconstruction of extension middle terms: D₂ verification

Date: 2026-09-16
Agent: /root
Status: verified-computationally for the four cases below.

The question is whether AR-only realization criteria recover actual ordered
extension-middle-term tables without assuming standardness. The general
criteria and their precise scopes are proved in the
[research note](../../threads/extension-closed-subcategories/notes/2026-09-16-080548-ar-realization-by-approximations-and-rigid-endpoints.md).

## Inputs and conventions

Use right modules and QPA traversal-order multiplication for the quiver
with a loop a at vertex 1, b:1→2 and c:2→1. The standard algebra D(2)'
has relations a²=bc and cb=0. Its nonstandard deformation D(2) has
relations a²=bc, cb=cab, bcab=0 and cabc=0. Both have dimension 10.

The presentation and nonstandardness in characteristic 2 are sourced from
Holm–Skowroński, *Derived equivalence classification of symmetric algebras
of domestic type*, arXiv math/0511227v1, §5. Local source
`references/items/arxiv/math-0511227v1/source/arxiv-source.tex`, lines
1143–1155 and 1207–1224. The standard presentation in the source has
additional relations only for 2≤i≤m−1, an empty range when m=2.
The nonstandard designation refers to the algebraically closed realization;
the computation uses its displayed split finite-field forms.

QPA AR knitting exhausts 20 indecomposables for each algebra over F₂ and
F₄. Vertices are indexed from zero in the output. Actual AR sequences
supply the right mesh and translation matrices. QPA computes every Hom and
Ext¹ space. For all 400 ordered pairs (U,V), every nonzero extension vector
is turned into a pushout, and its middle is decomposed. The split middle is
included separately. Field elements in F₄ are enumerated by their complete
binary coefficient vectors, not by integer residues.

## Results

Counts refer to ordered (U,V,E) entries, not extension classes or distinct
middle modules across different pairs.

| Algebra | Field | All entries | Nonsplit entries | Nonsplit recovered by approximations | Remaining nonsplit |
|---|---:|---:|---:|---:|---:|
| D(2)' | F₂ | 760 | 360 | 360 | 0 |
| D(2) | F₂ | 760 | 360 | 360 | 0 |
| D(2)' | F₄ | 790 | 390 | 360 | 30 |
| D(2) | F₄ | 790 | 390 | 360 | 30 |

The standard and nonstandard cases have equal dimension labels, marked AR
matrices, Hom matrices, Ext matrices and ordered middle-term tables under
the same indexing, at each field. The F₂ and F₄ tables differ at 30 pairs.
No invariance over arbitrary fields or all nonstandard algebras is inferred.

In each graph eight vertices are rigid. On their 64 ordered pairs the
rigid-endpoint criterion gives 94 entries, exactly the observed finite-field
table. This agreement does not extend the geometric theorem to finite fields.

The combined necessary Hom/Ext, endpoint-positivity and quotient-hammock
bounds give 805 candidates per case. They retain all observed entries but
leave 45 extras over F₂ and 15 over F₄. Absence over F₄ is not asserted to
imply absence over its algebraic closure.

## Verification and reproduction

Backend: qpa-rust Python binding 0.1.0. The qpa preflight passed. QPA handles
all algebra/module operations; the AR algorithm uses only integer graph
matrices. Ladder Hom dimensions are checked against all 400 QPA Hom values,
and costable ladders against all 400 QPA Ext values, per case. The mesh
identity HB=I is checked, consistent with split residue fields. The
approximation outputs are checked against the exhaustive actual tables.
This is a comparison of different mathematical constructions; no independent
QPA implementation was run.

Generate the oracle data:

```text
uv run python experiments/extension-closed-subcategories/d2_extension_tables.py --out data/extension-closed-subcategories/d2-extension-tables.json
```

Run AR reconstruction and comparisons:

```text
uv run python experiments/extension-closed-subcategories/ar_extension_realization.py --input data/extension-closed-subcategories/d2-extension-tables.json --out data/extension-closed-subcategories/ar-extension-realization.json
```

The recorded oracle file was assembled from four completed scratch runs of
the same enumeration before promoting the generator. The promoted generator
adds a dimension assertion; it does not change which extensions are enumerated.
The reconstruction script was run in its durable location to completion.
The oracle represents 820 extension classes including zero over F₂, and
2,308 over F₄, for each algebra. It has no sampling or enumeration cutoff.

Local data manifest:

- `data/extension-closed-subcategories/d2-extension-tables.json`
  SHA-256 `6c1ce30d30fb8a616e042bb8c21c5afb130084b8ad6bd6aec90771b537e70e62`.
- `data/extension-closed-subcategories/ar-extension-realization.json`
  SHA-256 `aaa00c2cff958bbb17d69768e26571cb2f82af532cf2ba8bf34956103a71995d`.

Timestamps and provenance fields may differ on regeneration. The four finite
scopes and table equalities above are the reproducible mathematical outputs.
