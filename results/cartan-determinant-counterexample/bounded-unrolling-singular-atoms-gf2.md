# Bounded-unrolling screens for two singular atoms over `GF(2)`

Date: 2026-08-24T21:13:59+09:00
Agent: codex
Status: verified-computationally in the exact scopes below

## Question and conventions

Chang--Tang turn a bounded complex of projective modules into an ordinary
module over `A tensor R_N`, with disk complexes supplying projective
summands.  These computations test whether the same bounded unrolling can
retain a negative Cartan orientation while eliminating the infinite
resolution inherited from a singular input algebra.

- Field: `GF(2)`.
- Module side: right modules.
- Path products: QPA's left-to-right traversal convention.
- Backend: `qpa` Python binding, version `0.1.0`.
- QPA preflight: passed.
- The runs are deterministic and use no random seed.

## Bidirected `A3` atom

The first atom is the seven-dimensional radical-square-zero bidirected `A3`
algebra, with

```text
C(A) = [1 1 0]
       [1 1 1]
       [0 1 1],       det C(A)=-1.
```

Tensoring with the one-arrow algebra gives a 21-dimensional, six-simple
ambient algebra.  The separated differential quiver for minimal two-term
complexes is the disjoint union of two Dynkin `A3` quivers, so the program's
twelve-object pool is exhaustive.  Among all `220` triples, exactly `20` are
presilting.  After adjoining the three disk projectives, every resulting Hom
matrix has determinant `+1`; none admits a fixed-point-free permutation of
its six summands preserving that matrix.

The same verifier exhausts the `20` possible placements of the disk block in
the exact six-by-six Green target of Claim 67.  They split as follows:

```text
 8  singular disk blocks with an impossible nonconstant cross column
 8  invertible disk blocks forcing a negative projective multiplicity
 4  invertible disk blocks forcing a contractible or decomposable unit pair
```

Thus that exact target is not the Hom/Cartan matrix of any standard rank-six
Chang--Tang unrolling.

Program:
[`verify_bounded_unrolling_bidirected_a3.py`](../../experiments/cartan-determinant-counterexample/verify_bounded_unrolling_bidirected_a3.py)

Machine-readable output:
`data/cartan-determinant-counterexample/bounded-unrolling-bidirected-a3.json`
(local and ignored by Git).

## Rank-two one-forward/two-backward atom

The second atom is the five-dimensional radical-square-zero algebra with one
arrow `a -> b` and two arrows `b -> a`, with

```text
C(A) = [1 2]
       [1 1],         det C(A)=-1.
```

Its three-layer tensor presentation has dimension `25` and six simples.  The
structured pool contains every indecomposable minimal complex with connected
support in degrees `0,1,2`, at most one indecomposable projective in each
occupied degree, and nonzero differentials.  Together with the four disk
projectives, the self-orthogonal catalog has twelve objects.  Exact `Ext^1`
and `Ext^2` tests give `275` compatible basic subsets of rank at least two:

```text
rank       2   3   4   5  6
subsets   47  88  87  44  9
```

Their Hom determinants split as `139` instances of `+1` and `136` instances
of `-1`.  QPA converted all `136` negative cases to complete quiver-algebra
presentations at relation bound eight.  For every case, a simple resolution
has a closed nonprojective syzygy-summand cycle.  All explored summand graphs
closed using at most four isomorphism classes, far below the supplied class
bound `128`.  Hence all `136` negative endomorphism algebras have infinite
global dimension.  This includes all nine full-rank standard unrollings and
all `127` negative proper-boundary selections.

Program:
[`verify_bounded_unrolling_rank2_atom.py`](../../experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rank2_atom.py)

Machine-readable output:
`data/cartan-determinant-counterexample/bounded-unrolling-rank2-atom.json`
(local and ignored by Git).

## Reproduction

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_bidirected_a3.py \
  --output data/cartan-determinant-counterexample/bounded-unrolling-bidirected-a3.json
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rank2_atom.py \
  --output data/cartan-determinant-counterexample/bounded-unrolling-rank2-atom.json
```

Both programs reconstruct their algebras and assert all dimensions, Cartan
matrices, Ext gates, census counts, determinant distributions, relation
completeness, and resolution classifications before emitting JSON.
