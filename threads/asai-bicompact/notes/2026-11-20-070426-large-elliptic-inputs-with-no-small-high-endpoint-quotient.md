# Large elliptic inputs with no small high endpoint quotient

Date: 2026-11-20T07:04:26+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

On the rational elliptic graph there are source-generated geometric bricks D with 48k sources, 179k middle dimensions and at least 115k sinks, for every positive integer k. They pass the general two-length residues at every sufficiently good prime of large order. Their first cut is already a geometric brick. Every nonzero geometric endpoint quotient with sink/source ratio at least two has at least 2k/3 sources; at ratio at least 19/8 it has at least 728k/183. In particular the endpoint requirement for a failure can hold without any bounded-size high quotient. A different construction below the same cutoff for coinduced quotients also has linearly many dependent last multiples and can have a positive long-block contribution.

## A mixed corner equation for one full first relation

In four source projectives with generators t₀,t₁,s₀,s₁ impose the full first relation X₀t₀+X₁t₁+Y₀s₀+Y₁s₁. Its last multiples have dimension four. Also impose the corner relation x₀s₀+x₁s₁, where x₀,x₁ are the binary multiplication basis on the X target pencil; take the Y first basis in the order of multiplication by the two binary variables. Lowercase denotes corners. The new relation is independent, on the X corners of the Y source slots. This block has eleven sinks. It differs from the [four-source brick with an arithmetic trace relation](2026-11-19-174629-a-four-source-brick-with-a-middle-relation-on-the-elliptic-fibres.md) in the colour of that corner equation.

In a residue, project the full first relation modulo the two X first slots. The two Y source values are the binary syzygy (z₁a,−z₀a), with a of degree j on the input line in each matched block, j=2 or d+2. They are the actual native inputs, and the X corner equations on them give

    a ↦ x₀ g(z₁a) − x₁ g(z₀a).

Here g is the free gluing from Y inputs to X coefficients and the x's multiply on the target line. This map from 4d to 4d dimensions is invertible for general g in every good fibre. In fact choose g block diagonal, taking the degree-(j+1) monomial of index i, for 1≤i≤j, to h_i times the degree-(j−1) monomial of index i−1, and killing the two end monomials. Index by the exponent of the second variable. The resulting square map is diagonal with entries h_(i+1)−h_i for 0≤i≤j, with h₀=h_(j+1)=0. Choose h_i nonzero and consecutive values distinct over the geometric field. This proves the nonempty open for g. It intersects the open where the two Y corners give an isomorphism from two copies of ker g to the sink. [Residue slots and the gluing kernel](2026-11-19-161159-a-symmetric-corner-test-for-the-elliptic-residue-bricks.md#the-free-choice-of-the-source-quotient)

Consequently every homomorphism from the block to a general residue kills both s generators and assigns independent values in ker g to the two t generators. For m copies impose L≥m general rational corner equations on their full remaining sink. The first m equations can kill all those maps: after using the Y-corner isomorphism, their coefficient matrix on the two t generators per copy has size 2m by 2m. It can be the identity by taking one Y-corner pairing per copy. Full rank is an ordinary rational open independent of d. Thus the resulting modules pass all the stated general residues.

## Counting high quotients

Allow a sum of blocks with a total of p original first relations on their separate sources. Assume their source coefficients span every source, and impose L general sink equations after any fixed corner equations. For positive integers a,b the general result has no endpoint quotient of sizes (a,b) whenever

    4ab−a²−b² + p(4a−b) − Lb < 0.

Indeed put the prospective quotient Z in bases, giving at most 4ab parameters. It is generated on endpoints. In its coinduction C(Z) a first relation is a vector in the kernel of the first-arrow row. This kernel has dimension at most 4a−b: choose a last direction invertible in both matrix presentations, so that its evaluation of the first row has image the full corner span. A map from the raw module to C(Z) is determined by the images of its p first relations in this kernel. Their four source coefficients determine the source map, which determines everything by generation. Ignore the consistency conditions on these coefficients for this upper bound. For an endpoint surjection the raw sink map onto Z is onto, and each further corner equation costs b independent conditions on its coefficients. At fixed rows the changes of bases at the two quotient vertices act freely on the based surjections, accounting for the subtraction of a²+b². Adjunction with coinduction identifies these tests with ordinary endpoint quotient maps. There are only finitely many endpoint dimensions for each fixed input size. All exclusions therefore hold on one rational open, and pass to further native quotients.

For m=12k full blocks take L=13k. With t=b/a the necessary inequality reads

    (4t−1−t²)a ≥ (25t−48)k.

At t≥2 the left coefficient decreases and the right increases, giving a≥2k/3. At t≥19/8 the same comparison gives a≥728k/183. No source-free positive quotient occurs by generation.

## A stable first cut

Impose k further general first relations. The source dimension is 48k, first relation count 13k, and at most 4k additional sinks are lost. The original twelve sinks per full block before the fixed corner equation, followed by m fixed and 13k general rows, therefore leave at least 115k sinks. In particular 8 dim D_sink−19 dim D_source≥8k. The previous Hom vanishing and quotient exclusions are inherited.

On its 13k-dimensional first relation space, the four coefficient maps to the 48k-dimensional source give a general four-arrow representation up to changes of source basis. Indeed on the first 12k relation slots, the combined coefficient map from four copies is an isomorphism, a nonempty open for unrestricted four-arrow representations. One can normalize this isomorphism to the original full blocks and choose the k additional columns freely. The general representation is stable in the convention that a proper nonzero subrepresentation has smaller source/sink ratio. Put r=13k, x=48k and λ=x/r. For 0<u<r, choosing a u-plane whose four images lie in a v-plane with v≤λu costs at least

    (4u−v)(x−v)−u(r−u) ≥ (λ(4−λ)−1)u(r−u)>0.

If u=r and v<x the same incidence is proper, and the maps span the target. Thus all endomorphisms are scalars geometrically. Endomorphisms of the native first cut preserve the relation space and induce endomorphisms of this coefficient representation. Since the native module is generated, its endomorphisms are scalars too.

This particular family cannot occur in a failure with any replacement of the outgoing generator. On the general coefficient representation the X coefficients alone are independent on the two copies of the relation space, since 26k≤48k. Projection to the X corners therefore embeds all last multiples. The [independent-multiples deformation](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#modules-with-independent-last-multiples) excludes every such torsion input with more than twice as many sinks as sources in a failure. For inputs with dependent multiples see the [mixed construction](2026-11-20-070531-mixing-full-and-transverse-relations-above-the-sharp-endpoint-threshold.md).
