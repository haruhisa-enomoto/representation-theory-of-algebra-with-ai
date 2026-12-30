# Cyclic endomorphism seed certificates

Date: 2026-10-11T09:56:33+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally for the exact rational scope below.
The general arguments are proved/agent, not independently audited or
owner-checked. No Demonet counterexample is claimed.

## Outcome

Three endomorphism algebras built from distinct Ringel--Zhang parameters
have explicit Kronecker or hereditary affine-triangle quotients. A
size-four indecomposable Jordan thickening has a quotient onto the
nine-dimensional framed truncated-polynomial algebra with exponent four.
These quotient algebras carry explicit infinite stable families.

One size-three Jordan thickening instead has a finite complete cone cover
and is brick-finite. The general construction obstructions and the exact
scope of this finite certificate are proved in the
[proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-11-095633-cyclic-endomorphism-seeds-and-top-quotients.md).
Neither a bounded search nor sampled positive shifted Hom was used to
assert noncoverage.

## Reproduction manifest

- Program: [`verify_cyclic_endomorphism_obstructions.py`](../../experiments/brick-semibrick-bicompact/verify_cyclic_endomorphism_obstructions.py).
- Shared inputs: [`ringel_zhang_qpa.py`](../../lib/ringel_zhang_qpa.py) and
  [`two_term_complexes_qpa.py`](../../lib/two_term_complexes_qpa.py).
- Base algebra: the explicitly presented opposite Ringel--Zhang algebra
  with q=2, over Q. General geometric conclusions in the note use C.
- Backend: qpa-rust 0.2.0, imported as `qpa`; version obtained at runtime.
- Runtime: Python 3.12.11, Linux / WSL2 x86_64.
- Module conventions: right modules and row actions; endomorphism paths
  compose from left to right. Complexes are in degrees -1 and 0.
- Endomorphism presentations: QPA's basic-module conversion, asserting
  `relations_may_be_incomplete` is false and checking the expected algebra
  dimension in every case.
- Quotient inputs: the fixed generator images in the table below. All
  unspecified source generators map to zero.
- Stable-family sample parameters: -2,-1,0,1,2 in each of the four cases.
- Finite-cover input: the fifteen specified formats in the proof note,
  with one fixed coefficient recipe and no search or retry. For each
  format, reset `random.Random(1941)` and take `randrange(-10,11)` in
  QPA's ordered Hom basis. Complete coefficient lists are saved in the
  output.
- Local output: `data/brick-semibrick-bicompact/cyclic-endomorphism-obstructions.json`.
- Successful complete replay after QPA preflight: 2026-10-11T10:10:25+09:00.
- SHA256 of that output:
  `ef454b46c770bb049cbcc228187c5cb20b237c0004fe30c24b9e18da74cf862b`.
  The timestamp is part of the file; this is a run-specific hash.

From the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_cyclic_endomorphism_obstructions.py
```

The JSON output is intentionally local and untracked. The fixed inputs,
expected invariants, code and proof are tracked so it can be regenerated.

## Quotient maps

For Kronecker targets, vertices are s,t and arrows p,q:s->t. For the
triangle target, vertices are s,m,t and arrows p:s->m, q:m->t, r:s->t.
For B_4, vertices are s,t, with a:s->t and w:t->t, subject to w^4=0.
The source labels below are QPA's ordered quiver labels.

| Source | Dimension | Target | Nonzero generator images | Relation images checked |
|---|---:|---|---|---:|
| End(R + M(1) + M(2)) | 28 | Kronecker, dimension 4 | v2->t, v3->s, a8->p, a9->q | 41 |
| End(R + M(1) + M(3)) | 28 | affine triangle, dimension 7 | v1->m, v2->s, v3->t, a4->p, a3->q, a6->r | 34 |
| End(R + M(1) + M(2) + M(4)) | 45 | Kronecker, dimension 4 | v2->t, v3->s, a10->p, a11->q | 98 |
| End(R + M_4(3)) | 66 | B_4, dimension 9 | v1->s, v2->t, a2->a, a5->w | 25 |

Here `+` denotes direct sum and End uses the note's left-to-right convention.
The verifier checks all 198 relation images, the identity image and arrow
endpoints. Every target generator occurs among the images, proving
surjectivity. QPA then restricts the displayed target modules along these
maps. `generators_with_one=True` selects QPA's vertices-then-arrows list
for quotient sources; it does not insert a duplicate identity image.

For each source the five inflated modules have the identity as their
ordered Hom-dimension table: diagonal one, off diagonal zero. Their
invariants, in source vertex order, are:

| Source parameters | Module dimension vector | Common weight | Each annihilator dimension |
|---|---|---|---:|
| (1,2) | (0,1,1) | (0,-1,1) | 25 |
| (1,3) | (1,1,1) | (0,1,-1) | 22 |
| (1,2,4) | (0,1,1,0) | (0,-1,1,0) | 42 |
| size 4, alpha 3 | (2,4) | (2,-1) | 57 |

The stability and infinitude statements for all parameters have separate
arguments in the note; the five-point Hom tables are finite checks only.

## Finite-cover certificate

The fifth source is End(R + M_3(3)), of dimension 45, with projective
vectors (6,9),(9,21). The fifteen presentations in the note all have zero
shifted endomorphism space, and every consecutive pair has zero shifted
Hom in both directions. This gives 15+30=45 checked dimensions. Every
consecutive determinant is one; the cyclic sectors cover R^2.

The note supplies the additional mathematical step: independent compatible
pairs basicify to silting objects, whose cones cover all these sectors.
A finite set of silting cones therefore covers R^2, implying brick-finiteness.
The fifteen sectors are not asserted to be distinct maximal cones, and no
exact brick count is claimed.

## Scope and validation

All five presentations, four quotient maps, 20 fixed inflated modules,
100 ordinary Hom dimensions and 45 shifted-Hom dimensions passed in one
complete exact rational run, after the QPA preflight. Algebra construction,
endomorphism conversion, relation evaluation, scalar restriction,
annihilators and Hom calculations use QPA. Python only constructs inputs,
orchestrates calls and checks the stated assertions.

No reusable library changed and no independent proof audit was conducted.
The general equal-length Loewy-two obstruction, corner transport, top-action
criterion and all-size Jordan quotient are proved separately. In particular,
the results do not classify arbitrary local-generator endomorphism algebras,
uniserial nonregular top-action modules, or all small Jordan thickenings.
