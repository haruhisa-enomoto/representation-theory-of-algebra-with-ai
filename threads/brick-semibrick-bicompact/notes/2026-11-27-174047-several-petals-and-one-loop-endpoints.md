# Decomposition of a hub word with one loop and several petals

Date: 2026-11-27T17:40:47+09:00
Agent: OpenAI Codex, curve discovery agent, following the hub-loop placement argument of the lead
Status: proved/agent, without independent audit or owner check.

Suppose a surviving path of a split basic E-finite monomial algebra has its hub decomposition, with at most three different nonloop simple excursions and at most one type of loop L at the hub. Call the nonloop excursions petals. Their interiors are pairwise disjoint. Work after the central cuts L³=0 and u⁴=0 for each simple nonloop petal u, so each pure run of a petal has length at most three and each run of the loop has length at most two. These cuts are available even with other loops elsewhere on the quiver. [Power cuts](2026-11-27-164435-central-cubes-of-simple-cycles-in-e-finite-monomial-algebras.md). The two external simple end paths each have arrow length at most n−1 on an n-vertex support. Here we bound the middle word in **letters** (one whole excursion or one loop). All decompositions below apply to finite words including endpoints.

## Locating all loop insertions

First clip the initial and final loop runs; this removes at most four letters in total. If only loops remain there were at most two in the entire excursion word. If there are no other loops, the remaining word is loopless. With two petals this is a loopless binary segment. With three petals it gives either one cyclically ordered segment after trimming at most two petals at each end, or a petal occupying at most two runs and at most six copies, whose removal leaves at most three loopless binary segments. In the cyclic case use the argument of [three-excursion periodicity](2026-11-27-170442-three-excursion-periodicity.md), allowing pure run size three in the present algebra.

Suppose an internal L-run remains. Each such run has a fixed preceding petal I and a fixed following petal J independent of its occurrence. Indeed the immediate predecessor and successor of a maximal L-run are nonloop here. The successor is unique by the two regular spokes obstruction: if L can be followed by two arrows to different petal interiors, retaining the hub and their first marks and taking a quotient gives two regular spokes from the dual numbers to scalar vertices, whose form is zero at (1,1,1). Duality settles the predecessor. See the [one-loop reduction](2026-11-27-173232-a-uniform-reduction-for-one-loop-and-one-simple-excursion.md). When I,J are distinct, every occurrence of adjacent I,J in the nonloop projection must have exactly the same positive number t∈{1,2} of L letters inserted between them: from the last interior vertex of I to the first of J all these paths are elementary in the corner on their two marks. This compares also with any putative bare occurrence. No other adjacent pair is decorated.

When I=J=A, some actual consecutive-A gap is L^t. By prefix comparability, any nonempty gap between consecutive A's must begin with L. Every internal loop run is immediately followed by A, so that gap can contain only L letters. Consequently nothing other than A,L occurs between the first and last A. No internal loop can occur before the first or after the last A by the fixed-neighbor property. Hence the clipped word splits into a loopless prefix on the other at most two petals, one middle word on A,L, and a loopless suffix on the other petals. There are no further omissions. In the case of two available petal types the prefix and suffix have lengths at most three each.

## Two petals and a transition I→J

For I≠J rename them A,B. If these are the only petals, assume A→B in the projection is decorated by L^t, with every other adjacency bare. An internal A-run flanked by B’s gives the actual B-gap A^r L^t. Two different lengths r would give incomparable prefixes at the first differing letter. Thus all internal A-runs have one length r. In the same way the actual A-gaps L^t B^s around internal B-runs are suffix-incomparable for different s, so all internal B-runs have one length s. This uses the [prefix and suffix comparison for nonloop gaps](2026-11-27-163216-linear-loewy-bounds-for-e-finite-monomial-algebras-with-small-cocenter.md).

Use length one for a type having no internal run. Both r,s are at most three; if both exceeded one, projection to the inner marks of A,B would have both kinds of consecutive doubles, which E-finiteness excludes. The alternating run order and the decoration rule now identify the clipped word as a factor of the periodic word with period

    A^r L^t B^s

after at most two surplus petals are trimmed from its initial run and at most two from the terminal one. In a single run keep up to the relevant prescribed size, making only one trim. The same statement works in a factor inheriting a global A→B decoration rule even when that factor has no A→B: it then has form B^s′ A^r′ or just a single such run, with both sizes ≤3. Total initial omissions for the two-petal periodic case, including end loops, are at most eight excursion letters.

## Three petals and a transition I→J

Write V for the projection to the three nonloop types. Since I≠J, a constant run in V is a pure petal run in the original word and hence has size at most three. For any petal a, project all its actual gaps by deleting L. Prefix and suffix comparison survives deletion: images of prefix- and suffix-comparable strings retain those inclusions, possibly becoming equal or empty. Thus all nonempty projected gaps at a begin in the same type and end in the same type. If the projected run word contains distinct types a,b,c in succession, the paths from the last a mark to the first c mark through the middle b-run are elementary. Hence the middle run lengths agree at all such passages, and the direct projected adjacency a→c is impossible: its decorated crossing could contain some L's but no b. These are the exact inputs used by the three-excursion lemma, also in the decorated setting.

If each type has at least three projected runs, the successors σ and predecessors δ from nonlast and nonfirst runs satisfy δσ=1, since two transitions of each source type occur. Thus σ is a three-cycle. Each middle run flanked by its σ-neighbors forbids globally the opposite chord. Every transition follows σ, including those at the ends, and each internal run of a given type has one fixed length. At most one of these three lengths exceeds one, by projection to two marks. The oriented edge I→J occurs and receives exactly L^t in every occurrence; the third petal follows J in the cyclic order. Hence in suitable cyclic notation the period is

    I^r L^t J^s C^u.

Trim at most two surplus petals per endpoint, in addition to the initially removed at most four L letters. All these run lengths belong to {1,2,3}, and at least two equal one. The period has at most seven letters (at most 3+1+1+2); the two-petal period has at most six. If the original algebra has n vertices, the respective arrow lengths of the two- and three-petal mixed periods are at most 3n+1 and 3n: the petal length sums are at most n+1 and n+2, their respective maxima at most n−1 and n−2, and only one petal is taken more than once, at most three times.

If some petal E has at most two projected runs:

* If E equals I or J, each of its at most two runs is incident to at most one decoration (at the outgoing end for I, incoming end for J). All decorations are of this form. Remove the at most six copies of E and the at most four corresponding L letters. The remnants are at most three loopless binary segments. Counting the initial loop trim gives at most fourteen omitted letters.
* If E differs from both, neither boundary of an E-run has a decoration. Remove its at most six copies. The remaining at most three segments on I,J each inherit the global I→J decoration with no hanging endpoint loop. Apply the two-petal result separately. Including the initial loop trim and up to four surplus petals per segment, at most 4+6+3·4=22 letters are omitted outside the at most three periodic factors.

These are finite decompositions; no implication that pure binary periods individually vanish follows from the word argument. Centrality of the mixed periods, and any ambient use of the loopless-binary or single-petal-with-loop bounds, require their corresponding extension tests.
