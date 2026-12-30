# Three dimension-19 rank-three ordinary-chart closures over GF(2)

Date: 2026-07-24T16:34:09+09:00
Agent: codex, with independent full audits of the first two boxes by
`rank3_g3_independent_audit` and an independent overlap/cost audit of the
third by `rank2_g4_independent_audit`
Status: verified-computationally

## Scope correction

The computation below exactly closes the stated ordinary length-first
Gröbner presentation charts. It was initially described as closing complete
arithmetic radical-layer profiles. That identification is not valid for an
inhomogeneous ordinary basis, because normal-word path-length counts need
not equal radical-layer dimensions. The corrected complete filtered
enumeration and full-profile conclusions are in
[`rank-three-dimension19-arrow7-radical-filtered-correction.md`](rank-three-dimension19-arrow7-radical-filtered-correction.md).

## Question and scope

The computation exhausts three complete ordinary-order presentation charts
over `GF(2)` inside the dimension-19, exactly-three-simple,
determinant-minus-one frontier. For each chart it asks whether any quotient
has `gldim<=3`.

The three boxes are identified by their full triples `(C,R,(H_d))` in the
machine-readable artifacts, not by unstable list indices. Their sizes are
named `468`, `4200`, and `43008` below.

## Conventions and encoding

- Repository Cartan rows index terminal simples and columns index projective
  sources.
- `R[source][target]` is the number of fixed labeled arrows
  `source->target`.
- `H_d[target][source]=dim e_target J^d/J^(d+1)e_source`.
- Paths multiply left-to-right and use fixed length-left-lex order.
- For every compatible factorial normal language, the program enumerates
  every completely reduced admissible tail coefficient over `GF(2)`.

For a fixed path order, every admissible ideal has a unique completely
reduced Gröbner basis. Its normal monomials form one enumerated factorial
language, and its lower parallel normal tails give one coefficient vector.
Thus the raw boxes exhaust the ideals in their displayed fixed labeled
profiles. Isomorphic duplicates may occur; these are not
algebra-isomorphism orbit counts.

Exact overlap reduction first enforces the Gröbner equations. Every surviving
quotient is then checked in QPA for admissibility, dimension `19`, and its
prescribed Cartan matrix.

## Implementation

- Program:
  [`rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py)
- Maintained combinatorics and QPA adapter:
  [`lib/cartan_search`](../../lib/cartan_search)
- Bounded-resolution API:
  [`bounded_global_dimension_qpa.py`](../../lib/bounded_global_dimension_qpa.py)
- Engine: `qpa-rust` Python package `0.1.0`
- Coefficient field: `GF(2)`
- Module side: QPA right modules
- Nondeterminism: none

The first two boxes were run together:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py \
  --frontier data/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.json \
  --cells 468 4200 \
  --output data/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-first-two.json
```

The `43008` box was checkpointed by its twelve factorial languages with
`--cells 43008 --language-index i`, then combined with the same program's
`--combine-parts` mode. Each part recorded any within-bound coefficient
vector immediately; none occurred. A direct reproduction command is:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py \
  --frontier data/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.json \
  --cells 43008 \
  --output data/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-next-43008.json
```

## Exact result

| Box | Factorial languages | Raw assignments | Overlap rejected | Valid quotients | Nonzero right `Omega^4` | Within bound |
|---:|---:|---:|---:|---:|---:|---:|
| 468 | 24 | 468 | 279 | 189 | 189 | 0 |
| 4,200 | 64 | 4,200 | 2,985 | 1,215 | 1,215 | 0 |
| 43,008 | 12 | 43,008 | 39,186 | 3,822 | 3,822 | 0 |
| **Total** | **100** | **47,676** | **42,450** | **5,226** | **5,226** | **0** |

For every valid quotient, the bounded-resolution API finds a nonzero fourth
syzygy of a right simple. The recorded `Omega^4` tuples are right-module
dimension vectors in vertex order `(v0,v1,v2)`. The artifacts retain the
exact per-language counts and first-witness distributions.

Finite left and right global dimensions agree for finite-dimensional
algebras. Therefore a nonzero right `Omega^4` contradicts left
`gldim<=3`, which is finite. Every quotient in all three binary
presentation charts consequently has

```text
gldim(A)>3.
```

The first two boxes were independently regenerated with a numerical overlap
reducer rather than the maintained symbolic ANF equations; all
`189+1,215` QPA outcomes and witness distributions matched. For the third
box, an independent enumerator reproduced `12` languages,
`43,008` raw assignments, and `3,822` overlap-valid points, then checked a
stratified QPA sample and the complete largest valid language. The remaining
third-box module computations use the same selected QPA engine as the
maintained exhaustive run; they are not an independent homology
implementation.

## Output

- First two boxes:
  `rank-three-dimension19-arrow7-gldim3-gf2-first-two.json`
- Third box:
  `rank-three-dimension19-arrow7-gldim3-gf2-next-43008.json`

## Canonical implications

- Close these three ordinary-order presentation charts at `gldim<=3` over
  `GF(2)`.
- Use the corrected radical-filtered result, not this chart computation, for
  numerical radical-profile counts.
