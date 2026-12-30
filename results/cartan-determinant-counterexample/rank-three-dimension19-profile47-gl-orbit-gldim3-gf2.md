# Rank-three dimension-19 profile-47 closure over `GF(2)`

Date: 2026-07-24T18:36:56+09:00
Agent: codex, with independent signature, action, orbit, and manifest audits
by `rank2_g4_theory`
Status: proved/agent (exact orbit reduction);
verified-computationally (finite enumeration and QPA)

## Result and scope

Every split-basic `GF(2)` algebra in rank-three dimension-19 radical profile
47 of Claim 99 has

```text
gldim(A)>3.
```

This is a field- and profile-specific bounded-global-dimension result. It
does not prove infinite global dimension.

Profile 47 has

```text
C = [[1,1,2],[2,1,2],[3,2,5]],
R = [[0,0,3],[0,0,1],[1,2,0]].
```

Its corrected radical-filtered presentation census has `382,788`
overlap-valid points. The `95,697` path-length-homogeneous points are already
Wilson-excluded by Claim 99. This computation closes the remaining `287,091`
genuinely filtered points.

## Exact ideal signatures

Every presentation has `I subset J^2` and contains `J^5`. Let `V` be the
137-dimensional fixed-label path space in degrees two through four. The
ideal is determined by `I intersect V`.

For each confluent presentation, normal reduction gives

```text
NF: V -> N,
```

where `N` is the nine-dimensional span of the normal paths in degrees two
through four. The nine coordinate rows of `NF` span
`(I intersect V)^perp`. Their canonical binary reduced basis is therefore a
complete fixed-label ideal signature, not a probabilistic hash.

Exact reconstruction gives:

```text
factorial languages                         270
raw homogeneous assignments             177,723
raw filtered assignments                710,892
overlap-valid assignments               382,788
valid homogeneous cores                  95,697
inhomogeneous valid assignments          287,091
distinct inhomogeneous ideal signatures 287,091
signature collisions                           0.
```

Every valid homogeneous core has two independent quadratic-to-quartic tail
coordinates, so its three nonzero tail choices are exactly the inhomogeneous
fiber.

## Linear-arrow orbit reduction

The nontrivial parallel-arrow spaces have dimensions three and two.
The vertex-fixing path-algebra automorphism group

```text
GL(3,2) x GL(2,2)
```

has order `1,008`. Its inverse-dual action on the nine-row signatures stays
inside the exact 287,091-ideal universe. The exact orbit census is:

| Orbit size | Orbit count | Weighted ideals |
|---:|---:|---:|
| 63 | 15 | 945 |
| 126 | 47 | 5,922 |
| 252 | 98 | 24,696 |
| 504 | 155 | 78,120 |
| 1,008 | 176 | 177,408 |
| **Total** | **491** | **287,091** |

Thus one isomorphism-invariant bounded-global-dimension computation on each
of 491 explicit representatives covers the entire inhomogeneous box. No
claim that these are all abstract algebra-isomorphism classes is needed.

An independent implementation rebuilt the languages, overlap-valid ideals,
signatures, elementary arrow actions, and orbit traversal without importing
the maintained presentation or orbit helpers. It reproduced every count and
manifest row. A second direct contextual-ideal audit checked ideal rank 128,
annihilator rank nine, and 1,964 direct-action versus inverse-dual-action
comparisons on the 491 representatives.

## QPA closure

For every orbit representative, QPA checked:

- admissibility;
- quotient dimension `19`;
- the prescribed determinant-minus-one Cartan matrix;
- the complete radical series of all three right indecomposable
  projectives; and
- bounded right global dimension through degree three.

The result is

```text
GL orbit representatives checked       491
nonzero right Omega^4                   491
within right gldim<=3                     0
weighted inhomogeneous ideals       287,091.
```

Every witness occurs for right simple zero. Finite left and right global
dimensions of a finite-dimensional algebra agree, so a nonzero right fourth
syzygy rules out left global dimension at most three.

Together with the homogeneous Wilson exclusion, all `382,788` valid
profile-47 points have `gldim>3`.

## Implementation

- Program:
  [`rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.py)
- Machine-readable result:
  `rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.json`
- Shared orbit support:
  [`gf2_orbits.py`](../../lib/cartan_search/gf2_orbits.py)
- Algebra engine: `qpa-rust 0.1.0` through the Python `qpa` bindings
- Coefficient field: `GF(2)`
- Module side: right
- Presentation convention: fixed labeled arrows, radical-filtered reduced
  bases, and all paths of length five truncated
- Mathematical enumeration and output ordering are deterministic; recorded
  timings vary
- Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.py \
  --output data/cartan-determinant-counterexample/rank-three-dimension19-profile47-gl-orbit-gldim3-gf2.json
```

## Canonical implications

- Close profile 47 over `GF(2)` at global dimension at most three.
- Together with Claims 99--100, close all eight seven-arrow
  dimension-19 radical profiles over `GF(2)`.
- Reduce the binary dimension-19 numerical frontier from `134` to `133`
  remaining profile orbits; these lie outside the seven-arrow lane.
