# Dimension-19 rank-three 68,160-point ordinary-chart closure over GF(2)

Date: 2026-07-24T16:46:40+09:00
Agent: codex, with independent language and overlap audit by
`rank2_g4_theory`
Status: verified-computationally

## Scope correction

The computation below exactly closes one ordinary length-first Gröbner
presentation chart. It was initially described as the complete arithmetic
radical profile. For an inhomogeneous ordinary basis, normal-word
path-length counts need not equal radical-layer dimensions. The corrected
radical-filtered enumeration in
[`rank-three-dimension19-arrow7-radical-filtered-correction.md`](rank-three-dimension19-arrow7-radical-filtered-correction.md)
proves the stronger and properly scoped result that the whole arithmetic
profile is path-length graded and has infinite global dimension over every
field.

## Question and scope

This computation exhausts one complete ordinary-order presentation chart
over `GF(2)` in the dimension-19, exactly-three-simple,
determinant-minus-one frontier. Its normal-word path-length data are

```text
C = [[1,1,2],
     [3,2,4],
     [2,1,3]],

R = [[0,1,1],
     [1,0,1],
     [1,2,0]],

H_1 = [[0,1,1], [1,0,2], [1,1,0]],
H_2 = [[0,0,1], [2,1,1], [1,0,2]],
H_3 = [[0,0,0], [0,0,1], [0,0,0]].
```

Here `R[source][target]` is the arrow multiplicity and
`H_d[target][source]=dim e_target J^d/J^(d+1)e_source`.

The conclusion is specific to this fixed labeled ordinary-order chart and
`GF(2)`. It is not a closure of the full dimension-19 frontier and, by
itself, does not prove infinite global dimension.

## Exact presentation universe

With fixed length-left-lex arrow order, the chart has `46` factorial
normal languages. Their completely reduced tail-coordinate distribution is

```text
c=6:1, c=7:2, c=8:5, c=9:10,
c=10:12, c=11:10, c=12:5, c=13:1.
```

The resulting `68,160` raw coefficient vectors are exhaustive at the ideal
level for this fixed order. Isomorphic duplicates may occur.

Exact overlap reduction leaves `5,844` valid reduced Gröbner bases and
rejects `62,316`. QPA checks every valid quotient to be admissible of
dimension `19` with the prescribed Cartan matrix.

## Bounded QPA result

Every one of the `5,844` valid quotients has a nonzero fourth syzygy of a
right simple:

```text
raw assignments          68,160
overlap rejected         62,316
valid quotients           5,844
nonzero right Omega^4     5,844
within gldim<=3               0.
```

The artifact records `40` first-witness dimension vectors, in vertex order
`(v0,v1,v2)`, whose multiplicities sum to `5,844`.

An independent numerical critical-pair reducer, not importing the maintained
symbolic ANF implementation, reproduced all `46` per-language counts and
the exact `68,160 -> 5,844` overlap reduction. Its stratified 16-point QPA
timing sample also exceeded the bound throughout. The remaining module
computations are the maintained exhaustive QPA run, not an independent
homology implementation.

Finite left and right global dimensions agree for finite-dimensional
algebras. Hence a nonzero right `Omega^4` contradicts left
`gldim<=3`, and every quotient in this chart has

```text
gldim(A)>3.
```

## Implementation

- Program:
  [`rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py)
- Maintained combinatorics and QPA adapter:
  [`lib/cartan_search`](../../lib/cartan_search)
- Engine: `qpa-rust` Python package `0.1.0`
- Field: `GF(2)`
- Module side: right
- Path products: left-to-right
- Nondeterminism: none
- Direct reproduction command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-python-qpa.py \
  --frontier data/cartan-determinant-counterexample/rank-three-gldim3-frontier-d14-d19.json \
  --cells 68160 \
  --output data/cartan-determinant-counterexample/rank-three-dimension19-arrow7-gldim3-gf2-next-68160.json
```

The recorded run used `--language-index i` for `0<=i<46`, one atomic output
per language, followed by `--combine-parts`. This ensured that any
within-bound coefficient vector would be retained immediately; none
occurred.

## Output

The complete machine-readable record is
`rank-three-dimension19-arrow7-gldim3-gf2-next-68160.json`.
It contains every per-language count, the aggregate witness distribution,
software conventions, and exact checkpoint merge command.

## Canonical implications

- Close this ordinary-order presentation chart at `gldim<=3` over `GF(2)`.
- Use the corrected radical-filtered result for the complete arithmetic
  profile and current numerical frontier.
