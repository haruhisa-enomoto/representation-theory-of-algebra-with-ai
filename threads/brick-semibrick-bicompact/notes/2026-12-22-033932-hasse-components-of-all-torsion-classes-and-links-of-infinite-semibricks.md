# Hasse components of all torsion classes and links of infinite semibricks

Date: 2026-12-22T03:39:32+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k and put
n=rank A. We use the Hasse graph of **all** torsion classes
in mod A. Edges are covers. Components use finite paths in
the undirected graph. We keep the inclusion order as well.
Topological closure always refers to membership of finite
modules. Use 𝔐 for the maximal intervals I=[u_I,s_I] avoiding
all functorially finite classes, as in [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
Write W_I=s_I∩u_I^⊥ and d_I=n−rank W_I.

Choose one simultaneous infinite almost torsion brick G_I for
each I, simple after shift at every point of I. Form the
simplicial complex on 𝔐 in which a face F means that the
chosen G_I for I∈F form a semibrick. By the
[two-sided tests](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md) this is independent of
the choices and equivalent to pairwise intersection of the
intervals, or to a common point. Include the empty face.
Define

    J_F = ⋂_{I∈F} I,             W_F = ⋂_{I∈F} W_I,
    F(t) = {I∈𝔐 : t∈I},        C_F = {t : F(t)=F}.

For the empty face take all of tors A and mod A in the first
line. Every face is finite. In fact each d_I≥3 and for a
common point the d_I sum to at most n by
[the rank formula](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md#a-three-rank-cost-for-infinite-bricks).

## Classification

1. The **connected components** of the Hasse graph are exactly
   the C_F, one for each face. The endpoints of J_F lie in
   C_F and are its least and greatest elements. Its closure
   is J_F. Consequently the poset of closures by inclusion is
   the opposite of the face poset, and

       J_F = ⨆_{F′⊇F} C_{F′}.

2. J_F is a wide interval with category W_F. Under its
   isomorphism with tors W_F, the component C_F is the ordered
   set of functorially finite torsion classes of W_F. Edges
   agree, including their brick labels. Comparable elements
   of C_F can be joined by a finite directed path. At any
   point of the component the graph degree, the number of
   finite tilted simples and the rank of W_F are all

       n − Σ_{I∈F} d_I.                                         (1)

   The finite simple lists in both tilted degrees at this
   point form the full two-term simple-minded collection in
   W_F. Every such collection in W_F occurs exactly once
   in the component.
3. The link of F is canonically the analogous complex for
   W_F. Its vertices are exactly the I∈𝔐 with

       V_I ⊆ W_F,

   where V_I is the [least wide support](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md)
   of the common core D(I). The corresponding maximal interval
   over W_F is I∩J_F, with the same corank and the identical
   common core in ordinary modules. In particular C_F is finite
   iff F is a maximal face. This component is then closed.
4. The finite modules perpendicular in both directions to
   the chosen G_I, I∈F, form **exactly** W_F. One may replace
   each G_I independently by any nonzero member of D(I)
   in this formula. Thus the full small category controlling
   a component can be recovered from a finite semibrick of
   infinite modules.

### The finite-length part

Fix t. In its small heart let ℒ_t denote the finite-length
objects. Under [the interval correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
this Serre category corresponds to J_{F(t)}. Indeed the open
for I through t omits just one nonsingleton topological class,
and all such classes arise, by [the classification at a
pair](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md). Intersecting these opens leaves
all isolated points. The open is precisely that of ℒ_t since
each such point is the envelope of a small simple, the
singleton opens are their respective Serre closures, and
there are finitely many by [simple lifting](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
In particular every wide interval through t giving a length
Serre category is contained in J_{F(t)}.

For any face F take t∈J_F. The intersection in the Serre
lattice is wide with category W_F by the cohomology formula,
or directly by taking the join of the lower endpoints and
the meet of the upper endpoints. Its open omits exactly the
classes indexed by F. Its rank is (1) by the valuation on
opens. Its Serre category is a length category exactly when
F=F(t), since a missing nonsingleton class from this list
would have its envelopes in the open. Equivalently, by the
length criterion,

    t∈C_F  ⇔  t∈J_F and t∩W_F is functorially finite in W_F.   (2)

In particular both endpoints belong to C_F. For t in C_F
the finite simples in its heart are precisely those in the
restricted heart by [wide comparison](2026-12-22-031710-wide-restriction-on-subquotients-of-a-tilted-heart.md).
This proves the assertion about simple lists using the
ordinary two-term correspondence in the finite algebra
model of W_F. The membership topologies of J_F and tors W_F
are identified, since restriction is a continuous bijection
from a compact space to a Hausdorff space. Functorially
finite points in W_F are dense by finite generation and
directed union, proving the closure formula. Finally
J_{F′}⊆J_F implies F⊆F′ by testing an endpoint of J_{F′}.

### Covers and paths

For clarity every cover [c,d] in tors A is wide with category
Filt B for a brick B. Take a shortest nonzero B∈d∩c^⊥.
Its proper quotients lie in c by taking free quotients.
Also B is a brick by the image test. For a nonzero X∈d∩c^⊥,
we have d=c∨tors B so X receives a nonzero map from B,
necessarily monic. Indeed use the first nonzero filtration
factor by quotients of the generators. The quotient X/B
is still in c^⊥. Otherwise pull a nonzero c-submodule back
to E⊆X. Now E∈d∩c^⊥ gives
d=c∨tors E, so there is a nonzero map E→B. It cannot
kill the original B because E/B∈c. Hence it retracts
the inclusion, contradicting E∈c^⊥. Thus X/B∈c^⊥, and
induction proves the assertion.

At either endpoint of any wide interval J the Serre
subcategory for J is its wide category in one degree,
hence a length category. Thus J is contained in J_{F(t)}
for either endpoint t. In particular F(t) is identical
at the two endpoints, by applying this in both directions.
No edge can change F(t).

Conversely [the finite chain theorem](2026-12-07-020806-linear-maximal-green-paths-through-every-chamber-and-balanced-rank-two-links.md)
gives a finite saturated chain of functorially finite points
between comparable such points over W_F, which itself is
E-finite. Under the interval isomorphism this gives covers
in tors A with the same labels, since interval categories
of subintervals agree by [Asai–Pfeifer](https://arxiv.org/abs/1905.01148v2)
and the orthogonality test on W_F. In particular every
point is connected to the least one in C_F. The degree
formula now follows also from ordinary mutation at a
functorially finite point of W_F. This proves 1 and 2.

### Links and restriction

For I outside F meeting J_F, common core orthogonality
gives D(I)⊆Ind W_J for each J∈F, by the
[open test on distinct families](2026-12-22-030253-common-cores-as-canonical-subquotients-of-ordinary-modules.md#orthogonality-in-all-pure-extension-degrees).
Thus V_I⊆W_F. Conversely suppose V_I⊆W_F and write
J_F=[a,b]. For nonzero M∈D(I) we have M∈Ind W_F, so
Hom(a,M)=Hom(M,b^⊥)=0. The two-sided tests give a⊆s_I
and u_I⊆b. Thus I∩J_F is nonempty. Moreover I∉F since
D(I) has no nonzero member in Ind W_I.

Transport to tors W_F. Every I in the link gives a proper
wide coatom there by removing its one nonsingleton class
in the open for J_F. Its corank is d_I by (1). Hence it
is a maximal interval as asserted. Conversely any maximal
interval there gives an interval L in J_F. Choose the
lower endpoint t of L and set F′=F(t). The Serre category
for L at t is a length category in the ambient tilt, so
L⊆J_{F′}. Since L avoids C_F by (2), choose I∈F′∖F.
Then L⊆I∩J_F and maximality gives equality. Distinct I
give distinct intersections by 1. Intersections of any
number of them are computed by adjoining those vertices
to F. This proves the link assertion.

Core tests on modules of Ind W_F agree at each point with
the corresponding ambient tests, by the ordinary image
argument in [the wide restriction theorem](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md#equality-of-the-common-cores).
Consequently D(I) is contained in the indicated internal
common core. Both are identical by the following argument.
Use any interval with functorially finite endpoints realizing
W_F in A. The restriction theorem identifies the internal
core with D(I′) for some ambient I′. By the containment,
a nonzero module belongs to both D(I) and D(I′), forcing
I=I′ by endpoint recovery. This proves 3, using that
infinitude of the functorially finite classes of W_F is
equivalent to brick-infinitude there, hence to a nonempty
link. Assertion 4 follows immediately from the two-sided
tests, including the empty face convention.
