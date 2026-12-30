# Maps across lower walls, free paths and approximation by earlier bricks

Date: 2026-12-12T17:00:58+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
B, K, (t,f) and strict separator θ of Claim 71 over an algebraically
closed field. Write h for the finite HRS heart in degrees −1,0 at
t, with positive length p(X)=θ[H⁰X]−θ[H⁻¹X]. We use the
[core quotient](2026-12-12-163603-lengths-of-core-quotients-on-both-sides-of-a-strict-torsion-cut.md)
V(X)[1] of X∈h and its limiting length q(X)=b_l(V(X)), so
0≤q(X)≤p(X). Put b₀=b_l(R).

Choose an increasing cofinal sequence c_i of functorially finite
torsion classes inside t. At each i take an upward cover of c_i
inside K whose top is not contained in t, with label U_i. Use
sequences for which these choices are possible. Write

    d_i=dim U_i,      β_i=−θ[U_i],      h_ij=dim Hom_B(U_i,U_j).

Such sequences exist. Each U_i is an f-relative simple and their
sizes tend to infinity. We may and do take strictly increasing d_i.
All conclusions apply on any subsequence. Passing to the opposite
cut gives the corresponding results at downward covers of upper
classes, using duals of t-relative simples.

**Theorem.** The full k-linear category on the U_i is a path category
of a quiver with arrows from smaller to larger indices. In particular
there are no relations between paths after choosing bases modulo
factorizations. The direct sum of the sources of the arrows into
any one U_j maps injectively to U_j by those arrows.

For every X∈h, after a finite prefix, take a finite ordered list
of the U_i. Define m_j(X) successively within the list by

    m_j(X) = dim Hom_h(X,U_j[1]) − Σ_{i<j} m_i(X) h_ij.

These are nonnegative and

    Σ_j m_j(X) β_j ≤ p(X).                                         (1)

The limsup of the sums as the first index tends to infinity, with
arbitrary finite lists, is at most q(X). In particular for X=B[1]
the recursion starts from the numbers d_j and this limsup is at most
b₀. If b₀=0 then d_j β_j tends to zero.

For each c>0 the family with d_j β_j≥c is hyperfinite. More
precisely, for any ε>0 there is a finite selection of earlier labels
such that each sufficiently late member of this family contains a
direct sum of copies of the selected labels of codimension at most
ε d_j. On every infinite such family one has

    q(U_j[1])/β_j → 1.                                              (2)

The first part builds on the [single evaluation argument](2026-12-07-030645-independent-evaluation-and-a-forced-extension-at-a-rank-three-cut.md)
and the [tilt at the lower cover](2026-12-07-001002-relative-simple-traces-in-a-tilted-heart-and-a-limit-on-propagation.md).
The simultaneous estimates require controlling the maps among all
selected labels.

## Choice of the walls

Use lower and upper full chambers approaching θ on the two sides
coordinatewise, as in the minimum-rank construction. Between each
such pair of sufficiently close chambers there is a finite chain of
covers. The [rational segment argument](2026-12-07-020806-linear-maximal-green-paths-through-every-chamber-and-balanced-rank-two-links.md)
is local here: take the sector in the open convex cone of rational
coverage containing θ, where
[mediant descent](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md)
applies throughout. The first edge leaving the subclasses of t
gives the required wall. Its bottom is inside t and contains the
chosen lower class. By taking the next lower approximation sufficiently
late we may include any previously chosen bottom, by testing its
finite generator. The upper classes are inside K. The last edge
entering the classes containing t gives the dual construction by
the finite cogenerator test.

The wall label satisfies U_i∈c_i^⊥ and all proper quotients of U_i
belong to c_i. Indeed U_i[1] is simple in the finite heart h_i at
c_i by the standard wall description. If a proper quotient had a
nonzero torsionfree quotient, the induced epimorphism in h_i onto
its shift would contradict simplicity. Since adjoining U_i to c_i
generates the top of the cover, U_i is outside t. Its nonzero
f-quotient must be U_i itself. Its length escapes by the
wall argument of the minimum-rank construction. Choose unit
weights on the corresponding facets. Any limit along a subsequence
is a nonzero weak separator by cofinality of the lower classes
and the fixed tests in f. Thus it is strict. Bounded labels have
only finitely many possible closed stability cones, as their
composition and submodule vectors range over finite sets. A limit
on any of these cones is impossible. The proof on the upper side
is dual.

## Maps between different hearts

When c⊆c' and two objects belong to both hearts, a monomorphism
between them in the later heart stays monic in the earlier one.
An epimorphism in the earlier stays epic in the later. Indeed the
aisles increase, and the coaisles decrease. Apply the corresponding
inclusions to the cone, using the shifted kernel in the epimorphism
test. This applies also with c'=t.

