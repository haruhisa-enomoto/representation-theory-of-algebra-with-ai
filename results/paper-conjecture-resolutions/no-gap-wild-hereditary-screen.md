# Wild-hereditary no-gap screens

Date: 2026-08-13
Program:
[`no-gap-wild-hereditary-screen.py`](../../experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py)
Machine-readable summary:
[`no-gap-wild-hereditary-screen.json`](no-gap-wild-hereditary-screen.json)
Runtime: Python 3.12.11
Repository base commit: `fc43038f4453d64e5dc47a12a2a4ed7e04b3354e`

## Conventions and exact method

The exchange matrix convention is

```text
b_ij = number of arrows i->j minus number of arrows j->i.
```

The framed seed starts with `C=I`; a vertex is green when its `C`-column is
nonnegative, and a terminal seed has all `C`-columns nonpositive.  The mutation
routine follows the exchange-matrix and green `C`-matrix formulas with integer
arithmetic.

For an acyclic quiver `Q` with multiple edges, let `Q0` be obtained by deleting
every pair joined by at least two arrows.  Igusa--Zhou prove that every maximal
green sequence of `Q` is a maximal green sequence of `Q0`, with the same
`C`-matrices, and that multiplicities at least two may be truncated to two
without changing the maximal green sequences.  When `Q0` is Dynkin, the program
therefore enumerates the complete spectrum exactly by simultaneous green
mutation of the two seeds.  It accepts precisely simultaneous all-red states.

The program first reproduces Brüstle--Dupont--Pérotin's wild example

```text
0 -> 1 -> 2 => 3
```

with counts `{4:1, 5:7, 6:6, 7:7}`.

## Complete finite-reduction census

Command:

```text
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py 3 4 5
```

The search uses a topological labeling and multiplicities in `{0,1,2}`.  This
loses no acyclic quiver up to relabeling and no higher-multiplicity maximal
green spectrum by the Igusa--Zhou theorem.  It retains connected quivers with
at least one double edge and a possibly disconnected Dynkin-type
multiple-edge-free reduction.

```text
rank 3: screened=16, wild=16, gaps=0
rank 4: screened=507, wild=507, gaps=0
rank 5: screened=36038, wild=36038, gaps=0
```

Every one of the `36,561` spectra is an integer interval.  Thus the no-gap
conjecture holds for every acyclic quiver of rank at most five whose
multiple-edge-free reduction is of Dynkin type.  The ordinary Dynkin cases
without a multiple edge are already known theoretically.

For one-double-edge extensions of three standard rank-six Dynkin orientations,
the exact spectra were also intervals:

```text
A6: 10/10 placements
D6: 10/10 placements
E6: 10/10 placements
```

These rank-six checks are diagnostics, not a complete rank-six classification.
They were run as follows (with the indicated edge tuple changed from `A6` to
the `D6` and `E6` tuples recorded in the output):

```text
python -u -c 'import runpy; d=runpy.run_path("experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py"); d["screen_fixed_reduction_sparse"](6, ((0,1,1),(1,2,1),(2,3,1),(3,4,1),(4,5,1)), 1)'
python -u -c 'import runpy; d=runpy.run_path("experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py"); d["screen_fixed_reduction_sparse"](6, ((0,2,1),(1,2,1),(2,3,1),(3,4,1),(4,5,1)), 1)'
python -u -c 'import runpy; d=runpy.run_path("experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py"); d["screen_fixed_reduction_sparse"](6, ((0,1,1),(1,2,1),(2,3,1),(3,4,1),(2,5,1)), 1)'
```

## Simultaneous all-mask screens for fixed Dynkin reductions

After the census above, the verifier was extended to propagate an antichain of
allowable doubled-nonedge masks through the finite exchange graph of one fixed
Dynkin reduction.  Igusa--Zhou's edgewise criterion makes this simultaneous
screen exact.  Exhaustive comparison with the original product recursion for
every mask over `A4`, `D4`, and `A5` gave identical length supports.

For each of the following orientations, every nonempty subset of the
nonedges was replaced by a double arrow in the topological direction.  Every
resulting length support was an integer interval:

```text
A6  0→1→2→3→4→5:                          1,023/1,023, no gaps
D6  0→2←1, 2→3→4→5:                       1,023/1,023, no gaps
E6  0→2←1, 1→5, 2→3→4:                    1,023/1,023, no gaps
A7  0→1→2→3→4→5→6:                       32,767/32,767, no gaps
D7  0→2←1, 2→3→4→5→6:                    32,767/32,767, no gaps
```

Commands for the final two screens were:

```text
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py simultaneous A 7
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py simultaneous D 7
```

For the `E7` orientation `0→2←1`, `1→6`, `2→3→4→5`, all 575 masks containing at most three
doubled nonedges were also gapless.  The simultaneous all-mask `E7` run was
stopped before completion and supports no claim beyond this 575-mask scope.
These fixed-orientation checks are exact in their stated scopes but do not
classify all Dynkin reductions of ranks six or seven.

## Bounded wild-simple and mixed screens

These searches enumerate every green word only through the stated depth, so a
gap found within the window would be exact, but absence of a gap does not bound
later maximal green sequences.

```text
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py simple 4 30
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py simple 5 12
python -u experiments/paper-conjecture-resolutions/no-gap-wild-hereditary-screen.py weighted 4 15 2
```

Results:

```text
simple rank 4: connected=38, wild=19, no gaps through length 30
simple rank 5: connected=728, wild=591, no gaps through length 12
weighted rank 4: wild=605, multiplicities=0..2, no gaps through length 15
```

For the 19 simple wild rank-four quivers, all terminal lengths found through
30 lie between 4 and 10, depending on orientation.  Random walks easily reached
green prefixes of length 200 without producing a late terminal sequence.  A
separate deterministic backward basin of depth 12 from all nine terminal seeds
of the transitive `K4` orientation had 28,252 states; 20,000 random green walks
of length at most 300 did not re-enter it after length 30.  The random searches
are heuristic only and are not used in the exact finite-reduction conclusion.

## Boundary

No counterexample was found.  The complete route applies when the
multiple-edge-free reduction is Dynkin.  The unresolved core already contains
the 19 simple wild rank-four quivers: they admit observed green prefixes of
length at least 200, so bounded breadth-first enumeration cannot certify that no
later maximal green sequence exists.  A continuation needs either a structural
point-of-no-return certificate for such prefixes or a construction that steers
a long prefix back to an all-red seed.
