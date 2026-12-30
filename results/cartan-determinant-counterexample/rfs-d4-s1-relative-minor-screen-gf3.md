# RFS `(D4,1,1)` relative-minor screen over `GF(3)`

## Status

Verified-computationally for the exact finite scope below.  This is an
obstruction result, not a Cartan counterexample: every negative selected set
of cardinality at most three has infinite relative resolution dimension.

## Command and environment

Run from the repository root:

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  tools/research_preflight.py --profile qpa --json
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/rfs-d4-relative-minor-screen/verify.py
```

The QPA preflight passed.  The exact engine was the QPA Python binding to
the qpa-rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  Computations use right
modules over `GF(3)`.  The stable mesh-minor calculation is integral and
coefficient-independent.

## Host

The verifier constructs Asashiba's standard RFS algebra of type
`(D4,1,1)`.  It has a centre `c`, three leaves `a,b,g`, one arrow in each
direction along each arm, the three centre cycles identified, all six cross
leaf paths zero, and the source-faithful same-arm paths of length three
zero.  QPA obtains

```text
dim A = 14,
C(A) = [[2,1,1,1],
        [1,2,0,0],
        [1,0,2,0],
        [1,0,0,2]],
det C(A) = 4.
```

All four indecomposable projectives are injective.  The complete catalog
through length six stabilizes at 24 indecomposable modules: four projective
and 20 stable.  The irreducible-morphism graph is `Z D4/<tau^5>`.

## Exact mesh-orbit census through cardinality three

For a selected set `T`, the determinant means the complementary principal
minor from Claim 77, equivalently the determinant of
`C(End_A(A direct_sum T)^op)`.  Under the `C5` translation and the `S3` arm
symmetry, the negative selected singletons form one orbit:

| Representative | Determinant | Orbit size |
|---|---:|---:|
| centre | `-4` | 5 |

The negative selected pairs form exactly four orbits:

| Representative | Determinant | Orbit size |
|---|---:|---:|
| two distinct leaves in one slice | `-1` | 15 |
| leaf and centre two steps apart | `-4` | 15 |
| distinct leaves two steps apart | `-1` | 30 |
| two centres two steps apart | `-4` | 5 |

Thus there are exactly five negative singletons and 65 negative pairs.

The 170 negative selected triples form exactly eight orbits:

| Mesh representative | Determinant | Orbit size |
|---|---:|---:|
| `[0,1,14]` | `-1` | 30 |
| `[0,2,3]` | `-1` | 5 |
| `[0,2,8]` | `-1` | 30 |
| `[0,2,9]` | `-3` | 15 |
| `[0,2,11]` | `-1` | 15 |
| `[0,2,12]` | `-1` | 30 |
| `[0,2,15]` | `-1` | 15 |
| `[0,9,14]` | `-1` | 30 |

Here the mesh convention is `4p+i`, with centre `i=1`, leaves `i=0,2,3`,
and `p` modulo five.

## Relative-resolution certificates

For each orbit representative, QPA computed the Cartan matrix directly as
the Hom matrix of the summands of `A direct_sum T`.  In one minimal relative
simple resolution it then certified the indicated direct-summand recurrence:

| Selected stable modules | Determinant | Simple | Exact recurrence |
|---|---:|---:|---|
| centre | `-4` | 1 | `K0` is a direct summand of `K2` |
| two same-slice leaves | `-1` | 1 | `K0` is a direct summand of `K2` |
| leaf and centre two steps apart | `-4` | 3 | `K0` is a direct summand of `K4` |
| two centres two steps apart | `-4` | 6 | `K0` is a direct summand of `K2` |
| distinct leaves two steps apart | `-1` | 6 | `K0` is a direct summand of `K2` |

Since minimal relative syzygy is additive, a nonterminating summand recurs
under iteration.  Each displayed endomorphism algebra therefore has
infinite global dimension.  Translation and arm automorphisms transport the
same conclusion across every member of the corresponding orbit.  This
closes every negative selected singleton and pair in this host.

For the eight negative triple orbits, the exact certificates are:

| Mesh representative | Determinant | Simple | Exact recurrence |
|---|---:|---:|---|
| `[0,1,14]` | `-1` | 1 | `K0` is a direct summand of `K2` |
| `[0,2,3]` | `-1` | 1 | `K0` is a direct summand of `K2` |
| `[0,2,8]` | `-1` | 7 | `K0` is a direct summand of `K2` |
| `[0,2,9]` | `-3` | 4 | `K0` is a direct summand of `K4` |
| `[0,2,11]` | `-1` | 5 | `K1` is a direct summand of `K3` |
| `[0,2,12]` | `-1` | 1 | `K0` is a direct summand of `K2` |
| `[0,2,15]` | `-1` | 1 | `K0` is a direct summand of `K2` |
| `[0,9,14]` | `-1` | 4 | `K0` is a direct summand of `K4` |

Thus translation and arm symmetry close all 170 negative selected triples.
Together with the preceding census, every one of the 240 negative selected
sets of size at most three has infinite relative resolution dimension.

The representative `[0,2,3]` is the natural completion by all three
same-slice leaves.  Its first simple has kernel dimension vectors

```text
(2,1,1,1), (2,1,1,1), (4,2,2,2), (4,2,2,2),
(8,4,4,4), (8,4,4,4), (16,8,8,8),
```

with `K0` a direct summand of `K2`.

## Reproducibility

The maintained verifier is
[`verify.py`](../../experiments/cartan-determinant-counterexample/rfs-d4-relative-minor-screen/verify.py).
It asserts the presentation invariants, complete indecomposable catalog,
stable AR layout, mesh-orbit census, direct Hom determinants, and every
relative recurrence above before emitting its JSON record.
