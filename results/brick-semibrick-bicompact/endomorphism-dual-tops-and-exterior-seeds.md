# Dual-top and skew exterior endomorphism certificates

Date: 2026-10-11T11:10:15+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally for the exact rational scope below.
General arguments are proved/agent, not independently audited or owner-checked.
No Demonet counterexample is claimed.

## Mathematical outcome

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-11-111015-dual-top-tests-and-skew-exterior-seeds.md)
strengthens the cyclic-summand obstruction to unequal lengths, strengthens
the top-action test to include the top of the module dual, and proves a
uniform stable-family quotient for non-invariant line quotients in skew
exterior dimension at least four. Two lower-dimensional higher-Loewy
endomorphism algebras are instead brick-finite by complete fan covers.

## Reproduction manifest

- Program: [`verify_endomorphism_dual_tops_and_exterior_seeds.py`](../../experiments/brick-semibrick-bicompact/verify_endomorphism_dual_tops_and_exterior_seeds.py).
- Maintained inputs: [`ringel_zhang_qpa.py`](../../lib/ringel_zhang_qpa.py) and
  [`two_term_complexes_qpa.py`](../../lib/two_term_complexes_qpa.py).
- Backend: qpa-rust 0.2.0, imported as `qpa`; release read at runtime.
- Runtime: Python 3.12.11, Linux / WSL2 x86_64.
- Field: exact Q. The proof note explains the conclusions over C and keeps
  the general algebraically closed-field theorems separate from the finite
  rational checks.
- Modules: right modules and row matrices. Endomorphism paths compose
  left to right. Two-term complexes are in degrees -1 and 0.
- All endomorphism presentations use QPA's basic-module conversion, assert
  `relations_may_be_incomplete` is false, and check the specified dimension.
- Quotient maps: fixed generator images below, with every unlisted
  generator sent to zero. Vertices, unit, arrow endpoints, all relation
  images and surjectivity onto the target generators are checked.
- Module sample parameters: -2,-1,0,1,2 for each of seven families.
- Finite-cover differentials: the specified projective formats and QPA's
  ordered Hom bases, with `random.Random(9217)` reset in every format and
  `randrange(-100,101)` used once per coefficient. There is no retry or
  genericity assertion in the closed verifier.
- Rank-three coverage input: the eighteen fixed edge subdivisions in the
  verifier, applied to the complete 48-cone signed coordinate-order fan.
  The verifier does not rerun the exploratory refinement search.
- Local output: `data/brick-semibrick-bicompact/endomorphism-dual-tops-and-exterior-seeds.json`.
- Successful complete run: 2026-10-11T11:08:27+09:00.
- SHA256 of that output:
  `572b71ee44f6e8d29411b09ee702b4eb79d5e1f894dd8e1fee54dace02458f19`.
  This hash includes the run timestamp and is not a compatibility gate.

