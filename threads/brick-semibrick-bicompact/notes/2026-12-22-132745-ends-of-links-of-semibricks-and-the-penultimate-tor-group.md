# Ends of links of semibricks and the penultimate Tor group

Date: 2026-12-22T13:27:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. Let W⊆V be wide subcategories,
S the simples of W, d=r(V)−r(W), and Z the non-functorially
finite part of the completion lattice C(W,V) with membership
topology as in [Claim 304](2026-12-22-125533-top-homology-of-wide-subcategories-as-functions-on-the-completion-lattice.md). Define two graphs:

* G has the functorially finite completions as vertices
  and covers in the completion lattice as edges.
* Γ has one vertex per brick in V orthogonal in both directions
  to S. Two different vertices are adjacent if they belong
  to a common wide U⊆V of rank r(W)+2 in which W is Serre.

Include isolated vertices. Equivalently for Γ take the
incidence graph on those U and the wides of rank r(W)+1
with the same Serre condition, and replace each U-star by a
clique on its neighbors. These neighbors correspond to the
bricks in U orthogonal to S.

## Theorem

For any d≥1 and R=ℤ or any field with discrete topology,

    Tor_{d−1}^𝓑(R^V,R_W) ≅ C(Ends G,R) / {constants},
    Ends G ≅ Ends Γ ≅ Z / ∼.

The equivalence on Z is agreement on all clopen colorings
constant on each interval contained in Z. One can also
use colorings constant on pairs connected by a single Hasse
edge inside Z. Ends mean the inverse limit of the component
sets after finite vertex deletions as in
[Claim 295](2026-12-22-121832-ends-of-the-brick-graph-and-the-mutation-graph.md). These component sets are finite.
The incidence graph just described gives the same ends as Γ.

Moreover the following are equivalent:

1. Γ is locally finite.
2. Every interval contained in Z is a singleton.
3. S cannot be extended in V by one more finite brick
   and one infinite brick of Ind V simultaneously.

In this case Ends G=Z and all Tor groups for the indicated
pair of objects vanish outside degrees d and d−1.
In particular these conclusions hold for d≤3. The case
W=0 includes the ordinary rank-two brick graph and the
functorially finite mutation graph.

## The completion graph and Tor

Work in the module category model of V. By
[Claims 188](2026-12-22-032358-the-completion-lattice-as-a-torsion-interval-in-smaller-rank.md)
and [191](2026-12-22-033709-serre-quotients-and-wide-intervals-in-a-semibrick-link.md)
we can use a torsion interval [0,K] for a finite algebra B,
K functorially finite. A point σ corresponds to a wide
interval [a_σ,b_σ] with category W in tors V. Functorial
finiteness and topology agree on the translated points.
Wide subintervals in [0,K] correspond to wide intervals
in tors V with category X in which W is Serre, shifting
rank by r(W). In particular every cover in [0,K] is
the edge of an occurrence of such an X of rank r(W)+1.
The two translated endpoints are exactly the two ways of
composing with an occurrence of W in X. Both are in Z or
neither is, by the occurrence calculation in
[the continuous complex](2026-12-22-132328-continuous-cochains-on-completions-and-the-complex-at-infinity.md). This description
works in all ranks.

Thus a continuous function on Z is in the kernel of the
first differential Q⁰→Q¹ there precisely when constant on
all such pairs inside Z. This implies constancy on intervals
in Z. Indeed for endpoints of different colors, in their
compact interval choose a maximal point of the lower color
and then a minimal point of another color above it. These
form a cover. Existence follows by compactness, closed
order and the closedness of each of the two parts of the
partition. The Tor formula now follows from (2) of that
note once we identify the ends of G.

