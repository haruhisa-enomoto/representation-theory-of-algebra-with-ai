# How two derived module faces intersect

Date: 2026-12-20T17:01:22+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let F:Dᵇ(mod A)→Dᵇ(mod B) be a k-linear triangle equivalence of
finite-dimensional algebras, with inverse E. Use the [space of
derived ranks and its degree filtrations](./2026-12-20-165942-the-face-of-module-profiles-in-derived-rank-space.md).
Identify the two derived cones by transport of tests. It is
convenient to work before normalization because evaluation on
the two projective generators may differ.

For the A side define the following faces of ordinary module
profiles, with U_i the coherent module-valued functor H_Bⁱ F on
A-modules:

    C_i = {h∈C(A) : h[underlying space of U_j]=0 whenever j≠i}.

There are only finitely many relevant degrees, since these
cohomology groups are computed against the fixed perfect E(B).
Write C'_{−i} for the reverse condition on B with H_A^p E.

**Theorem.** The intersection of the two ordinary module faces
in derived rank space, read on the A slice, is the convex hull
of the C_i. Every point of the intersection decomposes uniquely
as a sum of homogeneous contributions from these faces. The
extraction of each contribution is continuous and linear in
homogeneous coordinates. Each nonempty C_i is exposed or the
whole space and is projectively homeomorphic to C'_{−i}.
The equivalence on such a piece is induced by U_i with inverse
induced by H_A^(−i) E. It identifies the full test categories
up to the size change and preserves the closed convex hulls
of the indecomposable boundaries on the two pieces.

At any point of the intersection, the category of ordinary
A-tests has an exact functorial filtration with the categories
of its nonzero contributions as the individual layers. Their
ordered Grothendieck groups give the direct sum decomposition
of its ordered group. The B side has the same layers up to
the indicated equivalences, with the relative degrees reversed.
We make no claim that the extensions between different layers
are preserved as extensions of ordinary tests.

## 1. A single degree

Each U_i has coherent underlying space, since any perfect
test on modules restricts to a coherent test. Precomposition
with U_i preserves coherence and gives continuous homogeneous
formulas on profiles as for the trace functors. The conditions
for C_i are the vanishing of a single sum of nonnegative
coordinates, and on C_i the mass at U_i is bounded below
by the inverse bound for the derived equivalence.

If h_X tends to h∈C_i, the cohomologies of F X outside i have
total dimension o(|X|). Thus its unnormalized derived profile
divided by |X| has the same limit as that of U_i X[−i] divided
by |X|. Indeed the change on each perfect test is bounded by
a test-dependent constant times the total discarded dimension,
by the two triangle inequalities at each truncation. Consequently
the common derived point lies in the B-module face as well.
The normalized profile g of U_i X converges and is determined
by h. This statement uses the entire bounded complex of perfect
tests for the comparison, so it needs no assumption on standard
lifts of F.

Fix this common homogeneous derived size r=e_A(h). Denote
the exact degree functors of the preceding note for each heart
by j^A_p,s^A_p and j^B_q,s^B_q. Write Dᵈ_r for the common
quotient of derived tests by zero size. Inside it denote the
Serre images by A_p and B_q. Observe that

    s^A_p j^B_q G = G∘U_{q−p}.                                        (1)

For h concentrated in degree i this gives B_q⊂A_{q−i},
since every test is bounded by a constant times underlying
dimension. In fact equality holds: the B filtration of any
object of A_{q−i} stays in that Serre subcategory, so only
the B_q factor can occur. Thus A₀=B_i. Dually (1) gives
g∈C'_{−i}, proving the inverse formula. Identifying the two
descriptions of A₀ gives the equivalence of ordinary tests.
Explicitly it is induced in one direction by precomposing
with U_i as in (1). Size changes by the ratio of masses.
All these statements pass to unnormalized rays by scaling.

These identifications preserve the zero finite-multiplicity
conditions cutting out the closed convex hulls of the boundaries.
Indeed if the image has a positive finite indecomposable summand
weight, split off that atom as a convex contribution using
the almost split multiplicity tests on approximants. The atom
belongs to C'_{−i} by the face condition. For an actual module
in C'_{−i} its inverse transform has just one cohomology, which
is indecomposable when the module is. Thus a positive finite
atom occurs also on the A side. The converse is symmetric.
This argument concerns the closed convex hulls. Indecomposable
approximation after discarding small cohomologies is a separate
issue.

## 2. Simultaneous filtrations

Take an arbitrary r=e_A(h)=e_B(g) in the two cones, normalizing
h on A and allowing g any mass. For the two systems of exact
graded functors put

    π_p = j^A_p s^A_p,           σ_q = j^B_q s^B_q.

They commute up to canonical isomorphism. Indeed each is exact
and takes every Serre subcategory into itself because it gives
a subquotient of the object. Applying it to the other filtration
therefore gives that very filtration of the output, by uniqueness
of the filtration with ordered factors. In particular the two
successive graded objects coincide. This reasoning also works
for any finite family of module faces at a common point.

For an ordinary test H on A define

    h_i[H] = r[σ_i j^A_0 H] = g[H∘(H_A^(−i) E)].                       (2)

The last identity follows by restriction to the B heart shifted
by −i. In particular h_i is in the cone on C(A): apply the
indicated module-valued functor to finite approximants on B,
keeping the original denominators. The formula is coordinatewise
continuous and linear. Only finitely many indices occur, since
every object j^A_0 H is a subquotient of copies of the image of
the underlying-space test. The filtration gives h=Σ_i h_i.

Each nonzero h_i normalizes into C_i. Indeed the test of U_j
on A, lifted to A₀, is π₀ applied to the underlying-space test
in B_j by (1). Thus it lies in B_j, so σ_i kills it for i≠j.
This proves the assertion by (2). Conversely a sum of these
contributions lies in the intersection by §1. On a single
contribution formula (2) extracts precisely that contribution
in its own degree and zero elsewhere, again by §1. Linearity
proves uniqueness. The intersection is automatically a face
of both module spaces, since each ordinary module space is
itself a face in its derived slice.

## 3. The actual graded categories

The filtration on A₀≃D_h induced by the B degrees has terms
in A₀∩B_i. The exact factor functor σ_i on A₀ induces a Serre
quotient onto that intersection. Indeed the two steps of
taking the largest subobject in degrees ≤i and then dividing
out the degrees <i become isomorphisms modulo the kernel of
σ_i. This gives the inverse from the inclusion since σ_i is
the identity there. By (2) its kernel on original A-tests is
precisely the zero category of h_i. Hence

    A₀∩B_i ≃ D_{h_i}               for h_i nonzero.

The same proof with the roles reversed and a shift identifies
the corresponding layers on B. Exactness and the inclusions
give the ordered K₀ assertion. In particular the simple objects
are partitioned by the contributing degrees. At any extreme
point common to two module faces exactly one relative degree
occurs, and the entire test category is transported.
