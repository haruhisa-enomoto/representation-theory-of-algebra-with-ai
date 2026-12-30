# Computation: complete `GF(2)` closure of the short `G43/A42` cell

Date: 2026-07-23T15:48:00+09:00
Scope audited: 2026-07-23T16:49:51+09:00
Agent: codex, with enumeration and promotion by `g43a42_classifier` and an
independent audit by `dim16_22_quadratic_classifier`
Status: verified-computationally

## Question and scope

The computation exhausts the remaining dimension-sixteen `(2,3)` cell over
`GF(2)`:

```text
C=[[3,4],[4,5]],
G=(dim R0^gr,dim R1^gr)=(4,3),
Aker=(dim R0^act,dim R1^act)=(4,2),
layers (2,3 | 2,1 | 0,1),       J^5=0.
```

It enumerates every labeled coefficient tensor after the proved
arbitrary-field reduction to the unique small quadratic-kernel orbit. The
finite scope includes all two-dimensional actual large kernels `S`, all
three-dimensional graded large kernels `T` containing `S`, every actual
one-dimensional `Y-X-Y` cubic quotient, every compatible quartic functional,
and the nonzero tail with kernel `S`. It imposes the four exact-kernel tests,
the two tests valid on `T`, the required cubic dimensions, and quartic
associativity.

The cubic-tightness lemma in the companion arbitrary-field analysis proves
that the universal small-oriented cubic quotient automatically has dimension
two, so there is no omitted `qX>2` stratum with new minimal cubic relations.
This is a complete finite-field closure of the tensor universe. It is not by
itself an arbitrary-field classification of the residual data.

## Conventions and encoding

The quiver and bit orders are

```text
a,b:v0->v1,       c,d,e:v1->v0;
XY: ac,ad,ae,bc,bd,be;
YX: ca,cb,da,db,ea,eb;
longer words: left-major lexicographic alternating words.
```

Paths multiply in left-to-right traversal order. QPA's cycle search uses
right modules for the presented algebra.

The theory note uses

```text
R=<ad,ae,bc,ac+bd>,       bit basis (17,8,4,2).
```

The computation uses the equivalent representative

```text
R=<bd,ac+bc,ae,ac+ad>,    bit basis (16,9,4,3).
```

The change of `Y` basis

```text
c->d,       d->c+d,       e->e
```

with inverse columns `(3,1,4)` transports the first relation space to the
second. The verifier checks both directions before enumerating.

For every constructed row it asserts

```text
admissible=True,
dimension=16,
Loewy length=5,
Cartan matrix=[[3,4],[4,5]].
```

The verifier asserts the forced universal small cubic dimension two and that
every viable tensor has cubic functional tensor rank one and right factor
`b*e*`.

## Implementation

- Program:
  [`two-point-g43-a42-complete-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/two-point-g43-a42-complete-gf2-python-qpa.py)
- Reusable exact binary linear algebra:
  [`gf2.py`](../../lib/cartan_rank_two/gf2.py)
- Backend and version: QPA Python binding, `qpa-rust 0.1.0`
- Python: `3.12.11`, run through `uv`
- Coefficient field: `GF(2)`
- Determinism: exhaustive enumeration with canonical binary subspace bases,
  sorted iteration, and no random seed
- Exact successful command from the repository root:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/two-point-g43-a42-complete-gf2-python-qpa.py \
  --stage all \
  --output /tmp/g43-a42-complete-promoted.json
```

The numerical certificate is the output of that run; its metadata was later
expanded to cite the cubic-tightness scope. The full run took `49.24` seconds
with peak resident memory `85,720 KiB`. The QPA Python preflight had passed
earlier in the same session.

Focused maintenance checks after promotion were:

```bash
PYTHONPATH=. uv run pytest -q tests/test_cartan_rank_two.py
uv run ruff check \
  lib/cartan_rank_two/gf2.py \
  lib/cartan_rank_two/__init__.py \
  tests/test_cartan_rank_two.py \
  experiments/cartan-determinant-counterexample/two-point-g43-a42-complete-gf2-python-qpa.py
uv run ruff format --check \
  lib/cartan_rank_two/gf2.py \
  lib/cartan_rank_two/__init__.py \
  tests/test_cartan_rank_two.py \
  experiments/cartan-determinant-counterexample/two-point-g43-a42-complete-gf2-python-qpa.py
```

They report `11 passed`, clean Ruff checks, and clean formatting.

## Output

- Machine-readable certificate:
  `two-point-g43-a42-complete-gf2.json`
- Verifier: the experiment program above regenerates the whole combined
  grading and cycle certificate
- Decisive structural invariants:

```text
labeled tensors:                                  578
distinct T spaces:                                 25
distinct (T,F,ell) triples:                         89
T orbits under the order-four stabilizer of R:      13
```

All `578` completely reduced relation bases are distinct; they realize `529`
distinct grading support patterns.

## Result

The exact gauge partition is

```text
qY=1: removable  28, nonremovable   0
qY=2: removable 127, nonremovable 212
qY=3: removable  58, nonremovable 153
total: removable 213, nonremovable 365.
```

The `213` removable tails become path-length graded after the proved cubic
arrow gauge. Among the `365` nonremovable rows, `192` have a positive arrow
weight and `51` more have a recursive Saorin guard. The remaining `122` rows
all have QPA-certified syzygy-summand cycles whose access and cycle edges were
recomputed as direct-summand inclusions.

Cycle lengths are

```text
qY=2: length 1:2, length 2:46, length 4:8;
qY=3: length 1:30, length 3:36.
```

Thus

```text
213 gauge-removable
+243 positive-weight or Saorin-guard
+122 syzygy-cycle
=578 closed tensors.
```

No algebra in this exact `GF(2)` cell can have finite global dimension and
Cartan determinant `-1`.

## Canonical implications

- Mark the final `(2,3)` cell closed over `GF(2)` in precisely the finite
  tensor scope above; cubic tightness proves that no larger universal-small-
  cubic stratum was omitted.
- Keep the cell open over arbitrary fields at the residual normal form in the
  companion theory note.
- Direct further counterexample search to the `(3,3)` arrow pair while a
  separate symbolic attack on the remaining arbitrary-field triples has
  useful expected value.
