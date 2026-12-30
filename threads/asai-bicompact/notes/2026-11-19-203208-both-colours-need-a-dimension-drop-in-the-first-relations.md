# Both colours need a dimension drop in the first relations

Date: 2026-11-19T20:32:08+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Let M,N be compatible finite rational tests passing the two-length elliptic residues on infinitely many good fibres of unbounded order. Choose bases h₀,h₁ of the Y first arrows and x₀,x₁ of the X corners. Form the space

    L_Y = {(z,w) ∈ N_source² : h₀z+h₁w=0}.

On it take the four maps to the sink given by the two X corners on each coordinate. If their images on every subspace span at least its dimension, the pair admits a nonzero finite rational common orthogonal. Thus a counterexample on this route needs a strict dimension drop on some subspace of L_Y, as well as the [dimension drop already required on the X first relations](2026-11-19-184837-a-shrunk-subspace-in-the-x-first-relations.md). The asymmetry of the residue pencils makes the earlier argument for X inapplicable to this implication for Y.

For example take the module K on two source generators with the one Y first relation h₀z+h₁w and the X corner relation x₀z+x₁w. Its dimensions are (2,7,3): the four last multiples of the Y relation kill the four Y corner slots and the new sink relation removes one X slot. It passes each matched brick. In fact the first relation alone in the full Y input gives the binary syzygy (z₁a,−z₀a) in each summand, where z₀,z₁ here denote the binary variables. Its cross component in the free X slots is injective on a by the [two ruling evaluations of the matched isomorphism](2026-11-19-160842-kronecker-cut-restrictions-on-the-two-length-residue-bricks.md#testing-a-square-outgoing-summand-on-the-actual-bricks). Both source values must vanish. Compatibility with K makes the single map (z,w)↦x₀z+x₁w injective on L_Y. The theorem therefore excludes K as an incoming quotient in every compatible enlargement using these residues.

## Evaluations on the short block

Argue geometrically under the hypothesis of no finite common orthogonal and use its torsion pair. The [short ratio formula](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md) attains an outgoing vanishing at ratio three if every n-dimensional space D of maps from the short last cut H to the last cut of N has n≤3c. Here c is the dimension spanned by its evaluations on the six first slots, modulo the native source tuples of N, as in the [slot calculation](2026-11-19-165859-joint-injectivity-of-the-y-corners-forces-a-short-witness.md#estimating-submodules-of-the-induced-outgoing-test). The residues already supply the incoming open at three, and the two opens meet after amplification. The source tuple map of N is injective since the source simple is torsion.

Let P be the space of actual pure X tuples obtained from D, p its dimension and p′ its dimension modulo native tuples. Let D₀⊂D consist of maps killing these two X slots on the entire binary-linear coefficient space. Such maps kill the sink because the X corners span it. They factor at the middle through the binary quartics, into the joint last-arrow kernel of N. Write Q for the span of their pure Y evaluation pairs on binary cubics, q=dim Q, and j for the dimension of the sum of the two coordinate projections of Q.

The two coordinate projections define a two-arrow representation with source Q and joint target of dimension j. It is generated as a representation by the images of the maps from the binary multiplication pencil B₄ of dimensions (4,5) induced by D₀: this is the definition of Q and of the joint target. Hence it is a quotient of a sum of B₄. The endomorphisms of B₄ are scalars by the two overlapping monomial shifts; its Euler self-pairing is one, so its first self-extension vanishes. Heredity gives vanishing of its first extension into the quotient. Since the morphism associated with each member of D₀ determines its entire quartic map, the Euler formula gives

    dim D₀ ≤ 4q−3j,                 q≤2j.

On the pure X tuples let t be the dimension of the span of the two X corner evaluations. A map in D/D₀ is determined by the two pure X tuples f₀,f₁ obtained on the two binary linear coefficients. They satisfy x₁f₀=x₀f₁ by binary multiplication at the sink, where the corner evaluations on tuples are taken via fixed last-arrow expressions. This linear equation on P² has rank t. Consequently

    n ≤ 2p−t+4q−3j.

The space Q injects modulo native source tuples. In fact a source value giving one of these tuples has zero X first values and both Y first values in the middle socle. It belongs to the largest first-cut submodule of N since all its corners vanish. On that submodule any nonzero X first direction is injective by the [four-arrow cut bound](2026-11-19-160842-kronecker-cut-restrictions-on-the-two-length-residue-bricks.md). Hence the source value is zero.

Let i be the intersection dimension of the projected P and Q. We have p′+q−i≤c and q≤c. The native source vectors whose X tuple belongs to P and whose Y tuple belongs to Q form a space Z of dimension p−p′+i. Indeed P and Q have disjoint coordinate supports before projection, and the projection kernel on their sum consists exactly of the tuples of Z. The Y first row sends Z² into the joint projection space of dimension j. Its kernel is contained in L_Y, and the X corner images of both coordinates there lie in the space of dimension t above.

Let δ be the maximum, over subspaces of L_Y, of their dimension minus the dimension spanned by those four images. Applying this bound to the kernel on Z² gives 2(p−p′+i)−j≤t+δ. Substitution yields

    n ≤ 2p′−2i+4q−2j+δ ≤ 2c+q+δ ≤ 3c+δ.

Thus δ=0 forces the short finite witness. If the exact outgoing ratio exceeds three, any maximizing D satisfies δ≥n−3c>0. All conclusions about finite witnesses descend to ℚ by restriction of scalars.

## A bound from the Y first pencil alone

There is a second exclusion when the two Y first arrows of N are jointly injective. Then p=p′, since a pure X tuple coming from N would have both Y first values zero. Suppose that for every source subspace Z the sum of its two Y first images has dimension at least γ dim Z, with 2/3≤γ≤2. On the overlap above dim Z=i and j≥γ i. Dropping t and using j≥q/2 gives

    n ≤ 2p + min(5q/2, 4q−3γ i).

Since i≥p+q−c, we have the bounds 2p+5q/2 and (2−3γ)p+(4−3γ)q+3γc. Weight the second by 2/(3γ) and the first by its complement. The p terms cancel, giving

    n ≤ 2c+(1/2+1/γ)q ≤ (5/2+1/γ)c.

In particular a single injective Y first direction gives an outgoing vanishing at ratio 7/2, expansion by at least 2/3 gives one at four, and an injective Y first row gives one at three. An incoming short ratio at least the corresponding value suffices for finite detection.
