# Arrow-orbit mesh Hall diagnostics

The verifier
[`verify_arrow_orbit_mesh_hall.py`](../../experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py)
tests the boundary-permutation-aware Hall graph of Claim 67.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py \
  --output data/magnitude-module-categories/arrow-orbit-mesh-hall.json
```

Conventions: the source-faithful QPA Rust port through its Python binding
0.1.0, right modules over `GF(2)`, left-to-right path composition, and
uncapped Auslander--Reiten knitting.

For an arrow-translation orbit `O`, let `M(O)` be the meshes traversed by its
successive arrows.  Give every mesh two labelled slots and join every arrow
occurrence in `O` to both slots of every mesh in `M(O)`.  A matching
saturating all arrow occurrences proves `A<=2E`.

The computation exhausted the same 748 terminal states as the tau-orbit
branch-balance census:

- 131 positive-definite incidence algebras of connected unlabelled posets on
  five or six points;
- the earlier 75-algebra bound-path corpus;
- the 70 tested cyclic/monomial three-vertex `S5` algebras; and
- all 472 orientations of `D4,...,D8,E6,E7,E8`.

Together these states contain 60,446 irreducible-arrow occurrences, 32,708
meshes, 4,028 finite arrow-translation orbits, and 23 cyclic
arrow-translation orbits.  Every state has a matching saturating every arrow
occurrence.  Every individual orbit has slack at least one.

The verifier also performs a stronger exact closure test at all 4,323
three-arm meshes.  For each such mesh it forces every incident arrow orbit
to be selected and uses an integral minimum cut to maximize

```text
sum_(O in T)|O|-2|union_(O in T)M(O)|
```

over all possible enlargements `T`.  Every maximum is strictly negative.
Equivalently, every orbit family fully occupying even one three-arm mesh has
strictly positive Hall slack in this finite scope.  Thus the same candidate
theorem would give terminal nonnegativity and strictness whenever a
three-arm mesh exists.

Of these worst forced closures, 4,141 select the complete arrow-orbit system
and 182 are proper.  The proper closures omit at most three orbits.  Across
their 719 partial boundary-mesh occurrences, the only profile is

```text
(alpha,r,p,q,delta)=(2,1,1,0,0).
```

Thus every observed proper optimal boundary cuts a mixed two-arm mesh along
its same-index upper-monic/lower-epic hook.  No partial three-arm boundary
occurs.  This is finite evidence for the proposed boundary reduction, not a
universal statement about optimal closures.

The verifier also constructs the hook-cut branching blocks of Claim 68.
Arrow orbits are identified across every three-mesh and every nonmixed
two-mesh; distinct blocks are linked across a mixed two-mesh from its
upper-monic/lower-epic high arm to its low arm.  There are 622 blocks
containing three-meshes, and all have positive weight
`sum(q_X-p_X-1)`.  Their weight profile is

```text
1:32, 2:65, 3:64, 4:78, 5:186, 6:1, 10:68, 21:128.
```

Their lengths are

```text
2:30, 3:53, 4:80, 5:128, 6:135, 7:2, 8:66, 14:128.
```

The multiplicity-aware bipartite incidence multigraph of a block has one
vertex for each arrow orbit and retained mesh, and one edge for each arm
occurrence.  None of the 622 blocks is a tree or unicyclic: their first Betti
numbers range from 2 to 29, with complete profile

```text
2:24, 3:2, 4:45, 5:6, 6:2, 7:64, 8:43, 9:35,
10:6, 11:64, 15:64, 16:130, 17:3, 18:4, 20:2, 29:128.
```

All these cyclic blocks nevertheless have positive weight.  Thus the
observed positivity is not ordinary tree-Euler positivity; any universal
proof must use the mono--epi structure, degree ranking, or additive
length/Coxeter constraints on the cycles.

There are 66 directed block-pairs represented by 200 mixed-hook meshes.  In
all 748 states, the branching-block mesh partition agrees exactly with the
earlier partition into maximal consecutive three-mesh tau blocks.  This is
finite evidence for the identification, not a universal proof: a chain of
nonmixed two-meshes joining separated three-mesh runs is the open
no-second-fork obstruction.

The raw directed mixed-hook quotient is not always acyclic.  It has a cycle
in exactly two states, `incidence_6_28_terminal_0` and
`incidence_6_35_terminal_0`.  In both, a weight-two branching block exchanges
hooks with a branching-empty block made from one type `00` and one type `22`
two-mesh.  After suppressing branching-empty internal carriers, however, the
exact corpus has no directed path between two distinct blocks containing
three-meshes.  The same two examples give the only self-returns to one
branching block.  This is finite evidence for carrier isolation, not a
universal theorem.

The schema-4 audit also records all 92 branching-empty blocks incident with
mixed hooks.  They realize 20 topology/incidence profiles: as many as four
arrow orbits, six retained nonmixed two-meshes, incidence first Betti number
three, six incoming hook occurrences, and four outgoing occurrences.  Thus
empty carriers are not generally paths.  Exactly four carrier occurrences
have both an entrance and an exit: the two positive self-returns above, one
empty-to-empty passage, and one passage from a weight-six branching block to
an empty block.  None joins two distinct branching blocks.  The complete
profiles and endpoint data are in the machine-readable output.

There is also an exact boundary-only formula for every union `U` of complete
hook-cut blocks.  If `u` counts met one-meshes, `b` crossing mixed
two-meshes, `f` finite arrow orbits, and `t` met three-meshes, then

```text
delta(U)=u+b-f-t.
```

For one block, if `h_in,h_out` are its oriented crossing-hook
multiplicities, this becomes

```text
w=u+h_out-f-t-h_in.
```

The verifier checks the second identity on all 622 blocks.  It finds 33
boundary profiles: 588 blocks have no crossing hook, 34 have at least one,
and only the two positive self-return blocks have an incoming hook.  The
full tuple profile `(u,h_out,f,cyclic,t,h_in,w)` is in the schema-5 output.

The orbit expansion is essential in the tested scope.  If an arrow is
allowed to use only the one or two meshes immediately adjacent to it, even
with two copies of each mesh, the resulting local matching fails in 339 of
the 748 states.  The hereditary `D5` boundary fork recorded in Claim 66 is
one such failure.

The verifier also checks the local curvature table.  For a selected family
`T` of complete arrow orbits and a mesh `X`, let

```text
r_X(T) = number of selected middle-summand arms at X,
p_X(T) = number of their selected upper monomorphisms,
q_X(T) = number of their selected lower monomorphisms,
delta_X(T)=2-r_X(T)-p_X(T)+q_X(T).
```

On every nonempty subset of every mesh in the census, `delta_X(T)` is
nonnegative except when all three arms of a type `00` or type `33` mesh are
selected, in which case it is `-1`.  This local assertion is a computational
regression of the proved cross-polarity classification, not its evidence.
The exact identity

```text
2 |union_(O in T) M(O)| - sum_(O in T)|O|
  = sum_X delta_X(T)
```

is proved abstractly in Claim 67.  The computation verifies that its left
side is nonnegative for every orbit family indirectly through the exact
maximum matching, and verifies the stronger strict three-mesh form through
the forced maximum-closure cuts.  It does not prove either universal
statement.

The complete machine-readable output is
`data/magnitude-module-categories/arrow-orbit-mesh-hall.json`.
