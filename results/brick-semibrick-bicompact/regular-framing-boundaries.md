# Source–sink boundary fixtures, including regular and nonregular framings

Date: 2026-10-10T23:22:59+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally at the finite scope below

## Question and evidence boundary

Check explicit finite instances of the localized free-algebra upper-boundary
model for source–sink semibricks, including cyclic central algebras, higher
Loewy length, nonmonomial and nonhomogeneous framing relations, nonregular
framings, dependent source lines, and closed-point modules over finite fields.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-10-231342-regular-source-sink-framings-have-free-boundaries.md)
proves the arbitrary-field source–sink theorem separately.
This computation is neither an exhaustive search nor a conjecture refutation.
It has no independent mathematical audit or owner check.

## Program, invocation and backend

Program:
`experiments/brick-semibrick-bicompact/verify_regular_framing_boundaries.py`

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_regular_framing_boundaries.py \
  --output data/brick-semibrick-bicompact/regular-framing-boundaries.json
```

Backend: Python binding of **qpa-rust 0.2.0**, read at runtime from package
metadata. The qpa preflight passed. All algebra and module operations use
that engine. Python constructs the presentations and explicit quotient maps
and orchestrates the checks. Coefficients are exact over Q, F_2 and F_3.
Modules are right modules; paths and row-action matrices are in traversal
order. No random inputs are used.

A rational dual-number pilot passed. During development, scalar-display
comparisons were replaced by exact field-element equality. The quotient-
algebra submodule constructor reports a pinned QPA no-method limitation,
so the nonregular fixtures instead use images of maps from the source
projective, with Hom-basis maps selected by their source coordinates rather
than assumed basis order. These are supported QPA module operations, not a
replacement module engine. The final complete run passed all fixtures and
generated the output below.

## Exact finite scope

For R and K in the proof, d=dim(R/K). The selected characters determine the
framing bricks B_i. All central simples are included in the lower semibrick.

| Specification | R | K | Selected characters | dim A | d |
|---|---|---|---|---:|---:|
| field | k | 0 | one | 6 | 1 |
| dual-numbers | k[x]/(x^2) | 0 | one | 10 | 2 |
| length-four-partial | k[x]/(x^4) | span(x^3) | one | 17 | 3 |
| length-four-full | k[x]/(x^4) | span(x,x^2,x^3) | one | 15 | 1 |
| exterior-free | k<x,y>/(x^2,y^2,xy+yx) | 0 | one | 18 | 4 |
| exterior-linear-mixed | same | span(x+y,xy) | one | 16 | 2 |
| cycle-one-label | k(u -x-> v -y-> u)/(xyx,yxy) | span(xy,yx) | chi_u | 24 | 4 |
| cycle-two-labels | same | span(xy,yx) | chi_u,chi_v | 24 | 4 |
| cycle-nonhomogeneous | same | span(e_v+xy,x,y,yx) | chi_u | 22 | 2 |
| cycle-full | same | span(e_v,x,y,xy,yx) | chi_u | 21 | 1 |
| two-character-laurent | k(u -x-> v) | span(x) | chi_u,chi_v | 13 | 2 |

All eleven specifications passed over each of the three fields. For each
specification the program tests up to four deterministic binary-coordinate
hyperplanes in the source of the sink injective, retaining those transverse
to every selected framing brick. The exact chosen functionals and resulting
arrow matrices are in the output. This gives 26 scalar modules per field,
78 in total; no exhaustive hyperplane census is claimed.

For the dual-number and two-character-Laurent specifications, the program
also tests a degree-two closed point over each field, six modules in total.
The defining polynomial is z^2+z+1 over Q and F_2, and z^2+1 over F_3.
These polynomials are irreducible and have nonzero constant term. In
particular the Laurent fixture over F_2 has only one scalar character,
but the degree-two fixture already supplies a further upper label.

Two further nonregular specifications are checked over all three fields:

- `nonregular-one-path`: arrows a,b:0->v and c:v->infinity, relation ac=0.
  Its algebra dimension is seven and endpoint path-space dimension is one.
  The lower generator consists of S_v and the unique simple-top S_0,
  simple-socle S_infinity framing brick. One scalar upper label is checked.
- `nonregular-dependent-lines`: arrows a,b:0->v and c,d:v->infinity,
  relations ac=bd=0. Its algebra dimension is nine and endpoint path-space
  dimension is two. The lower generator is S_v plus the three source-line
  bricks for (1,0),(0,1),(1,1) inside the sink injective. One binary-coordinate
  scalar label is checked over Q and F_3, and none exists over F_2. A
  degree-two label is checked over every field. The upper model is
  k[z,z^(-1),(1+z)^(-1)], whose F_2 scalar locus really is empty; the closed
  point z^2+z+1 survives all three invertibility conditions.

In total the run checks thirteen specifications per field and **92 boundary
modules: 83 scalar and nine degree-two modules**. The scalar totals are
28,27,28 over Q,F_2,F_3, respectively, and there are three degree-two
modules over each field. No exhaustive matrix-module census is claimed.

## Checked invariants

For every specification and field:

- Central and framed algebra dimensions, including the predicted dimension
  4 dim(R)+2-dim(K) for regular framings and dimensions seven and nine for
  the two additional presentations.
- The complete Hom matrix of the specified lower semibrick is the identity.
- For regular framings the sink injective has dimension vector
  `(d, dim(e_1 R),...,dim(e_n R),1)` and one-dimensional endomorphisms.
  In the two nonregular fixtures it has dimensions `(d,d,1)`, and the
  framing bricks are constructed as QPA images of maps from the source
  projective; their simple tops and simple socles are checked.
- Each selected hyperplane functional gives an epimorphism from that
  injective to the source simple, nonzero on every B_i->injective map.
- Its kernel U has End dimension one, self-Ext-one dimension d-1, and
  Hom(D,U)=Ext^1(D,U)=0 for every displayed lower brick D.
- The socle of U is the sink simple, and its socle quotient has zero sink
  component. Thus this quotient lies in the Serre subcategory generated
  by the source and central simples, which the proof places inside T(M).
- Distinct scalar sample kernels have zero cross-Hom.

For each degree-two fixture, the kernel of the explicitly recorded map
`injective^2 -> source-simple^2` has End and self-Ext-one dimensions both
two, satisfies the same Hom/Ext-one vanishing, and has socle equal to two
copies of the sink simple. Its cross-Hom with every scalar sample is zero
in both directions. The proof's normal form identifies its endomorphisms
with the stated quadratic field; the dimension check alone is not used as
a division-ring test.

The complete upper-label classification and infinitely many closed points
are proved in the note, not inferred from these finitely many modules.

## Local output manifest

Output, intentionally untracked:
`data/brick-semibrick-bicompact/regular-framing-boundaries.json`

The JSON contains engine/version and program hash, every central presentation
and K-generator list, selected characters, algebra and injective dimensions,
all sample functionals and arrow matrices, and the checked Hom/Ext/socle data.
It can be regenerated by the command above without this local copy.

- Output SHA-256:
  `c6893192a30f34b24afea591b7d449ad6f0622421a7f86843002805325caf8b1`
- Program SHA-256:
  `2aee4c1952bf50f454a4889c5f86c2014e5107a93c2f13bb7cb7fbb086b3a4b5`
