# Mixed last relations are necessary in the elliptic block quotients

Date: 2026-11-20T05:29:02+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Use the [source-kernel reduction](2026-11-20-052100-removing-source-identifications-from-the-elliptic-incoming-tests.md) for a hypothetical high torsion quotient of copies of the local block L in a failure on the two-length residues. We may take t≥13 independent five-source blocks, with sink loss n=(t−1)/3, so t≡1 modulo three. Let b count the additional middle relations, e the dimension of their last multiples in the native sink of Lᵗ, and g=n−e the number of further independent sink equations.

Choose a linear lift Z of the b relations to the free first slots. In the free corner slots let J=WZ∩K, where W is the last-arrow space and K the native corner kernel defining Lᵗ. This kernel includes the local Y equations. Set j=dim J; the standalone last span WZ then has dimension e+j. We prove two necessary inequalities:

    g ≥ 8(t−12b),                  52j > 5t+4.

The second holds for every choice of lift. In particular, dependencies internal to the added relations cannot alone evade finite detection, even with arbitrarily many such relations. With exactly two extra middle relations one must have t≤22. A separate count using the incoming Hom spaces gives t≥25 for any number of extra middle relations. Consequently at least **three** extra middle relations and **125** independent native sources are necessary in the reduced presentation.

## The elementary first cut after identifying sources

Suppose the first cut consists of u independent transverse pairs before identifying a subspace of dimension v of their native sources. Assume the native X and Y coefficient spaces both still inject, so their images have dimensions 2u and 3u and meet in v dimensions. If 4v≤3u and the sink size y₀ exceeds 4u, this module cannot be torsion in a failure. The corner equations can be arbitrary.