Use clopen neighborhoods J=[σ,τ] with functorially finite
endpoints. They form a basis as in
[the rank-three calculation](2026-12-22-131655-ends-and-quadratic-relations-at-every-rank-difference-three.md). Every
such J has connected functorially finite graph by
[Claim 305](2026-12-22-131300-signed-flags-inside-the-linear-category-of-wide-intervals.md). Hence the proof for G in
[Claim 295](2026-12-22-121832-ends-of-the-brick-graph-and-the-mutation-graph.md#from-a-point-to-a-direction)
applies verbatim. Specifically take J around a point δ∈Z
avoiding a finite deletion and use the component containing
the functorially finite part of J. For an interval in Z one
can choose J containing that entire interval, using positive
tests at its bottom and negative ones at its top. Every end
is obtained by taking a subsequential limit of escaping
vertices. For separation extend any allowed clopen coloring
to [0,K]. There are no bichromatic edges after some finite
deletion, since a sequence of such edges escaping on both
sides would have limiting endpoints x≤y in Z with [x,y]⊆Z,
by clopenness of comparison with any fixed functorially
finite vertex. Compactness gives the finite component
assertion by a finite cover of Z, and proves the stated
homeomorphism. Local constancy on the quotient now gives
exactly the kernel just calculated, and augmentation divides
out constants.

## Testing escaping bricks in the smaller model

By Claim 191, Γ identifies with the graph on brick types of
K using rank-two wides contained in K. Write X↦M_X for
the equivalence from K to the perpendicular to S in V.
Even though this equivalence need not preserve ordinary
exact sequences, it identifies the relevant incidence
graphs. Every rank-two wide here has finitely many bricks
by that claim and
[Claim 1](../CLAIMS.md#1-rank-two-and-purely-transcendental-extension).
Also K has only finitely many brick types of any bounded
dimension. Indeed dim M_X is bounded by a fixed multiple
of dim X, by the formula M_X=H⁻¹LX in Claim 188. The
finite module L(B) in the heart suffices to bound this:
LX is a quotient of a sum of at most dim X copies, and
ordinary cohomology dimensions are bounded by heart length
times a uniform bound on the simples. Use E-finiteness
in V. Replacing finite stars by cliques preserves ends
even if each brick can lie on infinitely many stars. For
a finite deletion of bricks in the incidence graph delete
also all stars whose neighbors are entirely deleted. This
is still a finite deletion, since such stars are determined
by pairs of deleted simple types. These deletions are cofinal
since each star has finitely many neighbors, and the remaining
components identify by replacing the stars by cliques.

On a sequence of bricks X_i of K escaping every finite list,
pass to a subsequence with stabilized vanishing of

    Hom_B(Y,X_i) for Y∈K,     Hom_B(X_i,T) for T∈mod B.

Indeed use the equivalent tests in V on M_{X_i}, with M_Y
and H⁻¹LT respectively by
[Claim 189](2026-12-22-032507-infinite-cores-and-maximal-intervals-after-fixing-a-semibrick.md),
and diagonalize using brick filtrations there. Let r be
the Y passing the first test eventually and l^⊥ the T
passing the second test eventually. Then r is torsion and
l^⊥ torsion-free, with l⊆K since K^⊥ passes. We have

    I_X=[l,r] nonempty and contained in Z.                       (1)

Here and below Hom tests in the smaller model concern
finite modules. To prove l⊆r take a shortest nonzero
Q∈l∩r^⊥ if the inclusion fails. Its proper quotients lie
in r and proper submodules in l^⊥. For large i there are
nonzero maps X_i→Q→X_i and all such maps are epic and
monic respectively. For the second assertion on monics
use finiteness of the bounded brick types of r to exclude
maps from proper quotients. For the first one observe that
the images of maps into proper submodules belong to
K∩l^⊥ and admit brick filtrations **there** by the
[interval filtration theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md)
on [l,K]. Thus just finitely many tests suffice on that
side too. Composition now contradicts brickness. The same
argument for a pair of escaping orthogonal sequences X_i,Y_i
proves l_X⊆r_Y and l_Y⊆r_X, so their intervals meet.
No functorially finite point is in (1) by testing a finite
generator and free-side cogenerator. This proves (1).

Conversely every maximal interval [σ,τ] in Z arises
as I_X. By Claim 189 it comes from a maximal interval
[u,s] in tors V avoiding functorially finite classes,
with S⊆s∩u^⊥ and

    u ⊆ b_σ ⊆ b_τ ⊆ s.

Take escaping bricks with eventual vanishing of Hom from
each member of s and to each member of u^⊥ as in
[Claim 183](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md).
Eventually they are perpendicular to S so write them M_{X_i}.
Then τ⊆r since M_Y∈s for Y∈τ, and l⊆σ since H⁻¹LT
belongs to b_σ^⊥ for T∈σ^⊥ by Claim 189. After stabilization
maximality gives the assertion.

## The second end identification

For any basic interval J=[σ,τ] use H_J=τ∩σ^⊥. On a
stabilizing sequence as above, eventually

    X_i∈H_J   ⇔   σ⊆r and l⊆τ   ⇔   I_X meets J.                (2)

This uses just a generator of σ and free-side cogenerator
for τ. Small J around each δ∈Z can be chosen with
connected graph of bricks of H_J and avoiding any fixed
finite set of bricks. Indeed apply
[Claim 294](2026-12-22-121332-ordinal-decomposition-of-torsion-intervals-by-rank-two-wide-subcategories.md) as in
[the smaller interval argument](2026-12-22-131655-ends-and-quadratic-relations-at-every-rank-difference-three.md#small-intervals-with-connected-graphs).
The common labels are finite by a finite Hasse path
between the endpoints, so all cuts are functorially
finite. The graph so obtained is infinite since otherwise
δ would be finitely generated.

Take the component containing that graph. Shrinking, (2)
and realization of maximal intervals give a continuous
surjection Z→Ends Γ constant on every interval in Z, as
in [Claim 295](2026-12-22-121832-ends-of-the-brick-graph-and-the-mutation-graph.md). More explicitly a shrinking
basis gives compatible choices. The tails of a sequence
realizing a maximal interval give the choices for every
point of that interval. Any sequence from successively
chosen components along an exhaustion has a stabilizing
subsequence, and any point in (1) for it maps to that end.
Finitely many components after finite deletion suffice
since a finite such cover of Z misses only finitely many
bricks in the union of its H_J, by (2).

For separation take a finite such cover subordinate on Z
to an allowed clopen coloring and color bricks by the H_J,
arbitrarily on conflicts or omissions. These exceptions
are finite by (2). Any stabilizing sequence eventually has
the color of I_X. If bichromatic edges persist on escaping
pairs of vertices, pass to simultaneous stabilization and
choose the orthogonal pairs U_i,V_i defining the cliques.
At least one input escapes after passage to a subsequence,
say U_i. If both escape, their intervals meet, and both
output intervals contain the intersection by extension
closure. If V_i is fixed, V_i=V₀, then V₀∈r_U∩l_U^⊥.
For either output X_i filtered by U_i,V₀ one has

    r_X ⊇ r_U∩{}^⊥V₀ ⊇ l_U,      l_X ⊆ l_U∨tors V₀ ⊆ r_U,

so again its interval meets I_U. This contradicts the
colors and proves separation, hence the homeomorphism.

## The locally finite case

The graph on K is locally finite iff every brick of K has
finitely many orthogonal brick partners in K. Indeed a
rank-two wide containing that brick as a nonsimple has
simple types of bounded dimension in K, and each rank-two
wide contributes only a finite clique. By [Claim 187](2026-12-22-031924-completion-lattices-and-a-brauer-thrall-test-for-mixed-semibrick-pairs.md) applied
after adjoining one finite brick to S, this is condition 3.
Equivalently every maximal interval in Z is a singleton:
a nonsingleton has a brick in its intersection category
by interval filtration, giving such a finite partner in
s∩u^⊥ by Claim 189, and conversely any infinite extension
together with a finite one yields such a maximal interval
by Claim 183 and Claim 189. This also follows from the
edge description since a nontrivial interval contains a
cover, by separating its endpoints with a membership test.

Under these conditions Qᵖ=0 for p>0 in the continuous
complex, by Claim 187. The last vanishing and the assertion
for d≤3 follow from the Tor formula there and the rank cost
of [Claim 184](2026-12-22-030824-finite-hom-conditions-on-bricks-and-completion-of-semibricks.md#a-three-rank-cost-for-infinite-bricks).
