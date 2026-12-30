# Dimension-thirteen irreducible closure and rank-two c=16

Date: 2026-07-23T07:36:20+09:00
Agent: codex
Status: proved/agent (arbitrary-field structural closure);
verified-computationally (exact finite censuses)

## Dimension 13 with exactly three simples

Claim 30 reduced the strongly connected dimension-13 frontier to 15 pair
orbits.  Complete factorial normal-language and coefficient-support analysis
now closes every one over an arbitrary field.

The eleven rows

```text
26,32,33,61,62,75,76,79,88,143,144
```

have 130 all-length factorial cells and 1,751 Boolean zero/nonzero supports.
Exactly 1,508 preserve a positive integral arrow weight, another 42 have a
recursive Saorin guard sequence, and each of the other 201 violates a
primitive unit-coefficient monomial overlap equation over `Z`.

Rows 24, 27, and 48 have 30 factorial cells and 262 supports.  They split as

```text
174 positive-weight,
 76 unit-monomial overlap impossible,
 12 nonadmissible idempotent,
```

where each of the last 12 contains `u^2=lambda u` with `u` a nonzero normal
quadratic and `lambda!=0`.  Hence `lambda^(-1)u` is a nonzero idempotent in
the square of the image of the arrow ideal, contradicting the nilpotence
required for admissibility.  Row 43 has no factorial language: two required
higher corners force distinct normal quadratics `D A_i` and `E C` into the
one-dimensional corner `e_2 J^2 e_2`.

Thus the complete residual census has 160 cells and 2,013 supports:

```text
1,682 positive weight
   42 recursive guard only
  277 unit-overlap impossible
   12 idempotent nonadmissible
-----
2,013
```

The first two classes are excluded at finite global dimension by Wilson and
claim 26, respectively.  The last two do not define admissible completely
reduced presentations over any field.  Consequently no strongly connected
dimension-13 three-simple counterexample exists.

Combining this with claim 31 gives an exact reduction: every dimension-13
three-simple counterexample is `B direct_product k` for a dimension-12
two-simple counterexample `B`, and every such `B` gives one conversely.

The short-row generator and checker hashes are

```text
a3f2108e2f97ebf258a7e0e435302e4b791814b8c15a9445ff7eb4ca3f8fb7d0  generator
c5ae8f8ac6cf6fbc85cc1a1233bb83f9301c828f5e4fa8c933f3d2561b2501a5  checker
eb7342fad9bc40af459007eb00efefdef50ada4184aaf17cb57363ec5307407f  certificate
```

The hard-row hashes are

```text
f20223c667feeab2170dd63347030c4442928886e5dc8ace96bc5718f43aaf70  generator
1b63657c4d07cf905c5f28020eb7b5610f85065893e4b0ca76dd387ff0b799ee  QPA verifier
b80637241fe90b349a6f03e96a57748ece04ebd662403c11be8578656e9dc8e6  certificate
fe105698a06c06e284d258fdeb5f39b1bb44adb2f661b306ab7784096ea02109  QPA output
```

The exact canonical invocations are

```text
uv run python experiments/cartan-determinant-counterexample/three-simple-dimension13-hard-residual-closure.py --output data/cartan-determinant-counterexample/three-simple-dimension13-hard-residual-closure.json

uv run python experiments/cartan-determinant-counterexample/three-simple-dimension13-hard-residual-gf2-python-qpa.py --census data/cartan-determinant-counterexample/three-simple-dimension13-hard-residual-closure.json --output data/cartan-determinant-counterexample/three-simple-dimension13-hard-residual-gf2-qpa-check.json
```

The generator used Python 3.12.11 and SymPy 1.14.0.  The corroboration used
the `qpa-rust` Python package 0.1.0 over `GF(2)`, left-to-right path products,
and QPA's right-module Cartan convention, transposed against the repository
convention.

The generator uses sequential lexicographic minimization for a deterministic
choice among tied positive-weight certificates.  A fresh rerun is
byte-identical.  The QPA corroboration covers 262 `GF(2)` assignments and
finds 117 admissible weighted fixed-tip points plus the 12 predicted
nonadmissible idempotent points.

The recursive-guard bridge uses the already checked Saorin source derivative,
prepared from the owner's Benson archive; no new public download was needed.

## Rank-two c=16 over GF(2)

The original source has exactly two `c=16` cells, seed indices 55 and 63, both
on the `(2,2)` quiver.  The complete box contains 131,072 assignments, of
which 124,928 are admissible and 5,836 have determinant `-1`.  The two cells
contribute 5,544 and 292 determinant-negative points.

There are 44 fixed-tip and 5,792 changed-tip points; 227 completely reduced
bases are actually inhomogeneous.  Every determinant-negative point has a
QPA syzygy-summand cycle in both orientations.  All 11,672 cycles have length
two, with maxima seven nodes, six expansions, and depth three; no bound is
hit.

The structural partition is

```text
5,630 positive integral arrow weight
   98 recursive Saorin guard only
  108 neither structural certificate
-----
5,836
```

All points have cycles independently of this partition.  There is no `c=17`
source cell; the next nonempty layer is `c=18`, with two cells.

The promoted artifacts record the exact engine, field, conventions,
reproduction commands, completed-run hashes, and tracked verifier hashes:

- `two-point-original-ambient-c16-gf2.json`;
- `two-point-original-c16-weight-guards-gf2.json`;
- the extended [`cycle verifier`](../../../experiments/cartan-determinant-counterexample/two-point-original-ambient-c7-c12-gf2-python-qpa.py),
  [`classifier`](../../../experiments/cartan-determinant-counterexample/two-point-original-c14-weight-guards-gf2-python-qpa.py),
  and [`certificate checker`](../../../experiments/cartan-determinant-counterexample/verify-two-point-original-c14-weight-guards.py).

## Audit

An independent read-only audit regenerated the short-row certificate,
reconstructed all 160 languages and 2,013 supports across the complete
residual frontier, and directly checked all weights, guards, overlap
witnesses, idempotent witnesses, and the row-43 proof.  It also checked the
`c=16` arithmetic, hashes, and stored guard certificates without repeating
the broad QPA run.  No mathematical blocker was found.

## Canonical implications

- The strongly connected split-basic three-simple dimension-13 frontier is
  impossible over every field.
- Existence of a dimension-13 three-simple counterexample is equivalent to
  existence of a dimension-12 two-simple counterexample.
- The recorded original rank-two `GF(2)` source frontier is closed through
  `c=16`; `c=17` is empty and `c=18` is the next live layer.