To see this, vary the ruling points of the u blocks independently and vary the two colour embeddings in the fixed (5u−v)-dimensional source. The original member gives outgoing vanishing in the irreducible constant-rank family: each coefficient embedding is injective on its colour, so the first rank is 2u and the last rank 7u. The sink maps on the quotient by the last multiples are unrestricted. Apply the [one-colour deformation with marked source vectors](2026-11-20-041115-deforming-a-square-syzygy-pencil-at-independent-x-contractions.md#realization-in-a-residue). Its pure Y pencil has 3u regular eigenvectors and we may take all their parameters distinct.

Indeed in the [rational model](2026-11-19-154206-elliptic-residue-bricks-with-an-isomorphic-cross-map-at-two-lengths.md) the primary Y corner divisor has the form A+B with A+B=3P in the group law. The two X first divisors go through B and A respectively and have residual points 2P−B and 2P−A. The two secondary Y corner divisors are the fibres of the Y corner ruling through those residual points by the [factorization of the last directions](2026-11-20-041115-deforming-a-square-syzygy-pencil-at-independent-x-contractions.md#identifications-in-the-relation-space). The secondary fibres agree only if A=B or the sum of the two residual points is 3P. Their sum is P and 2P is nonzero. Neither secondary equals the primary for general A: equality would force 2A=2P or 2B=2P, or P=0. Each of the three fibres moves nonconstantly, giving distinct parameters also between blocks at general independent choices.

To prescribe the v-dimensional intersection, mark sums of four eigenvectors from disjoint sets of four. Four distinct points of the twisted cubic span the entire source of I₃, so these prescriptions are independent in every target copy. The [source embedding cost](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md#embedding-the-sources-of-a-kronecker-pencil) at an amplification is max(3u/4,1). The bound y₀>4u gives y₀>4max(3u/4,1), 3y₀>12u, y₀>4v, y₀>2(2u) and 5y₀>4(5u−v). These are precisely the strict budgets for gluing and lifting. The deformation gives a finite common orthogonal, including for u=1 and v=0.

## Removing the source coefficients of added relations

For any subspace A of the native sources one can delete h whole multiplicity directions until the projected subspace A₀ meets neither pure colour. At each step take a nonzero vector of the current subspace in one pure colour. Its multiplicity support has dimension at most three, because the native pure spaces on one block have dimensions two and three. Delete that support. The subspace dimension drops by at least one. Thus h≤3(dim A−dim A₀), and all deletions lie in the original multiplicity support of A.

Let S_Z be the source coefficient span of Z. It has dimension at most 4b by the four first directions. Apply this deletion to S_Z, then kill its projected v-dimensional span in the remaining sources. All b extra middle equations now disappear. There are u=t−h blocks and u≥t−12b+3v. The old local block has twelve sinks, and killing v sources costs at most 4v corners. Of the n sink losses, all e last multiples already vanish after these source deletions. Hence the quotient retains y₀≥12u−4v−g sinks and has just the elementary first cut. Both coefficient spaces still inject.

If g<8(t−12b) then u≥t−12b+3v>0, so 4v≤3u and 8u−4v>g. This gives y₀>4u and the preceding finite witness. This proves the first inequality.

## Moving a lifted system while retaining its intersection with the native relations

The coefficient span S_Z also satisfies dim S_Z≤e+j. Indeed WZ projects onto the full corner pair on the first coefficient span of each colour by the matrix units. Each of the two source spans thus has dimension at most (e+j)/2. Let S_J be the source coefficient span of J, so S_J⊂S_Z. The multiplicity support of S_J has dimension at most 8j: the native corner kernel is K₁⊗V, where dim K₁=4·5−12=8 and dim V=t.

Apply the pure-colour deletions only to S_J, removing h≤8j directions. Put u=t−h and let d be the dimension lost from S_J, so 3d≥h. Before passing to this quotient, move Z by changes of native source basis fixing S_J pointwise, while keeping the original blocks fixed. These changes preserve J inside the intersection of the last spans. Equality of the intersection with J and independence of the b middle relations modulo the native firsts are open and hold at the identity. On that open the sink maps through the allowed corners form a vector bundle, with the surjections open. The original torsion module supplies a nonempty outgoing-vanishing open. The pointwise stabilizer of a subspace is irreducible, so we can also impose general position for the projected extra sources.

In detail, modulo the deleted blocks the fixed image of S_J meets neither pure colour. The other basis vectors of S_Z can be varied freely up to linear independence from the fixed S_J. If dim S_Z−d≤2u, their general images leave a subspace avoiding both pure colours. This follows by choosing their projections to extend the two injective projections of the fixed subspace independently in dimensions 2u and 3u. Equivalently a general subspace through the fixed image of the prescribed dimension has the required two projection ranks. The basis vectors can be lifted to independent vectors before quotienting. Write v for the dimension of the projected moved S_Z; always v≤e+j−d. Killing these v sources leaves just the elementary first cut with at least 12u−4v−g sinks.

Suppose 52j≤5t+4. Since n=(t−1)/3, we have

    g + 4(e+j−d) + 3h
        ≤ 4n+4j + 5h/3
        ≤ 4n + 52j/3 ≤ 3t.

Here g=n−e, 3d≥h and h≤8j. Moreover u≥t−8j≥(3t−8)/13>0. The displayed bound gives e+j−d≤3u/4, justifying the required general position. We obtain 4v≤3u and y₀≥9u. The elementary first-cut criterion again gives a finite common orthogonal. This proves the strict lower bound on j.

For b=2 one has e≥1 by injectivity of joint last evaluation on L. At t=25, g≤7<8(t−24), and the same strict inequality holds for t>25 since g≤(t−1)/3−1. Thus t≤22.

## How many maps can the extra middle equations kill?

In the native last cut of Lᵗ, the b middle vectors and their e-dimensional span of last values form a subrepresentation P of dimensions (b,e). Choose an ordered basis of these middle vectors. Adding them successively gives a filtration of P with cyclic factors (1,rᵢ), where 0≤rᵢ≤4 and Σrᵢ=e. Define k(0)=k(4)=0, k(1)=2 and k(2)=k(3)=1. Then every such ordering satisfies

    g ≥ 2 + Σ k(rᵢ).

Indeed the native local solution space into a general residue has dimension t(d+1). Imposing the b middle relations costs at most dim Hom(P,H_d), where H_d is the last cut of the residue: restriction to P is a linear map into this space, and its kernel consists of the solutions killing the relations. The g independent remaining sink equations cost at most 4dg. For a cyclic factor (1,r), a map to H_d is specified by the middle image in the joint kernel of its 4−r last relations. The [fixed-subspace bounds for the last cut](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#a-quotient-with-the-full-coinduced-middle) give upper bounds 0, d+1, 5d+1, 8d+1 and 12d for r from zero to four. In particular at r=2 projection on one of the two allowed coefficient functionals costs at most 4d, with kernel of dimension at most d+1. At r=3 every nonzero last arrow has rank at least 4d−1. These estimates hold on all sufficiently good residues of large order, for arbitrary coefficient subspaces.

Left exactness along the filtration bounds the entire Hom space by (3e−Σk(rᵢ))d+e. Since e<t, incoming vanishing requires 3e−Σk(rᵢ)+4g>t=3(e+g)+1. This proves the inequality. It applies also to flags starting with any specified nonzero vector.

We first dispose of e≤2 for all t≥13. The case b=0 already forces finite detection. Any nonzero single middle vector whose last span has rank at most three uses at most twelve multiplicity directions by the [one-vector rank bound](2026-11-20-052100-removing-source-identifications-from-the-elliptic-incoming-tests.md#at-most-one-further-middle-relation). At rank one it uses at most five. To see the improvement, its three-dimensional annihilator in W has no common first kernel on either colour, since each matrix presentation is the full two-by-two space. This kills the X-on-Y component. On the Y-on-X component, a rank-two first tensor has independent last values on the three-plane before the single local equation; a rank-one tensor would require a common first kernel. Thus only the diagonal eight-dimensional middle remains. On each of its three separate Y slots some member of the annihilator has nonzero evaluation in that slot's row: the kernel of the projection from W onto the two first functionals of a fixed corner row is only a plane. Joint evaluation on the three slots has rank at least three, leaving at most five diagonal dimensions.

The multiplicity support of the b middle vectors equals that of their collective last span because joint last evaluation on L is injective. If one vector spans all e sinks, all are therefore supported on at most twelve multiplicity directions when e≤2. Otherwise at e=2 choose two vectors with independent rank-one last images; their combined support costs at most ten. Delete this support, leaving s≥t−12 blocks. The sink size is at least 12s−g with g≤(t−1)/3−1<4(t−12). The elementary first-cut criterion gives the contradiction.

For t=13,16,19,22 the available total loss n is 4,5,6,7 respectively. At e≥3 the minimum of Σk over positive partitions of e into parts at most four, for e=3,4,5,6,7 in order, is 1,0,2,1,1. This excludes e≥5 throughout these four sizes, since g=n−e. It also excludes e=3,4 at t=13,16. At t=19,22 and e=3 or 4, a single vector spanning all e sinks would support all middle vectors on at most eighteen multiplicity directions. At least one block remains after deleting them, and g≤4 gives more than four sinks per remaining block. Such a vector is therefore impossible. Now every positive filtration part is at most e−1. For e=3 the minimum cost rises to three (2+1), requiring g≥5, and for e=4 it rises to two (2+2), requiring g≥4. The available g is at most four and three respectively. This excludes all four sizes with any number of additional middle equations. In particular the upper bound t≤22 for b=2 is incompatible with incoming vanishing and finite-witness avoidance.

## Canonical implications

For quotients on the reduced local-block presentation, the search requires a linear number of last multiples of the added first relations in common with the native corner kernel. The reduced search begins at 25 blocks, needs at least three independent extra middle equations, and must reserve enough further sink equations for every flag of the middle equation space. The existence of a compatible pair remains open.