Consider any finite ordered list. In a finite Z∈f the sum of the
images of all maps from the listed objects U_i is a direct sum of
copies of the U_i. More precisely one can take a basis of maps
from each U_i into Z modulo maps factoring through sums of later
objects in the list and use their direct evaluation. Work down
the list. Having chosen later copies, the map from their shifted
sum to Z[1] is monic in h_i by the preceding observation. All
maps from the simple U_i[1] into Z[1] which land in this subobject
factor through those later copies. Independent maps modulo these
give a monomorphism from a sum of the simple to the quotient.
The enlarged evaluation is therefore monic in h_i. This proves
the induction. It is also an ordinary monomorphism, by degree −1
cohomology.

There are no backward maps by relative simplicity and the length
ordering. Apply the construction to Z=U_j and its predecessors.
Choose as arrows the bases just used. All forward maps are sums
of paths by induction on index difference. Independence follows
by grouping paths according to their last arrows and using the
injective evaluation into U_j. The argument is unchanged upon
adding vertices after j.

## Joint quotients and the bound in the limit

Each fixed X∈h belongs to h_i eventually, by testing H⁰X. Form
the map

    X → ⊕ U_i[1]^{m_i(X)}

from left to right along the list. At the next index j the
previous map is epic in h_j. Thus maps through its target to
U_j[1] account for exactly Σ_{i<j} m_i(X) h_ij dimensions.
Add a basis of a complement. The enlarged map is still epic
in h_j: any proper image projecting onto the old target would
leave a nonzero simple quotient from the added copies, giving
a linear dependence modulo the old maps. This proves (1) by
passing the final epimorphism to h.

To get q(X) as bound in the limit, use the epimorphisms
X→F_a[1] through the finite stages in V(X) of the core quotient
note. Every map X→U_i[1] for all sufficiently large i factors
through any one fixed such epimorphism. In fact the composite
on its kernel must vanish. Otherwise along infinitely many
indices choose maps with nonzero composite and take their
ultraproduct over a nonprincipal ultrafilter. The module
Z=∏_𝒰 U_i belongs to the core: maps from t vanish and maps
to any fixed finite member of f vanish by relative simplicity
and size. For the second test use D F⊗_B Z=0 for each F∈f,
which passes to the ultraproduct by a finite presentation.
For a fixed object L of h, Hom(L,Z[1]) is the ultraproduct
of the corresponding Hom spaces. Use a bounded above resolution
by finite projectives, since only three consecutive terms
are needed for the cohomology calculation, and exactness of
vector-space ultraproducts. This identification is natural in L.
Thus we obtain a map X→Z[1] nonzero on the given kernel, contrary
to the universal property of V(X)[1]. The joint epimorphism on
any sufficiently late list now factors through F_a[1], giving
the desired estimate as p(F_a[1])→q(X).

## Approximation and saturation

For X=B[1], the recursion gives m_j(B[1]) equal to the ordinary
codimension of the trace in U_j of the earlier labels. Indeed
write V_i for a basis complement of the span of all images
from earlier U_l in U_i, now in the underlying vector space of
U_i. By injective arrow evaluation the vector space of U_j
decomposes as copies of V_i along all paths ending at j,
including the empty path. Thus

    d_j = Σ_{i≤j} (dim V_i) h_ij.

Apply (1) on the subsequence with d_i β_i≥c. It gives

    Σ_i m_i(B[1])/d_i ≤ p(B[1])/c.

Discard a finite prefix leaving tail sum ≤ε. For any later U_j
its decomposition along paths shows that the trace from the
prefix contains the summands indexed by paths starting in the
prefix. The codimension is at most Σ_{i in tail, i≤j} m_i(B[1]) h_ij
which is at most ε d_j because d_i h_ij≤d_j by single evaluation.
The trace is a direct sum by the earlier construction. This proves
the approximation assertion.

For (2), start on any subsequence and pass further so that d_i β_i
converges to L≥c and d_i h_ij/d_j converges to r∈[0,1] uniformly
on ordered pairs in the tail. The first sequence is bounded by
(1), and the pair limit follows by infinite Ramsey for finite
partitions of [0,1] of mesh tending to zero and diagonal extraction.
On any fixed number m of sufficiently late labels, the recursion
for m_j(B[1])/d_j now tends in their list order to

    1, 1−r, (1−r)², …, (1−r)^{m−1}.

Thus L Σ_{a=0}^{m−1}(1−r)^a ≤ b₀. In particular r>0 and
L/r≤b₀. More generally for every fixed X∈h the very same
recursion on indices realizing the limsup gives

    q(X) ≥ (L/r) limsup_j dim Hom_h(X,U_j[1])/d_j.

Indeed the initial Hom ratios are bounded by (1) on singletons
and the lower bound on d_j β_j. At a common limit a of these
ratios, the successive normalized multiplicities for a list
of size m tend to a times the preceding geometric list. First
pass to the tail limit, then let m tend to infinity.

Take X=U_i[1] in this last inequality and then let i tend to
infinity along the chosen subsequence. The lower bound for
q(U_i[1])/β_i tends to one by the uniform pair limit and the
limit L. The ratio is at most one. Since every subsequence admits
such a further subsequence, (2) follows.
