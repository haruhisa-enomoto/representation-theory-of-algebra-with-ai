# Second radical layers on four exchanged-vertex hosts

Date: 2026-11-20T04:37:07+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

The concrete words, symbolic diamond checks and integer radical-layer dimensions have a [replay and output manifest](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-deformations-and-two-sided-kernels.md). Path rows are sources. The vertex involution g exchanges 0,1. All statements hold over every field.

## A restriction on the original 39-letter word

Use the 2,503-dimensional input word in Claim 225, with zero-based labels. Its endpoints, in label order, are given by

    30² 31² 21² 02 10² 21² 02 13² 31 01² 03² 30² 20⁴ 23⁴ 31 03² 32 12² 13² 03 13.

Here ij denotes i→j and an exponent counts distinct arrows. Keep the four rules (37,2)→15, (37,3)→16, (38,0)→7, (38,1)→8, up to arbitrary nonzero scalar multiples. Allow each remaining descending pair ab to have an arbitrary linear combination α_ab of parallel one-letter outputs. Assume that these length-reducing rules have the strictly increasing paths as normal basis, and that the positive ideal J is nilpotent. Write H_m(i,j) for the i,j dimension of J^m/J^(m+1). Under a g-invariant H₁ one has

    H₂(0,2)=H₂(1,2)  ⇒  H₂(0,3)−H₂(1,3) ≥ 6.

In particular even the first two full layers cannot both acquire the exchange in this entire class of laws.

Here are the short word tests used in the proof. A coefficient of c in α_ab is zero if some arrow x ending at the source of a satisfies a<x<c, or an arrow y starting at the target of b satisfies c<y<b. In the first case the normal term xc in reducing xab cannot arise on the other side of the overlap, whose surviving two-letter terms must end in b. The outgoing test is its right-handed counterpart. The no-loop condition gives b≠c and a≠c. Applying these two open-interval tests gives the following complete inventories of potentially nonzero outputs in the indicated endpoint spaces.

| Output space | Possible left inputs | Possible right inputs | Possible output labels |
|---|---|---|---|
| 0→2 | none | | |
| 3→2 | none | | |
| 0→3 | 15,16 | 12,13 | 17,18 |
| 2→3 | 21–24 | 17,18 | 25–28 |

In addition, every product of a label in 21–24 with one in 15,16 has zero output. These are descending products, so these products vanish. The replay checks all ordered pairs against the two displayed interval tests.

The only linear relations on old arrows modulo J² are the α_ab. This follows by reducing the presentation modulo the square of the free arrow ideal. Thus the 0→2 arrows 6,11 and the sole 3→2 arrow 32 are primitive, and 1→2 has two independent primitives by symmetry. The old 0↔1 spaces of primitive arrows are zero by the four original rules. All two-step primitive paths 1→2 must therefore pass through 3. The 1→3 arrows 35,36,38 are after 32 and multiply it to zero: those descending products would have to land in the old arrow span 1→2, which meets J² in zero. This leaves 12,13 followed by 32, and H₂(1,2)≤2.

At 0→2 consider the four normal words x32 for x=17,18,30,31. Projection of J³ onto their coordinate space has dimension bounded by the span of the α_ab at 0→3. Indeed, 32 can never be produced by a contraction. Reduce all letters before the last one first. A word of length at least three can project onto these four words only if it ends in 32 and some single-arrow term survives in its preceding segment. Any reduction involving the final 32 removes it permanently. The vector of single-arrow coefficients for that preceding segment lies in the span of the α_ab, since all its terms with two or more surviving letters already belong to J². At 0→3 these coefficients have support entirely on 17,18. Hence H₂(0,2)≥4−dim span{α_ab at 0→3}. Equality across the exchange forces that span to contain both 17 and 18. In particular H₁(0,3)=3.

Every 2→0 arrow 21–24 annihilates 15 and 16. Associativity then makes it annihilate the span of their products with 12 and 13, which contains 17 and 18. The table shows that all possible outputs into 2→3 consequently vanish. Both factors of each of the eight increasing products (6,11)(25–28) can now never be produced by a contraction. None of these normal words can occur in any expansion of a word of length ≥3. They are independent modulo J³, giving H₂(0,3)≥8. The only intermediate vertex for two-step primitive paths 1→3 is 2. All such products descend from labels 33,34 into 25–28, so lie in J² intersected with the five-dimensional old 1→3 arrow span. That intersection has dimension 5−H₁(1,3)=2. This gives the stated gap.

The restriction fixes the quadratic initial words, allows arbitrary mixtures of one-letter outputs, and retains the four nonzero contractions. It says nothing about quadratic output tails, different initial words or all components in the variety of associative laws.

## Exact families on the original vertices

First, the diagonal discrepancy can disappear at the original dimension. Add a parameter times each of the following rules, retaining the four old rules throughout:

    (25,0)→22, (25,20)→21, (28,0)→23, (28,1)→24,
    (25,2)→5, (25,3)→4, (26,3)→9, (28,2)→10.

The primitive quiver remains invariant and H₂(0,0)=H₂(1,1)=4. The (0,3),(1,3) entries are 8,0. The complete matrices are in the replay output.

A single new arrow on these same four vertices gives an example with both full layers invariant. Prefix one arrow 3→2, increasing every old label by one. Keep the four old rules with these shifted labels. Add the following rules, all with a common scalar parameter λ:

    (17,13)→19, (17,14)→18, (32,0)→12, (33,10)→15,
    (33,11)→30, (33,24)→20, (33,25)→21, (35,27)→37,
    (35,28)→36, (38,0)→7, (39,0)→35, (39,33)→34.