From the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_endomorphism_dual_tops_and_exterior_seeds.py
```

The JSON is local and untracked. Its full deterministic input recipe,
expected invariants, code and supporting proof are tracked.

## Four quotient certificates

The local base in this table is the six-dimensional opposite Ringel--Zhang
algebra with q=2. The module L is the seven-dimensional flag module in
Section 3 of the note. M(alpha) is the three-dimensional cyclic module from
the maintained model. The two-dimensional modules Z,U have only the
following nonzero actions on a generator: Z has x nonzero; U has x twice
y. Both have one-dimensional radical.

For a Kronecker target use p,q:s->t. For a triangle use p:s->m, q:m->t and
r:s->t. For B use loops u,v at s, an arrow a:s->t and all quadratic loop
products zero. The source labels are QPA's ordered quiver labels.

| Source | Dimension | Target and nonzero generator images | Relation images |
|---|---:|---|---:|
| End(R+L) | 36 | B: v1->t, v2->s, a5->u, a6->v, a4->a | 48 |
| End(R+M(3)+Z) | 25 | triangle: v1->m, v2->t, v3->s, a6->p, a2->q, a7->r | 33 |
| End(R+M(1)+U) | 25 | Kronecker: v2->t, v3->s, a7->p, a8->q | 25 |
| End(R+M(2)+U) | 26 | triangle: v1->m, v2->t, v3->s, a5->p, a3->q, a6->r | 14 |

Here `+` means direct sum and End has the stated composition convention.
All 120 relation images vanish. Each target generator is an image, proving
surjectivity; QPA then restricts the five target modules to the source.
All four 5-by-5 Hom-dimension matrices are the identity.

The first family's source dimension vector and weight are (1,2),(-2,1).
For the triangle cases they are (1,1,1),(0,-1,1); for the Kronecker case
(0,1,1),(0,-1,1). Annihilator dimensions are respectively 31,19,22,20.
The infinite-family and stability arguments are separate proofs, not
extrapolations from five rational parameter values.

The flag module additionally has End dimension 16, top dimension three,
and module-dual top dimension five. The associated framed projective on
the opposite endomorphism algebra has radical layers

    (1,0), (0,1), (0,2), (0,2),

confirming the non-uniserial dual-top action at its finite scope.

## Three skew exterior stable-family fixtures

Let R have four generators with x_i^2=0 and
`x_i x_j+(c_j/c_i)x_j x_i=0` for i<j. Put N=R/(x1+x2+x3+x4)R.
The fixture eigenvalues and endomorphism dimensions are:

| Eigenvalues c | dim R | dim N | dim End(N) | dim End(R+N) |
|---|---:|---:|---:|---:|
| (1,2,3,5) | 16 | 8 | 5 | 37 |
| (1,1,2,2) | 16 | 8 | 5 | 37 |
| (1,-1,1,-1) | 16 | 8 | 6 | 38 |

For each algebra the verifier dualizes the injective at the N-vertex,
forms its largest quotient with one-dimensional source, and kills its
third radical power. The resulting projective-frame module has layers

    (0,1), (1,0), (2,0).

It then quotients by five specified lines in the two-dimensional socle and
dualizes. The resulting right modules all have dimension vector (2,1),
socle (0,1), and the identity as their Hom-dimension matrix. Their
annihilator dimensions are 32,32,33 respectively. The common stable weight
is (1,-2). These checks support the separately stated uniform quotient
argument in Section 4 of the note.

## Complete finite covers

The remaining two presentations use the three-generator skew exterior
algebra with eigenvalues (1,2,3). They are End(R+R/aR), of dimension 19,
and End(R+R/aR+R/bR), of dimension 34, where

    a=x1+x2+x3,        b=x1+2x2+5x3.

The rank-two certificate has ten presentations and ten consecutive sectors,
with 30 shifted-Hom dimensions checked. The rank-three certificate has
44 presentations and 84 cover cones, with 296 shifted-Hom dimensions
checked. Every checked dimension is zero. Every cover cone has determinant
of absolute value one.

The proof note explains why the initial signed coordinate-order fan covers
R^3, why the eighteen fixed edge subdivisions preserve coverage, and why
these compatible full-rank collections lie in silting cones. A finite
complete silting-cone cover implies brick-finiteness. The listed cover
cones and presentation vectors need not be maximal cones or indecomposable
rays, and no exact brick count is asserted.

## Exact scope

One complete closed run passed after the session's QPA preflight: nine
presentations, four quotient maps, 120 relation images, 35 fixed modules,
175 ordinary Hom dimensions and 326 shifted-Hom dimensions. QPA performs
all algebra and module operations; Python supplies inputs, exact elementary
cone subdivisions, assertions and serialization. No reusable library or
environment file changed in this work.

The general unequal-length theorem, module-dual top quotient, and arbitrary-
sigma skew exterior quotient are proved separately. The computations do not
classify every higher-Loewy generator or every three-generator skew exterior
configuration. They establish no counterexample to the active goal.
