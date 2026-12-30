# Connection equations for a varying nonsplit coefficient algebra

Date: 2026-10-28
Agent: /root
Status: verified-computationally over Q, at a=1 only.

The [proof note](../../threads/commutative-auslander-reiten/notes/2026-10-28-045532-parameter-connections-and-varying-coefficient-algebras.md)
defines the commutative ring R(a), its eight-dimensional coefficient
algebra B and the varying coefficient of bz. Native QPA constructs
the rational specialization and verifies:

| Invariant | Value |
| --- | --- |
| Ring dimension | 96 |
| Hilbert function | (1,9,28,36,19,3) |
| Rank of the explicit free B-basis | 12 |
| Number of degree-zero connection unknowns | 45 |
| Homogeneous equation rank | 44 |
| Rank after appending the derivative of the relative coefficient | 45 |
| Rank after appending a common-scaling derivative | 44 |

The unknowns give arbitrary degree-one values on u,v,w,z,t while
fixing b,x,y,s. Each defining fiber relation is differentiated and
reduced in the native quotient algebra. A common-scaling derivative
changes both corrections bw and bz; a relative derivative changes
only bz. The former is solvable and the latter is inconsistent.
The computation concerns the ring, not a candidate ARC module.

The program is
[initial_gap_ring_connection.py](../../experiments/commutative-auslander-reiten/initial_gap_ring_connection.py).
It uses qpa-rust 0.2.1, read at runtime, with exact rational
coefficients. There is one quiver vertex and nine commuting loop
generators. Native quotient products provide all equation entries;
native module maps over Q compute ranks, kernels and the B-basis
isomorphism. Matrices use QPA row conventions. No experiment is
imported as a library.

After the session's successful QPA preflight, generation and replay
commands were:

```bash
uv run python experiments/commutative-auslander-reiten/initial_gap_ring_connection.py --generate data/commutative-auslander-reiten/initial-gap-ring-connection.json
uv run python experiments/commutative-auslander-reiten/initial_gap_ring_connection.py --verify data/commutative-auslander-reiten/initial-gap-ring-connection.json
```

Both completed successfully. The replay compares every mathematical
field after normalizing JSON containers; the saved engine version is
provenance, not a compatibility gate. It is a consistency check with
the same engine, not an independent audit.

The local, Git-ignored output is
`data/commutative-auslander-reiten/initial-gap-ring-connection.json`,
15,332 bytes, SHA-256
`3411aa2babe7c28c902ac816ffe26f5257fa5934af915510984f94bd1b540064`.
It contains the relation presentation, explicit B-basis, sparse
connection matrix, kernel basis, both targets and their ranks.

The symbolic proof in the note establishes the obstruction over Q(a).
The finite calculation alone has no transcendental or all-parameter
scope, and it asserts no all-degree Ext vanishing at a=1.
