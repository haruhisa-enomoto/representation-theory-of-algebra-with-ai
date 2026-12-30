# Structured bounded-unrolling pathologies over `GF(3)`

Date: 2026-08-24T22:02:27+09:00
Agent: codex
Status: verified-computationally in the exact finite scopes below; the
Rickard--Schofield all-padding reduction is proved/agent

## Conventions

- Engine: `qpa` Python binding, version `0.1.0`.
- Field: `GF(3)`.
- Module side: right modules.
- Path products: QPA's left-to-right traversal convention.
- Every converted endomorphism presentation is complete at relation-search
  bound `10`.
- Simple resolutions use the exact direct-summand recurrence classifier at
  class bound `256`.
- The QPA preflight passed in this session.

## Cluster-tilted `D5`

The host is the 15-dimensional cluster-tilted algebra

```text
c -> x -> z -> c,   c -> y -> z -> c,   z -> t,
(bf,fa,ef,fd,ab+de).
```

It has exactly 20 indecomposable modules, all tau-rigid.  Their minimal
projective presentations together with the five shifted projectives give the
25 indecomposable two-term presilting atoms.  The compatibility graph has
exactly 182 maximal five-subsets, the generalized Catalan number of type
`D5`, so the cluster census is exhaustive.

Adjoining every subset of the five disk projectives gives the following
full-cluster determinant distribution:

```text
det       0     1     2    4
count   556  2396  2508  364
```

In particular, no full cluster has negative determinant.  Across all
nonempty presilting faces and all disk subsets of total rank at least two,
the determinant distribution is

```text
det       -1      0      1     2    4
count     444   6910  23116  7959  970.
```

The 444 negative cases occur in ranks `2,3,4,5,6` with counts
`5,44,138,178,79`.  Every one has an exact nonprojective syzygy-summand
cycle, closing within at most six isomorphism classes.  Thus all 444 have
infinite global dimension.

## Liu--Zhou's directed noncompletable complex

Let

```text
1 --x1,y1--> 2 --x2,y2--> 3,
(x1 x2, y1 y2),
```

and take the indecomposable module with one-dimensional vertex spaces and
nonzero maps `x1=y2=1`, `y1=x2=0`.  Its minimal projective resolution is the
three-term noncompletable presilting complex of Liu--Zhou.  In the three-layer
Chang--Tang unrolling, all six disk projectives are compatible.  Every one
of the 120 selections of total rank at least two from the disks and the
complex has Hom determinant `+1`.  Noncompletability by itself therefore
does not create a Cartan orientation defect in this directed example.

## Rickard--Schofield's noncompletable complex

Let `A` be the nine-dimensional finite-global-dimension algebra

```text
1 --a--> 2 --b,c--> 3 --d--> 1,
(ab,cd,da).
```

The simple `S_1` has projective dimension two, is self-orthogonal, and its
minimal projective resolution is the Rickard--Schofield presilting complex
which has no generalized-tilting completion.  Place that three-term complex
as `X_s` in degrees `s,s+1,s+2` of `A tensor R_N`.  Exactly the `3N` disk
projectives are compatible with `X_s`; the three terminal stalk projectives
are not.

The exact local screens are:

| `N` | `s` | determinant `-1` | determinant `0` | determinant `+1` | verdict on all negative cases |
|---:|---:|---:|---:|---:|---|
| 2 | 0 | 6 | 72 | 42 | infinite global dimension |
| 3 | 0 | 36 | 688 | 289 | infinite global dimension |
| 3 | 1 | 36 | 688 | 289 | infinite global dimension |
| 4 | 1 | 216 | 6176 | 1786 | infinite global dimension |

All 294 negative endomorphism algebras were converted and certified.  The
largest simple-syzygy summand graph in the universal interior window used ten
isomorphism classes.

### All-padding reduction

Order disk projectives by their line layer.  Their Hom matrix is block lower
bidiagonal; each diagonal block is

```text
C(A) = [1 1 1]
       [1 1 0]
       [1 2 1].
```

Every principal minor of this matrix is `0` or `1`.  More explicitly, among
the eight subsets of one disk layer, six have determinant one and two have
determinant zero.  The complex `X_s` has no chain maps to or from disk layers
outside the four-layer window with disk indices
`s-1,s,s+1,s+2` (after deleting nonexistent boundary indices).

Consequently, adjoining a farther selected disk layer is an iterated
one-sided triangular extension.  On Cartan determinants it multiplies by a
principal minor `0` or `1`.  If the full determinant is `-1`, every exterior
factor is one and the determinant-`-1` part already lies in the four-layer
local window.  The diagonal algebra of that local window is a triangular
factor of the full endomorphism algebra, so finite global dimension of the
full algebra would force finite global dimension of the local factor.

The `N=4,s=1` census exhausts that universal interior window, including
arbitrary deletion of either boundary disk layer; its 216 negative cases all
have infinite global dimension.  It therefore follows for every `N>=2`,
every `0<=s<=N-2`, and every compatible disk subset that

```text
det C(End(X_s plus selected disks)^op)=-1
    implies
gldim End(X_s plus selected disks)^op=infinity.
```

Thus lengthening or translating the Rickard--Schofield complex inside a
Chang--Tang line cannot produce a Cartan determinant counterexample.

## Reproduction

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_cluster_tilted_d5.py \
  --output data/cartan-determinant-counterexample/bounded-unrolling-cluster-tilted-d5.json
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rickard_schofield.py \
  --atom liu-zhou --length 2 --start 0 \
  --output data/cartan-determinant-counterexample/bounded-unrolling-liu-zhou-n2.json
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rickard_schofield.py \
  --length 2 --start 0 \
  --output data/cartan-determinant-counterexample/bounded-unrolling-rickard-schofield-n2-s0.json
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rickard_schofield.py \
  --length 3 --start 0 \
  --output data/cartan-determinant-counterexample/bounded-unrolling-rickard-schofield-n3-s0.json
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rickard_schofield.py \
  --length 3 --start 1 \
  --output data/cartan-determinant-counterexample/bounded-unrolling-rickard-schofield-n3-s1.json
uv run python experiments/cartan-determinant-counterexample/verify_bounded_unrolling_rickard_schofield.py \
  --length 4 --start 1 \
  --output data/cartan-determinant-counterexample/bounded-unrolling-rickard-schofield-n4-s1.json
```

The six named `data/` files are local and ignored by Git.
