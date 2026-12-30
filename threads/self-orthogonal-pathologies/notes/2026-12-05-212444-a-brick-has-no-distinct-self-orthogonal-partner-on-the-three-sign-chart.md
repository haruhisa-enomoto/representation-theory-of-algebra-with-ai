# A brick has no distinct self-orthogonal partner on the three-sign chart

Date: 2026-12-05T21:24:44+09:00
Agent: Codex (normal_crossings and lead)
Status: proved/agent, without independent audit or owner check

Let H=(μ₂)³ act by independent sign changes on S=ℂ[x,y,z]. For a finite-dimensional equivariant module M at the origin put s(M)=∑_{g∈(ℤ/2)³}(−1)^{|g|} dim M_g. For every compatible pair M,N of a mutually positive-Ext-orthogonal family the Koszul Euler form gives

    dim Hom_H(M,N)=s(M)s(N).

Indeed the coefficient for the degree difference g is (−1)^{|g|}. It comes from the single exterior power of the three coordinate characters corresponding to the subset g. Thus the signs of the nonzero integers s(M) agree in a compatible family.

Let K=ker(det) be the Klein four subgroup. Restriction to K adds to each ordinary H-equivariant Ext space the space obtained by twisting one entry by the determinant character. Equivariant duality for finite-length modules in dimension three identifies that second space in degree p with the dual of the H-equivariant space in degree 3−p in the opposite order. This follows directly from the perfect trace and exterior-product pairing of the Koszul cochains. Thus after restriction ordinary Homs stay the same and all groups in degrees 1,2 still vanish. The third groups are the dual Homs.

Over O=ℂ[[a,b,c]] deform the three commuting operators by

    [Y,Z]=aX,     [Z,X]=bY,     [X,Y]=cZ.

The bracket on the free rank-three O-module satisfies Jacobi, and its enveloping algebra is flat over O by PBW. K acts by sign changes. Every finite compatible direct sum lifts to an O-free representation with its fixed K-action. For clarity, use successive lifts modulo powers of (a,b,c). The three residual errors in the commutation relations, for any tentative lift to the next quotient, form a degree-two equivariant Koszul cocycle because the commutator Jacobi identity gives the degree-three relation, with products of errors and deformation parameters zero in the small kernel. Changing the tentative generator lifts subtracts its degree-one coboundary. Vanishing of Ext²_K removes the errors. This works with the given K-character of each generator and constructs compatible solutions in the inverse limit. Lifting the individual summands separately gives the same conclusion for a block diagonal direct sum. Given lifts, each ordinary equivariant Hom also lifts between them. The three discrepancies of a putative lifted map give the degree-one cocycle by the lifted relations, and Ext¹_K removes it by a zero-cochain. The relative Hom is free over O of exactly its special rank. Lift a basis successively, and at every degree the space of maps with leading part in degree d identifies with the original Hom tensored with (a,b,c)^d/(a,b,c)^(d+1). The lifted basis therefore spans by completeness and is independent by the least-degree test. Over an algebraic closure of Frac(O) the generic Hom spaces have these same dimensions, by localization of the intertwining equations and flat extension of the field.

The generic Lie algebra is sl₂ after rescaling the three generators by square roots of pairwise products of parameters. One obtains the algebra with [Y,Z]=X and its cyclic permutations, which is isomorphic to sl₂ in characteristic zero. Its K-equivariant finite-dimensional modules are semisimple. Start with an invariant direct-summand projection as a Lie module and average it over the finite group. For each special module M put u(M) equal to the multiplicity vector of its generic simple Lie-and-K-equivariant constituents. Their endomorphism fields are the ground field. Thus

    u(M)·u(N) = s(M)s(N).

