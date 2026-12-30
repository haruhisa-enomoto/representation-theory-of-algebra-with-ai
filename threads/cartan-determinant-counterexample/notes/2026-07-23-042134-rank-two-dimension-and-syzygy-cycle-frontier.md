# Rank-two dimension and syzygy-cycle frontier

Date: 2026-07-23T04:21:34+09:00
Last corrected: 2026-07-23T10:11:03+09:00
Agent: codex

> **Correction (2026-07-23T10:11:03+09:00).** The arrow-multiplicity table
> below imposed only the displayed `A` inequalities, not their required
> `A^op` counterparts.  The corrected lists are dimension 12: `(2,2)`;
> dimension 13: `(1,2),(1,3),(1,4)`; dimension 16:
> `(2,2),(2,3),(3,3)`.  The Cartan, dimension, and Loewy conclusions are
> unchanged.  See the
> [superseding correction](2026-07-23-101103-rank-two-opposite-side-correction.md).

## Scope and status

This checkpoint sharpens the split basic two-simple search and closes the
current low-coordinate coefficient boxes over `GF(2)`, together with a first
cross-field audit over `GF(3)`.  It does not produce a counterexample: every
admissible determinant-`-1` point in the recorded finite scopes has a reachable
cycle of indecomposable syzygy summands and therefore infinite global
dimension.

Throughout the theoretical part, `A` is a split basic finite-dimensional
algebra with exactly two simple left modules, finite global dimension, and

```text
C = [[a,b],[c,d]],       C_ij = dim_k e_i A e_j,       det C = -1.
```

## Euler and second-syzygy constraints

The strong no-loop theorem makes the ordinary quiver loopless.  With

```text
p = dim Ext^1_A(S1,S2),       q = dim Ext^1_A(S2,S1),
```

the Euler matrix is

```text
Chi = C^(-T) = [[-d,c],[b,-a]].
```

Indeed, the projective columns satisfy `[P_j]=C e_j`, while
`chi(P_j,S_l)=delta_jl`, so `C^T Chi=I`.  Since the degree-zero self-Ext has
dimension one and the degree-one self-Ext vanishes, the diagonal entries of
`Chi` imply that each simple has a nonzero self-extension in some odd degree
at least three.  In particular both simple projective dimensions are at least
three.  Applying the same argument to `A^op` gives the corresponding statement
for right simples and shows that both left simple injective dimensions are at
least three.

The first two stages of the minimal projective resolutions give

```text
dim Omega^2(S1) = (p*b-a+1, p*d-c),
dim Omega^2(S2) = (q*a-b, q*c-d+1).
```

After the radical-layer argument below gives `a,d>=2`, all four coordinates
are strictly positive.  For the first vector `(x,y)`, for example,

```text
d*x-b*y=d+1,       c*x-a*y=c+p.
```

Thus neither coordinate can vanish; the other vector is symmetric.  Hence

```text
p*b >= a,       p*d >= c+1,
q*a >= b+1,     q*c >= d.
```

Here the arrow layer counted by `p` lies in the corner of dimension `c`, and
the one counted by `q` lies in the corner of dimension `b`.

## Loewy length and dimension

If `J(A)^4=0`, then the fourth power of the arrow ideal lies in the defining
ideal.  On a loopless two-vertex quiver, paths with equal endpoints have even
length and paths with unequal endpoints have odd length.  Admissibility then
leaves only quadratic relations between equal endpoints and cubic relations
between unequal endpoints modulo the fourth arrow power.  Each relation is
therefore path-length homogeneous.  Wilson's graded theorem would force
`det C=1`, a contradiction.  Consequently

```text
J(A)^4 != 0,       Loewy length(A) >= 5.
```

For the dimension bound, suppose a nonzero path of length `2r` is based at
vertex `i`.  Grouping it into `r` consecutive length-two radical elements in
`e_iAe_i` shows that this local corner has at least `r+1` radical layers and
hence dimension at least `r+1`.  Removing the first and last arrows gives a
nonzero path of length `2r-2` at the other vertex, whose corner has dimension
at least `r`.  A nonzero odd path of length `2r+1` similarly forces both
diagonal corners to have dimension at least `r+1`.

A nonzero length-four path therefore gives one diagonal entry at least three,
the other at least two, and a nonzero length-three element in each
off-diagonal corner.  Each off-diagonal corner also contains its nonzero arrow
layer, independently modulo the radical square.  Thus

```text
min(a,d)>=2,       max(a,d)>=3,       b,c>=2.
```

Together with `bc=ad+1`, this gives `dim_k A>=12`.  Enumerating the positive
integer factorizations through total dimension 16 gives, up to opposite
algebra and simultaneous interchange of the two vertices,

