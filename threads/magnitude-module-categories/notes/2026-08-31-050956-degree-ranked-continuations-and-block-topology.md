# Degree-ranked continuations and the non-tree block obstruction

Date: 2026-08-31T05:09:56+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue the cover-free terminal campaign at Claims 61 and 68.  This note
proves a strict degree ranking for every distinct-index continuation of a
fixed-charge strip and identifies the only aligned exceptions.  It also adds
an exact finite topology diagnostic for the hook-cut blocks.  The ranking is
`proved/agent`; the topology statement is `verified-computationally` in the
stated 748-state scope.

Neither result proves the no-second-fork assertions, boundary reduction, or
block positivity universally.  No covering, unfolding, pushdown, or
finite-hammock result is used.

## 1. Finite degrees of irreducible monos and epis

Let `A` be representation-finite.  Every irreducible monomorphism has finite
right degree.  Indeed, its nonzero cokernel map lies in some last nonzero
radical layer, because the radical of `A-mod` is nilpotent, and its composite
with the monomorphism is zero.  Dually, every irreducible epimorphism has
finite left degree.

Liu's corollary to Lemma 1.3 now has the following form.  In an almost-split
sequence

```text
0 -> T -> direct_sum_s B_s -> X -> 0,
```

if an upper component `g_i:T->B_i` has finite right degree, then every
distinct-index lower neighbour `b_j:B_j->X` supplied by the corollary has

```text
d_r(b_j)<d_r(g_i).                                      (1)
```

The left-degree dual says that a lower component of finite left degree has a
distinct-index upper neighbour of strictly smaller left degree.  These are
the one-step cases of Liu's pre-sectional degree descent; they require no
stability or standardness assumption.

Source: Shiping Liu, *Degrees of irreducible maps and the shapes of
Auslander--Reiten quivers*, J. London Math. Soc. 45 (1992), Lemma 1.3 and
its corollary, local derivative
`references/derived/text/liu-degrees-irreducible-maps-1992.txt`, lines
137--159.  Proposition 1.6, lines 181--209, records the iterated
pre-sectional form.

## 2. Strict ranking along a fixed-cokernel strip

Use Claim 61's monic strip notation

```text
f_r: tau X_r -> X_(r+1),                 0<=r<=n.
```

At the internal two-mesh ending at `X_r`, the upper component `f_r` and the
lower component `f_(r-1)` have distinct middle-summand indices.  Apply `(1)`
to `f_r`.  This gives

```text
d_r(f_0)<d_r(f_1)<...<d_r(f_n).                         (2)
```

Suppose the finite endpoint is a three-mesh ending at `X_(n+1)`, and let
`i` be the index of its lower monomorphism `f_n`.  If `g_j` is any upper
monomorphism at a distinct index `j!=i`, then the same corollary, now applied
to `g_j`, gives

```text
d_r(f_n)<d_r(g_j).                                      (3)
```

Thus every distinct-index continuation through the endpoint strictly raises
right degree.  It cannot occur in a directed cycle.

There is exactly one local way for `p>0` not to offer such a continuation.
If no upper monomorphism has index distinct from `i`, then the upper monic
set is `P={i}`.  Since `f_n` is lower monic, `i` also belongs to the lower
monic set `Q`.  The only possible types with `p=1` are `(1,2)` and `(1,3)`.
Claim 62 gives `P=I\Q` in type `(1,2)`, contradicting `i in P intersect Q`.
Consequently the exceptional endpoint is necessarily

```text
(p,q)=(1,3),        P={i}=the aligned incoming index.    (4)
```

The dual statement is as follows.  Let `i` be the index of the upper epic
endpoint of a fixed-kernel epic strip.  Every lower epic continuation at a
distinct index has strictly larger left degree than that endpoint.  If
`q<3` and no such distinct-index continuation exists, the unique lower epic
index is `i`.  The type `(1,2)` is again excluded by `P=I\Q`, because its
unique lower epic arm is upper monic.  Hence the only aligned exception is

```text
(p,q)=(0,2),        I\Q={i}=the aligned incoming index.  (5)
```

Both exceptional types have positive branching weight:

```text
q-p-1=1.                                                (6)
```

This is the useful replacement for the failed blanket degree argument.
Liu's degrees do not prove `(NF_m)` or `(NF_e)`: a finite strictly increasing
degree chain may cross several three-meshes and eventually reach the
boundary.  What they do prove is that every non-aligned continuation is
ranked, and that the only unranked same-index continuations occur at the two
positive-reserve types `(1,3)` and `(0,2)`.

## 3. Hook-cut blocks are not ordinary trees

For a hook-cut branching block, form the multiplicity-aware bipartite
incidence multigraph whose vertices are

- the arrow-translation orbits in the block, and
- the three-meshes and nonmixed two-meshes used to generate the block,

with one incidence edge for each arm occurrence.  This is the most direct
finite graph whose connected components are the hook-cut blocks.  Its first
Betti number is

```text
beta=number of arm incidences
     -number of orbit vertices
     -number of retained mesh vertices+1.               (7)
```

The durable Claim 67 verifier now computes `(7)`.  In all 622 blocks
containing a three-mesh in the exact 748-state corpus, `beta` is positive;
in fact it ranges from 2 to 29.  Its complete profile is

```text
beta    2  3  4  5  6  7  8  9 10 11 15 16 17 18 20 29
blocks 24  2 45  6  2 64 43 35  6 64 64 130  3  4  2 128.
```

All these blocks still have positive Claim 68 weight.  Hence block
positivity is not the Euler positivity of an ordinary tree or forest.  A
proof has to use the mono--epi ranking, the additive length/Coxeter
recurrence, or another representation-theoretic constraint on these cycles.

Evidence and regeneration:

- [`verify_arrow_orbit_mesh_hall.py`](../../../experiments/magnitude-module-categories/verify_arrow_orbit_mesh_hall.py)
- [`arrow-orbit-mesh-hall.md`](../../../results/magnitude-module-categories/arrow-orbit-mesh-hall.md)
- local machine-readable output
  `data/magnitude-module-categories/arrow-orbit-mesh-hall.json`

The computation uses the source-faithful `qpa` Python binding, `GF(2)`,
right modules, left-to-right path composition, uncapped knitting, and the
same 748 terminal states as Claims 67--68.

## 4. Revised proof frontier

The next intrinsic target should no longer demand no-second-fork as the only
possible finish.  A potentially weaker sufficient route is:

1. orient every distinct-index monic and epic continuation by its strict
   Liu degree increase;
2. contract these ranked continuations inside one hook-cut block;
3. prove that every remaining unranked same-index core uses an aligned
   `(1,3)` or `(0,2)` occurrence with its positive unit `(6)`; and
4. charge every monochromatic `33` or `00` defect injectively to those units
   or to an actual AR boundary exit.

The unresolved point is step 4: strict degree ranking excludes cycles but
does not by itself prevent several monochromatic defects from lying in one
ranked chain.  Alternatively, Bautista's cover-free sectional reflection
recurrence can be applied to the same ranked core; its later
Riedtmann--Todorov replication input remains inadmissible for this campaign.

## Canonical implications

- Record the degree-ranked continuation and the aligned `(1,3)`/`(0,2)`
  exceptions as Claim 69.
- Keep Claim 61's no-second-fork assertions open, but stop treating them as
  the sole viable route to block positivity.
- Record that the most direct hook-cut incidence graph is never a tree in
  the exact corpus; do not pursue bare graph-Euler positivity for Claim 68.
- Make a degree-ranked exceptional-core inequality, with the sectional
  Coxeter recurrence as fallback, the next boundary/block target.