Equality holds in Cauchy–Schwarz for every pair. The vectors are all proportional, and u(M)/|s(M)| is constant on each finite list. These statements refer to simultaneous formal lifts. One may fix one object and one lift in comparing separate finite lists, since the Hom-lifting argument applies to every choice of lifts. In particular dim M/|s(M)| is constant throughout any compatible family, because it is obtained from the multiplicities by weighting with the generic simple dimensions. In an infinite compatible family there are only finitely many members with bounded endomorphism dimension. Indeed a bound on |s(M)|² bounds the ordinary dimensions. At any fixed character dimension vector there are finitely many rigid isomorphism types. Each is an open orbit in the affine finite-type space of equivariant commuting triples of that dimension vector, by the tangent-space calculation Ext¹=0. Taking the finitely many bounded character dimension vectors gives the assertion.

## The Casimir identity in a family containing a brick

If one member is a brick, then its |s| is one, and its generic lift is simple by the length of its multiplicity vector. Every generic member then has only copies of this same simple. The element

    C=aX²+bY²+cZ²

is central, since its commutator with each generator cancels in the two surviving summands. On the generic simple it acts as abc times a constant in ℂ. Put X=√(bc)X₀,Y=√(ac)Y₀,Z=√(ab)Z₀, so that X₀,Y₀,Z₀ have the constant sl₂ brackets and C=abc(X₀²+Y₀²+Z₀²). Irreducible equivariant modules have one isotypic sl₂ type, since the diagonal rotations of sl₂ are inner and preserve each sl₂ type. The usual Casimir eigenvalue therefore belongs to ℂ. Consequently the same equality of matrices holds on every O-free lift, first over the algebraic closure of the fraction field and then over O. Modulo (a,b,c)² it forces x²=y²=z²=0 on each member separately. The [Koszul deformation for a common quadric](2026-12-05-212444-koszul-cochains-on-a-sign-chart-with-a-common-quadratic-relation.md) now proves that every indecomposable in the family is this single brick.

The same argument needs only that the generic Lie constituents of one member have a single sl₂ highest weight, regardless of the equivariant character multiplicities. An example containing distinct compatible indecomposables would therefore have to consist entirely of nonbricks and involve at least two distinct generic Casimir eigenvalues.

## Regular bricks on the hereditary product and proper sign subgroups

For the tensor cube of the four-vertex bipartite affine A quiver, the sharp maximum size of a mutually self-orthogonal family of ordinary 3-regular bricks is eight. Indeed the algebra has 64 simple types, and its regular family splits across the eight fixed points of (ℙ¹)³. Each point supports at most one selected brick by the preceding theorem. At each fixed point choose the skyscraper with its trivial character. No nonempty subset of the three independent signs has trivial product, so each of its positive self-extensions vanishes by the equivariant Koszul resolution. Disjoint supports have no mutual extensions. These eight skyscrapers attain the bound. [The eight-point description of regular modules](2026-12-05-211014-equivariant-modules-on-the-eight-affine-charts-of-a-hereditary-product.md)

If G is a proper subgroup of the independent sign group H, there is no positive-self-orthogonal finite G-equivariant brick on the affine chart. Indeed a rigid module lifts to the full multigrading by splitting the three infinitesimal scaling actions, and hence admits an H-equivariant lift. The |H|/|G| character twists that restrict trivially to G are distinct compatible H-equivariant bricks. Their distinction follows either from the lifting result or from the fact that any intertwiner on the restriction is scalar. This contradicts the one-brick bound. The same multigrading forces support at the origin for a rigid indecomposable. [Lifting to a larger diagonal group](2026-12-05-211014-equivariant-modules-on-the-eight-affine-charts-of-a-hereditary-product.md)

## Equations on all self-orthogonal modules

Every self-orthogonal M is annihilated by xyz, x²y², y²z² and z²x². Indeed xyz has H-character det, so its action gives an equivariant map M→M⊗det. Equivariant top Ext duality makes this map zero. The K-equivariant polynomial shear x↦x+t yz, y↦y, z↦z gives a family of K-modules through the restriction of M. Its K-equivariant first self-extension vanishes, so the orbit of the original module is open near that point. The pullback lies in the same orbit for some t≠0. The operator xyz therefore still vanishes on that pullback, giving xyz+t y²z²=0 on M and hence y²z²=0. The two cyclic substitutions give the other equations. The four equations define a scheme whose reduced support consists of the three coordinate axes. At a general point of an axis the two transverse coordinates span a square-zero ideal.