| Dimension | Cartan matrix |
|---:|---|
| 12 | `[[2,3],[3,4]]` |
| 13 | `[[3,2],[5,3]]` |
| 16 | `[[3,4],[4,5]]` |

There is no compatible matrix below dimension 12 or in dimensions 14 and 15.
The same corner argument gives `J^5=0`, `J^6=0`, and `J^7=0`, respectively;
the dimension-12 Loewy length is therefore exactly five.

The nonzero length-three element in an off-diagonal corner of dimension `s`
also shows that its arrow multiplicity is at most `s-1`.  Combining this with
the strict second-syzygy inequalities gives the complete multiplicity list:

| Dimension | Arrow multiplicities, up to opposite |
|---:|---|
| 12 | `(2,2)` |
| 13 | `(1,2)`, `(1,3)`, `(1,4)` |
| 16 | `(2,2)`, `(2,3)`, `(3,3)` |

The previous four-quiver monomial frontier contains the first three
dimension-16 patterns but not `(2,3)` or `(3,3)`.

## Syzygy-cycle certificate

For an indecomposable module `M`, draw an edge `M -> N` when QPA decomposes
`Omega(M)` and verifies that the nonprojective indecomposable `N` is a direct
summand.  A directed cycle reachable from a simple certifies infinite
projective dimension.  If every module on a cycle had finite projective
dimension, traversing each edge would strictly decrease projective dimension,
which is impossible on returning to the first module.

The new verifiers intern modules up to QPA isomorphism and retain an access
path from a simple and a directed cycle.  Access edges are established by the
recorded decomposition and isomorphism tests; every displayed cycle edge is
rechecked with QPA's direct-summand predicate.  The compact `c=5,6`
certificate serializes dimension vectors and edge multiplicities rather than
all module matrices; the exact modules are regenerated by its recorded
command.  Both `A` and `A^op` are checked at every determinant-`-1` point.

The exact outcomes are recorded in
[`rank-two-syzygy-cycle-frontiers.md`](../../../results/cartan-determinant-counterexample/rank-two-syzygy-cycle-frontiers.md).
The main totals are:

- all 148 previously recorded determinant-negative monomial seeds, and all
  931 omitted `(2,3)` and `(3,3)` monomial representatives, have cycles in
  both orientations;
- the four disjoint `GF(2)` ambient packages contain 271 recorded coefficient
  cells and 9,136 raw assignments.  Of 8,337 admissible assignments, 4,810
  have determinant `-1`, including 391 whose completely reduced basis is
  genuinely inhomogeneous.  Every one of the 4,810 has a cycle in both
  orientations;
- the 23 recorded combinatorial cells with at most four coordinates contain
  1,047 `GF(3)` assignments.  Of 847 admissible assignments, 283 have
  determinant `-1`, including 36 actually inhomogeneous points.  All 283 have
  cycles in both orientations.

These are counts of raw parameter points, not necessarily distinct algebras.
For `(2,3)` the recorded boxes use the source long-tip representatives; for
`(3,3)` they use representatives minimizing all tail coordinates.  The
`GF(3)` computation exhausts the 23 cells selected by the earlier `GF(2)`
combinatorial frontier, not every possible cell over `GF(3)`.

## Literature and Benson check

The load-bearing inputs are the strong no-loop theorem at
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines 509--530,
and Wilson's grading hypothesis and determinant-one corollary at
`references/derived/text/wilson-cartan-graded-modules.txt`, lines 194--200 and
545--569.  Han--Qin also prove that a two-point algebra with nonpositive
Cartan determinant is 2-derived-simple at
`references/items/arxiv/1410.3223v2/source/arxiv-source.tex`, lines
867--875, so a routine recollement is not a hidden shortcut in this frontier.

Following the owner's direction, the missing-source fallback used the Benson
archive.  The relevant original was Yamagata, *A reduction formula for the
Cartan determinant problem for algebras*, Arch. Math. 61 (1993), 27--34.  Its
Benson path is
`[local literature archive: y/yamagata/a-reduction-formula-for-the-Cartan-determinant-problem-for-algebras.pdf]`.
Its prepared derivative is
`references/derived/text/yamagata-reduction-cartan-determinant.txt`; the
theorem is at lines 54--83.  The formula requires its explicit `(C1),(C2)`
filtration hypotheses, which are not automatic for the present two-simple
algebras, so it supplies no additional unconditional deletion.

## Canonical implications

- Claims 14 and 15 record the rank-two homological, Loewy, dimension, Cartan,
  and quiver restrictions.
- Claims 16--18 record the monomial, `GF(2)` ambient, and `GF(3)` ambient
  closures.
- The live low-dimensional frontier now begins with the `(2,3)` and `(3,3)`
  quivers beyond the recorded coordinate boxes, higher-coordinate charts,
  and searches with more than two simples.  No counterexample is established.
