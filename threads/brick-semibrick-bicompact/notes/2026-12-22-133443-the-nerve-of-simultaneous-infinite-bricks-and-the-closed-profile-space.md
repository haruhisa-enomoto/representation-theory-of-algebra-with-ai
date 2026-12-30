# The nerve of simultaneous infinite bricks and the closed profile space

Date: 2026-12-22T13:34:43+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Keep the notation P_W,C_b,Z_W for profiles and completions of
[the cohomology theorem](2026-12-22-133116-cohomology-of-representations-at-infinity-from-wide-subcategories.md). Let E be **any
closed subset** of Z_W and let

    P(E) = ⋃_{b∈E} C_b.

We give a description using only the compact space E and a
relation on its finite tuples. For E=Z_W one has P(E)=P_W.

## Simultaneous bricks

Use the compact space N_q(E) of ordered tuples (b₀,…,b_q) of
points of E which are contained in **one interval** in Z_W.
Repetitions are allowed. Equivalently, writing u=⋀b_i and
s=⋁b_i in tors V, one can impose any of the following:

* there is no functorially finite torsion class in [u,s],
* one infinite brick M in Ind V satisfies Hom(b_i,M)=0 and
  Hom(M,b_i^⊥)=0 for every i,
* the intersection of the C_{b_i} is nonempty.

These equivalences use more than just pairwise comparisons.
Indeed u,s are the same endpoints in the completion lattice,
which preserves nonempty meets and joins. The test on [u,s]
agrees with absence of a functorially finite completion there
by (4) of [Claim 189](2026-12-22-032507-infinite-cores-and-maximal-intervals-after-fixing-a-semibrick.md).
Vanishing on the indicated sources and targets is equivalent
to vanishing on s and u^⊥ respectively, by closure under
quotients or subobjects and extensions. Now apply
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
Such an interval lies in a maximal I avoiding functorially
finite classes, giving common profiles by
[Claim 229](2026-12-22-063443-finite-lists-of-brick-profiles-for-every-torsion-pair.md).
Conversely a common profile provides the interval J_h of
[Claim 224](2026-12-22-061811-finite-tilted-simples-and-invisibility-of-first-extensions.md).
Closed incidence and compactness prove compactness of N_q(E).

Define Nᵠ(E)=C(N_q(E),R), continuous functions with R discrete
as usual, with the alternating differential by deleting one
entry. In particular every continuous function here is
determined by some **finite clopen partition** of E, by
compactness. Our first assertion is

    H^i(N(E)) ≅ Ȟ^i(P(E),R).                                   (1)

It holds in every nonnegative degree, also in reduced form
with augmentation by constants. For E=Z_W it gives the
groups in the cohomology theorem. One may thus calculate
that answer by the order and topology on C(W,V) alone.

The same result holds if one cuts P(E) by any closed convex
subset of the profile space meeting all the nonempty finite
intersections of faces in this test. The isomorphism is
induced by restriction. It also holds on replacing every
face by its image under the same continuous affine projection,
provided the projection preserves the nonemptiness test
for finite intersections in both directions.

## A comparison with closed fibers

We record the comparison argument in some generality.
Use a compact Hausdorff space P, a compact space E with
a clopen basis, and a closed incidence T⊆P×E projecting
onto both. Write P_b for the fiber over b. For each ordered
tuple y=(b₀,…,b_q) let P_y denote the intersection of its
fibers, and N_q the compact space of y where this is nonempty.
Use the cochains Nᵠ as above. The following two facts suffice.

1. If every nonempty P_y has zero reduced Čech cohomology,
   we have (1), naturally under restriction to closed
   subspaces and pullback along maps of the P spaces carrying
   each fiber into its namesake and preserving the tuple test.
2. For any such closed incidences there is a comparison from
   H^i(N) to Ȟ^i(P,R). Denote by A^n the cohomology of its
   augmented double complex below. This gives the sequence

       ⋯ → A^{i−1} → H^i(N) → Ȟ^i(P,R) → A^i → ⋯ .            (2)

   For a map as in 1 whose pullback on **every nonempty
   tuple fiber** kills reduced Čech cohomology, the map
   on A^n raises a finite decreasing filtration by at least
   one step. Here A^{−1}=0 and for n≥0 there are at most
   n+1 steps from the full group to zero.

