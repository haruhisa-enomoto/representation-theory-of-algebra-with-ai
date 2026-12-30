# Computation: Brauer-tree and radical-square-zero Markov strata over GF(2)

Date: 2026-08-11T12:32:38+09:00
Agent: codex
Status: verified-computationally

## Question and scope

The computation applies the exact Markov-fiber cancellation criterion to the
following closed representation-finite strata over `GF(2)`.

1. All planar marked Brauer trees with exactly four or five edges and
   exceptional multiplicity at most two, up to orientation-preserving marked
   tree isomorphism.  There are 13 four-edge and 32 five-edge presentations.
   The list contains every cyclic-order type, hence also the mirror presentation
   of every algebra; duality therefore covers torsion classes as well as
   torsion-free classes.
2. All connected basic radical-square-zero quiver algebras with exactly three
   vertices whose separated quiver is a disjoint union of Dynkin diagrams,
   allowing loops and oriented two-cycles.  The 30 representatives are taken up
   to isomorphism and opposite, and both sides are computed.
3. The analogous four-vertex radical-square-zero stratum for which the total
   number of positive roots of the separated Dynkin components is at most 20.
   There are 68 representatives up to isomorphism and opposite, and both sides
   are computed.

The radical-square-zero representation-finite filter is exact in this scope:
the algebra is presented as `GF(2)Q/J^2`, and the separated quiver is required
to be a disjoint union of simply-laced Dynkin diagrams.

## Conventions and encoding

- Modules are finite-dimensional right modules over `GF(2)`.
- Relation words are written left-to-right.
- A torsion-free class is enumerated as a fixed point of the double
  Hom-perpendicular closure.
- Relative simples are the indecomposables having no nonzero proper quotient
  inside the torsion-free class.
- For their ambient dimension matrix, `4ti2-markov` supplies a Markov basis.
  Each move is checked in the complete fixed-dimension graph whose edges replace
  the middle term of a short exact sequence by the direct sum of its ends.

## Implementation

- Program:
  `experiments/grothendieck-monoid-cancellation/markov_fiber_census.py`
- Reusable closed-family generator:
  `lib/python/subcat/finite_family_generators.py`
- Module backend: Rust QPA Python binding at
  `<local-path>`
- Markov-basis backend: 4ti2 version 1.6.9
- Discovery command from repository root:

  ```text
  bash tools/uv-run python experiments/grothendieck-monoid-cancellation/markov_fiber_census.py --family-strata
  ```

- Independent verification command:

  ```text
  bash tools/uv-run python experiments/grothendieck-monoid-cancellation/markov_fiber_census.py --verify-json data/grothendieck-monoid-cancellation/family_strata_markov_f2.json
  ```

- The computation is deterministic and uses no random seed.

## Output

- Machine-readable certificate:
  `data/grothendieck-monoid-cancellation/family_strata_markov_f2.json`
- The certificate records every algebra presentation, indecomposable dimension
  list, torsion-free-class mask, Markov move, and exact path.
- The verifier rebuilt every algebra, recomputed every class and Markov basis,
  and checked every recorded exact step directly in QPA.

Exact totals are:

| Stratum | Algebra sides | Torsion-free-class/side pairs | Markov relations |
|---|---:|---:|---:|
| Brauer trees, 4--5 edges, multiplicity at most 2 | 45 | 8,974 | 3,091 |
| Radical-square-zero, exactly 3 vertices | 60 | 960 | 68 |
| Radical-square-zero, 4 vertices, root count at most 20 | 136 | 5,746 | 837 |
| **Total** | **241** | **15,680** | **3,996** |

There are 2,898 class/side pairs with a nonempty Markov basis.  The 3,996
relations use 6,366 verified exact-path steps.  The largest checked
fixed-dimension fiber has 9 object isomorphism classes, and the longest path has
4 steps.

## Result

Every checked Grothendieck monoid is cancellative and is identified by ambient
dimension vector with its dimension-vector monoid.  By standard duality, this
holds for both torsion classes and torsion-free classes throughout the stated
strata.

This is a finite certified boundary.  It does not prove the universal
representation-finite assertion.  In particular, four-vertex
radical-square-zero cases whose separated Dynkin root count exceeds 20 are not
included.

## Canonical implications

- Brauer trees are positive through five edges and exceptional multiplicity two
  for every planar shape and marking.
- The entire exactly-three-vertex representation-finite radical-square-zero
  family over `GF(2)` is positive on both sides.
- A closed 68-representative four-vertex radical-square-zero boundary is also
  positive on both sides; the larger `E_7`/`E_8`-scale separated cases remain a
  computational frontier rather than a failure.
