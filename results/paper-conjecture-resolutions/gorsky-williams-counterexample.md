# Computation: Gorsky--Williams summand/deformation counterexample

Date: 2026-08-12T04:31:27+09:00
Agent: codex
Status: verified-computationally over `Q` and over `GF(q)` for
`q in {2,3,4,5,7,8,9,11,101,1009}`

## Question and scope

The computation verifies a counterexample to Conjecture 4.11 of Mikhail
Gorsky and Nicholas J. Williams, *A structural view of maximal green sequences*,
arXiv:2301.08681v3, TeX lines 1341--1354.  That conjecture asserts that the
deformation, reverse-summand-inclusion, and Harder--Narasimhan orders on
equivalence classes of maximal green sequences coincide.

For the single eight-dimensional radical-square-zero algebra in the
certificate, the verifier reconstructs the complete support-`tau`-tilting
poset and all maximal green sequences.  It checks two maximal green sequences
`G` and `G'` for which `summ(G)` contains `summ(G')`, but `[G']` is not
reachable from `[G]` by increasing elementary polygonal deformations.  It
also checks that exactly one of the 70 square-equivalence classes does not
reach the canonical length-four class.  Since the latter is the unique
Harder--Narasimhan maximum by Gorsky--Williams, the same algebra separates
the deformation order from both the summand and Harder--Narasimhan orders
over `Q` and over `GF(q)` for
`q in {2,3,4,5,7,8,9,11,101,1009}`.

## Conventions and encoding

- The quiver has vertices `0,1,2,3` and arrows
  `a:0->1`, `b:0->2`, `c:0->3`, and `d:1->2`.
- The sole length-two path is killed: `a d=0`.  Thus the algebra is
  radical-square-zero and has dimension `4+4=8`.
- QPA finite-dimensional right modules are used, with paths multiplying
  left-to-right.
- An indecomposable module with QPA census index `i` is denoted `m_i`; `p_j`
  denotes the shifted indecomposable projective `P_j[1]`.  Dimension, top, and
  socle vectors in the certificate make every used `m_i` unambiguous.
- The separated quiver has a `D5` component on
  `{0+,1+,1-,2-,3-}` and isolated vertices `0-`, `2+`, and `3+`.  It has
  `20+3=23` positive roots.  The separated-quiver correspondence for
  radical-square-zero algebras retains precisely the representations
  generated at every radical-copy vertex `i-`; among indecomposables this
  excludes exactly the four simples at `0-`, `1-`, `2-`, and `3-`.  Hence
  `23-4=19` indecomposable `A`-modules.  The largest `D5` root has height `7`,
  so every indecomposable has length at most `7`.  This gives an independent
  completeness certificate for the explicit and AR-knitted catalogs.
- Square polygons generate the equivalence relation on maximal green
  sequences.  In an oriented polygon, replacement of the side of length
  greater than two by the length-two side is an increasing elementary
  polygonal deformation.  Unoriented polygons generate neither relation.

## Implementation

- Verifier:
  `experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py`
- Module catalog: 19 integral matrix representatives are reconstructed over
  the selected coefficient field.  Their dimension/top/socle signatures are
  pairwise distinct, and locality of each endomorphism algebra certifies
  indecomposability.  Over `GF(2)`, `GF(3)`, `GF(4)`, `GF(5)`, and `GF(7)`,
  Auslander--Reiten knitting from the projectives, injectives, and simples
  closes after 19 classes and agrees with the explicit catalog.
- Backend: `qpa-rust` 0.1.0 Python binding to the source-faithful Rust QPA
  port of QPA 1.37; the `qpa` smoke profile passed on 2026-08-12.
- Independent reproducer:
  `experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g`,
  checked with GAP 4.11.1 and QPA 1.36.  It is self-contained and does not
  read the Python verifier or JSON certificate.
- Incidental checkout provenance:
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Runtime environment: CPython 3.12.11 under uv 0.11.28.
- Exact commands from the repository root:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --characteristic 2
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --characteristic 3
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --field Q
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --field GF4
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --field GF5 --field GF7
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py --field GF8 --field GF9 --field GF11 --field GF101 --field GF1009
gap -q -c 'GWFields := ["Q"];; Read("experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g");'
gap -q -c 'GWFields := ["4","5","7"];; Read("experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g");'
gap -q -c 'GWFields := ["8","9","11","101","1009"];; Read("experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g");'
```

The completed checks over the first six fields were not repeated during the
extension to `GF(8)`, `GF(9)`, `GF(11)`, `GF(101)`, and `GF(1009)`.  Running
the GAP script directly, without preassigning `GWFields`, verifies all eleven
recorded fields.

- Seed or nondeterminism: none.

## Output

- Local machine-readable certificate:
  `data/paper-conjecture-resolutions/gorsky-williams-counterexample.json`
- Certificate verifier:
  `experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample.py`
- Standalone GAP/QPA verifier:
  `experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g`
- Decisive invariants, identical over the eleven recorded fields:

```text
dim A = 8
indecomposable modules = 19
support-tau-tilting states = 64
Hasse edges = 128
maximal green sequences = 698
rank-two polygons = 83 = 35 squares + 44 oriented + 4 unoriented
square-equivalence classes = 70
directed elementary-deformation edges = 112
source MGS length = 11
target MGS length = 5
classes reachable from the source = 9
target reachable from source = false
summ(source) contains summ(target) = true
length of the canonical HN maximum = 4
classes reaching the canonical HN maximum = 69
classes missing the canonical HN maximum = 1
```

The certificate contains both maximal chains and their complete summand sets.
The verifier checks the algebra presentation, the complete module census,
every support-`tau`-tilting state, every Hasse cover, every maximal chain,
every rank-two polygon, the square quotient, all elementary deformation
edges, summand inclusion, and directed non-reachability.

## Result

Over `Q` and over `GF(q)` for
`q in {2,3,4,5,7,8,9,11,101,1009}`, the verification establishes
`[G] <=_summand [G']` and `[G] not<=_deformation [G']`.  It also establishes
`[H] <=_HN [G_max]` and `[H] not<=_deformation [G_max]` for the unique class
`[H]` missing the canonical length-four class `[G_max]`.  Therefore the
deformation order is different from both global orders in general, and
Gorsky--Williams Conjecture 4.11 is false as stated.

## Canonical implications

The counterexample is claim 6 of the paper-conjecture-resolution umbrella.
It settles the resumed campaign's requested goal by substantively refuting a
paper-stated representation-theoretic conjecture.  It does not address the
paper's separate JHP/bricks conjecture or its positive Nakayama and two-simple
cases.