For completeness, cover P by a finite closed cover whose
interiors cover. For an intersection D of members write
N_q(D) for the closed set of tuples whose P_y meets D. Take
the double complex with bidegree (p,q) equal to

    ∏_{j₀<⋯<j_p} C(N_q(D_{j₀}∩⋯∩D_{j_p}),R).

Use alternating restrictions in the p direction and deletion
in q, with the total sign. In p direction augment by Nᵠ
at p=−1. Define A^n as the direct limit under cover refinement
of cohomology of this augmented total complex in degree n.
This definition and its filtration by q≥j are independent of
refinement choices. Indeed the ordinary prism homotopy
between two refinement functions is valid on these coefficients:
for an ordered simplex insert successively the two images
of its moving vertex, with opposite signs on successive
terms, taking earlier images by one choice and later ones
by the other. Restrict coefficients to the given intersection,
using alternating signs on reordered indices and zero on
repetitions. The cancellation of internal faces gives the
difference, and this operation commutes with deletion of tuple
entries. This also gives the pullback for maps in 1 using
refinements of inverse image covers.

Before adjoining p=−1 the total cohomology in the limit
is Čech cohomology of P. To see this, augment in the other
direction by the ordinary nerve cochains of the cover.
At each point x∈P the q-direction is the augmented complex
of continuous functions on all ordered tuples from

    {b∈E : x∈P_b}.

It contracts by inserting any one such b. Thus the argument
by refinement in [the cohomology theorem](2026-12-22-133116-cohomology-of-representations-at-infinity-from-wide-subcategories.md#comparing-the-two-cohomologies)
applies with the directions exchanged. Explicitly a primitive
at x extends on the compact tuple space since the fiber is
closed and there is a clopen basis. The error then vanishes
near x by closed incidence. Refine to make all the finitely
many relevant intersection pieces small enough, and kill
a total cocycle in increasing p, as there. This proves the
assertion and (2) by the augmentation sequence and exactness
of filtered direct limits. Finite closed covers with interiors
covering suffice by compactness and normality, using the
cofinality argument there.

For the filtration claim, first use just the augmented
p-direction at a fixed q. Restriction at a tuple y evaluates
a cocycle on the nerve of the trace cover of P_y. If its
class is zero at every y in reduced Čech cohomology, the
original cocycle dies after cover refinement. In detail,
at a given y refine so that a primitive exists at y. Ambient
cover refinements suffice here since P_y is closed. Extend
a cover of the fiber by relative interiors to open sets
in P, add the complement, and take a common closed refinement
with interiors covering. Each intersection meeting P_y now
has an assigned primitive value at y in the appropriate
degree, and intersections missing it still miss the fibers
of tuples close to y, by closed incidence. Constancy of
the coefficients makes the same primitive values valid on
some clopen neighborhood of y in N_q. Take finitely many
such neighborhoods, pull everything to a common refinement,
and use a disjoint clopen partition to combine the primitives.
The prism homotopy on any of these neighborhoods accounts
for differing refinement choices. This proves the assertion.

Under the map of 2 each such class restricts to zero on
every tuple, hence dies in the p-direction in the limit.
For a total class with representative supported in q≥j,
its q=j part is a cocycle in the p-direction. After pullback
and refinement subtract a total boundary to remove that
part, raising filtration. There is no cohomology supported
only in q=n+1 since p=−1 injects into p=0 on every cover.
This proves 2. For 1 apply 2 to the identity to obtain
A^n=0 in every degree. Constants pass to constants.

A nonempty compact convex space has zero reduced Čech
cohomology. One can use exactly the box cover proof in
[the cohomology theorem](2026-12-22-133116-cohomology-of-representations-at-infinity-from-wide-subcategories.md#comparing-the-two-cohomologies).
Alternatively contraction along segments induces a homotopy:
given a finite cover of the target of a homotopy on compact
spaces, subdivide the time interval finely and refine on the
source so each product of a cover member with one subinterval
maps into a single target cover member. This follows from
a finite open rectangle refinement and compactness. The
two endpoint maps induce the same map by contiguity at
each time step. This observation applies also to a map
contractible inside a larger space.

Taking the closed incidence h∈C_b proves (1) and both variants,
since in the projection variant the new tuple intersections
are still compact convex and the tuple test is unchanged.