Every undisplayed descent vanishes. All reductions strictly decrease length. For each of the 604 descending triples in the first example and the 636 in the second, both reductions terminate at zero. The certificate checks this before any field specialization, including the exponents of λ. There are no other critical ambiguities. Thus the increasing normal paths form a free basis over the parameter ring. In each fiber the old word-length filtration has the ordered monomial algebra as its associated graded. Its simple bar homology is bounded by the longest strictly descending chain, of length nine in both examples. The bounded filtration in each degree on the reduced bar complex transfers this upper bound on global dimension to all fibers. Nilpotence follows as well from the finite radical depths below.

At λ≠0, each arrow has finite depth h_c computed recursively as the maximum of one and the sums h_a+h_b for rules (a,b)→c. The recursion terminates here, giving maximum depths two and three, respectively. Since every output is a single arrow, a normal word has depth equal to the sum of its letters' depths: a contraction partitions any contributing input into subwords and longest expansions concatenate. The radical polynomial matrix is the ordered product of I+z^(h_c) E_(source c,target c). For the 3,252-dimensional example the first two matrices are

    H₁ = [0 0 0 3]       H₂ = [0 2 4  0]
         [0 0 0 3]            [2 0 4  0]
         [4 4 0 4]            [0 0 4 24]
         [2 2 2 0]            [6 6 0 16].

At degree three the two diagonal leaf dimensions are 8 and 4. The new Cartan matrix is the old one times the extra factor I+E₃₂ on the left, preserving the numerical exchange and determinant −1 on its fixed lattice. Therefore full symmetry of the first two layers coexists with finite global dimension and negative numerical orbit determinant, and the given third layer still prevents the exchange.

## Doubling the detectable radical degree on the same vertices

For this four-vertex exchange one can move the first asymmetric degree arbitrarily far. More generally let A be a split augmented finite-dimensional algebra with radical J and finite global dimension. Suppose early and late packets of nonloop arrows can be chosen with the following properties. Each packet is a space on one oriented edge. Their ordered elementary matrix products commute with g (for instance, package two commuting parallel-source or parallel-target orbit partners together). For every primitive basis vector of J/J², choose a distinct composable pair consisting of a late arrow followed by an early arrow with the required endpoints. Fix radical lifts for that basis.

Order the packets with all the early packets first, then one block containing J, then all the late packets. A normal word has strictly increasing block labels. Multiply adjacent J-factors by their ordinary product in J. Kill every descending pair, except for the chosen late-early pairs, whose products are λ times the chosen old radical lifts. These rules with linear reduction on J terminate by length. The only triples with two J-contractions agree by associativity of A. A J-contraction next to a vanishing descent remains in J and still gives zero. In a triple with a chosen late-early descent, the alternative reduction, if any, is a vanishing descent among late or among early arrows; multiplying its old output by that preceding late or following early arrow also vanishes. This proves confluence and flatness.

For λ≠0 give each outer arrow weight one and J^m weight 2m. On a normal tensor use the sum filtration. Products preserve it since each outer contraction has cost two and lands in J, and ordinary multiplication respects the J-adic filtration. The resulting filtration is exactly the radical filtration. All of J sits in the square of the total positive ideal, because the chosen primitive lifts generate the nilpotent algebra J and each lift is a product of two outer arrows. All J^m thus acquires depth at least 2m, and every weighted normal tensor is a product of objects of the asserted depths. The finite weight filtration also proves nilpotence of the full positive ideal. Writing P(z),Q(z) for the two ordered outer packet products gives

    H_new(z) = P(z) H_A(z²) Q(z).

At λ=0 the algebra also has finite global dimension. To see this, expand each tensor in the normalized bar of the vertex quotient as a sequence of normal words, putting bars at their junctions. Choose a basis of J for the old block. Record the block types of the expanded tensor, contracting each maximal run of identical types to one type. This run list is preserved by every nonzero bar face: a multiplication either joins two increasing pieces or combines adjacent old J-factors into one in J. Whenever two consecutive runs form a strict ascent, toggle the optional bar at the first such ascent, inserting it if absent and giving zero if present. With sign determined by the number of preceding bars, this is a contraction: the toggle and the face at this ascent give the identity, and all other faces anticommute with the toggle. An internal J-product can shorten an equal run but neither erase it nor change the chosen ascent. For a weakly decreasing list there are mandatory bars at all descents; outer packets cannot repeat consecutively since their edges have distinct endpoints. There can be at most one run of J-factors. The only surviving differential acts internally on that run as the normalized bar differential of A. In the total complex over all run lengths, this piece is a fixed endpoint summand of that ordinary bar shifted by at most the number of outer packets (or a fixed sequence without J). Thus Tor is bounded. Filtering all nonzero fibers by normal-word length makes the chosen late-early contractions vanish in the associated graded, but would also lose the old J multiplication. Instead filter by giving each outer arrow degree one and all of A degree zero. The associated graded is exactly the λ=0 algebra. The induced bar filtration is finite in each homological degree, so bounds on global dimension transfer.

The required outer packets on the original four vertices can be taken in both tiers as three copies of each oriented edge between distinct g-orbits. Put every pair of orbit-conjugate elementary factors next to each other in each tier: they commute since they share source or target. Every primitive edge can route through a third orbit, giving at least nine available pairs for that edge. The original largest multiplicity is five and each new primitive multiplicity is six, so this same template can be iterated. The determinant on the fixed lattice at z=1 is unchanged, since each orbit packet is unipotent there. If the old first asymmetric degree is m, the new one is exactly 2m: the two g-invariant factors P,Q have constant coefficient I, and the commutator in the first possible degree is the old commutator. The resulting examples keep four simple modules and can have any prescribed number of initial invariant layers. Their first asymmetric layer is always finite.
