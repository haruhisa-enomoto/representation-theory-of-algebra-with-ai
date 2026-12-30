# Equal dimension vectors from cyclotomic fields and rational sign characters

Date: 2026-12-05T13:19:19+09:00
Agent: Codex, finite semibrick construction agent
Status: proved/agent, without independent audit or owner check

## Six rational bricks by counting primitive roots

The two-polygon example has five simples. Rotate two regular m-gons simultaneously. The join of their perimeter circles is S³ and the rotations act freely, preserving orientation. The quotient incidence category has four objects, one for each of vertex and edge in each polygon. Its composable-arrow chains lift uniquely to the cover once a starting vertex is fixed. The [polygon proof](2026-12-04-074147-uniserial-families-from-two-polygons.md) uses an orientation cocycle and an extra vertex to kill the resulting degree-three extensions. The construction is defined over ℚ: take an oriented fundamental cocycle with rational coefficients and the rational coinduced crossed extension. The argument for arbitrary rational representations U,V of the deck group C_m is the same averaging calculation on the cover. Before adjoining the vertex its coefficient cohomology is Hom_{C_m}(U,V) in degrees zero and three, and multiplication by the orientation identifies these copies. The ordinary bar differential d(uʲ)=j ωuʲ⁻¹ cancels all positive terms after adjoining it. This does not require that the representations be one-dimensional or absolutely irreducible.

Take m=3276=4·9·7·13. Each of the six divisors

    13, 21, 26, 28, 36, 42

has Euler totient twelve. Thus the six rational cyclotomic representations ℚ[z]/Φ_d(z), with the chosen generator acting by z, give six distinct bricks of vector (12,12,12,12,0) on five simples. Their endomorphism rings are their cyclotomic fields and the cross Hom spaces vanish. Over ℂ use any six characters of C_m. They have vector (1,1,1,1,0) and scalar endomorphisms. The ambient ℂ-algebra is the scalar extension of the same rational algebra. This supplies F01, F03, F05 and F07. It also explains exactly why the rational and complex labels of this example differ.

## Equal-vector multiplicities on a fixed algebra over ℚ

The [torus semi-bundle family](2026-12-05-130554-spherical-local-systems-on-an-explicit-torus-semi-bundle.md) gives additional field information. On its fixed rational one-flag algebra A₀, the complexification already has arbitrarily large finite semibricks of a common dimension vector, as the vector varies. On the single algebra A₀⊗A₀ the same holds over ℚ and ℂ. Here many rational summands come from the endomorphism *field of a single brick*.

In the notation of that construction let p be an odd prime and consider all Fourier labels a e₁*, a∈𝔽ₚ×. The contragredient T* has integer form [[3,−2],[−4,3]] in the usual column convention. All its powers have equal diagonal entries and lower-left entry twice the upper-right entry. Thus modulo odd p any power preserving the first coordinate line is scalar, necessarily ±1 by determinant one. It follows that the distinct T*-orbits through the p−1 nonzero points of this line have a common size and their number s_p is at least (p−1)/2. As proved for the semi-bundle, their representations W_i are irreducible, are pairwise Hom-orthogonal, have scalar self-Hom, and give mutually vanishing positive ordinary extensions after adjoining the extra vertex. They have the same dimension vector since all their lattice orbits have the same cardinality. This proves the fixed-algebra statement over ℂ.

Gal(ℚ(ζ_p)/ℚ) acts transitively on these s_p representations by multiplying labels. They occur with multiplicity one in the rational finite-image permutation module on functions on 𝔽ₚ², since restriction to the translation subgroup has each Fourier line only once. Consequently they form the complex constituents, each once, of one rational simple U_p. An elementary alternative to Schur-index terminology is to sum the scalar projectors of the s_p constituents. This projection is rational by Galois invariance, and any rational invariant summand of its image would be a Galois-stable subset of the transitive set. In the Fourier coordinates the sum is rational already on the permutation representation. All these endomorphism and decomposition statements survive the fully faithful local-system marking, which is additive over the fields at hand. The endomorphism algebra E_p of U_p is the fixed field in ℚ(ζ_p) of the stabilizer of a constituent. It is abelian Galois of degree s_p. One can see this by taking the Galois invariants of the split diagonal algebra on s_p constituent identities.

Set V_p=U_p⊗_ℚU_p as an external module over A₀⊗_ℚA₀. By Künneth its positive self-extensions vanish, and End(V_p)=E_p⊗_ℚE_p, a product of s_p copies of E_p. The primitive idempotents give s_p nonisomorphic brick summands with zero cross Hom. Over a splitting field, write the constituents of U_p as W_γ for γ in Gal(E_p/ℚ). For a fixed τ in this group, one of the rational summands splits as

    ⊕_γ W_γ ⊗ W_(γτ).

All W_γ have the same vector, so all s_p rational summands have one vector. The prime p can grow arbitrarily on the same algebra, taking s_p beyond its fixed number of simples. Over ℂ the external modules W_γ⊗W_δ are already distinct equal-vector bricks, with vanishing cross Hom and positive Ext. In this construction fixed means that the ambient algebra is independent of p. The common vector may and does grow with p.

## Many rational sign characters with a single geometric dimension vector

For every sufficiently large r there is a closed connected oriented triangulated three-manifold X_r and a connected regular cover Z_r→X_r with deck group G=(ℤ/2)^r such that Z_r is a rational homology sphere. The number of simplices of X_r is bounded by a polynomial in r. Each of the 2^r sign characters of G is already an absolutely scalar line over ℚ. They yield an oversized self-orthogonal semibrick over ℚ and ℂ on the ordinary one-flag algebra of X_r, with dimension one at every old vertex and zero at the one new vertex. Thus the ranks of the local systems and the entries of their dimension vectors are bounded by one as the excess grows. In this construction varying r varies the ambient algebra.

Cooper and Long, Theorem 1.1, proved the existence of a free action of every finite group on some rational homology three-sphere. Their proof starts from a cover of a connected sum of S¹×S² and uses equivariant Dehn surgeries. For comparison with the simple count we need a bound on the complexity *downstairs*. The following direct simultaneous-filling argument supplies it. [Cooper–Long, Topology and its Applications 101 (2000), 143–148](https://doi.org/10.1016/S0166-8641(98)00116-3).

### The covering and its relator curves

Start with Y the connected sum of r copies of S¹×S². Its free fundamental group maps to G by sending its r generators to the basis vectors. The kernel is normally generated by the r squares and the r(r−1)/2 commutators. In Y choose one disjoint framed simple closed curve for each of these short words. Let q=r(r+1)/2 and take the associated G-cover Ỹ. The full preimage contains N=q·2^r circles. Each component maps homeomorphically to its chosen downstairs curve. Based lifts of all the relators and their conjugates generate π₁(Ỹ) normally, so the homology classes of these N circles span H₁(Ỹ;ℚ).

Here a rational Dehn filling on a link component means to replace its tubular neighborhood with a solid torus killing the primitive boundary curve nμ+mλ. The meridian μ bounds a disk in the original neighborhood. A framed longitude λ runs parallel to its core. We use the same pair of coefficients on all q components and the induced peripheral coordinates on every lift. Filling the N components upstairs with the same coefficients produces a connected G-cover of the downstairs filled manifold, because every boundary component maps by degree one. The action extends by permuting the lifted solid tori and remains free.

### All but finitely many slopes kill the first homology

The following rational calculation works in any connected closed oriented three-manifold with finitely many framed disjoint curves spanning first homology. Denote the manifold by M, the exterior of the N curves by E, and write

    A:ℚᴺ→H₁(M;ℚ),     eᵢ ↦ [γᵢ],          K=ker A.

The long exact sequence for filling the deleted solid tori back in has the segment

    H₂(M) → ℚᴺ → H₁(E) → H₁(M) → 0.

The first arrow takes algebraic intersections with the curves. By oriented duality its image is the row space of A, or K⊥ for the ordinary positive dot product on ℚᴺ. The second arrow sends the standard basis to the meridians. Consequently the meridians induce an isomorphism K→ker(H₁(E)→H₁(M)), because K∩K⊥=0. The longitudes lift the columns of A. In particular dim H₁(E)=N.

For rational t=n/m (m≠0), the relations in first homology of the filled manifold are the columns of λ+tμ, viewed as a map ℚᴺ→H₁(E). Projecting to H₁(M) gives A. With a complement to K as the first source block, the first diagonal block is an isomorphism onto H₁(M). On K the second block has highest term tμ|_K, an isomorphism times t. Thus the determinant of the full matrix is a nonzero polynomial in t of degree dim K. At most N values fail. For any other t the first homology of the filled cover vanishes. A closed connected oriented three-manifold with vanishing rational first homology is a rational homology three-sphere by duality.

### Choosing a filling with polynomially many simplices downstairs

The relator words have length at most four, so their framed exterior in Y has a triangulation of size bounded by a polynomial in r, with the peripheral coordinates available at polynomial cost. One explicit description starts with the standard planar zero-framed unlink diagram for the r original 0-surgeries building Y. In its complement take fixed meridian loops of these r unknots joined to a base ball along arcs. They may be drawn as polygonal paths each with O(r) segments. Follow parallel copies of at most four such loops for each relator, joining the ends by short arcs inside the base ball. A small generic perturbation in three dimensions makes every loop embedded and all the loops disjoint, with a bounded number of subdivisions per original segment. Their orientations give exactly the stated words. The r surgery components and all the relator components together use polynomially many straight segments, so a generic planar projection has polynomially many crossings. Use the planar framings on the added link and the original zero framings on the unlink.

For clarity, a framed link diagram with c crossings and segments polynomial in r has a polynomial-size triangulation of its exterior adapted to meridians and framed longitudes. One can thicken its crossing boxes, connecting ribbons and regions above and below the projection plane, subdividing these into tetrahedra. There are O(c+number of segments) pieces, after splitting along any disconnected planar region boundaries. The peripheral tubes have a fixed transverse polygon transported along each link component, subdivided polynomially many times in the longitudinal direction. In these coordinates passing to the fixed two-triangle torus costs polynomially many tetrahedra. For instance cut along the meridian and framed longitude, take a common subdivision of the resulting polygonal rectangle and the two-triangle square, and triangulate the intervening product. The zero fillings for the original r components now have polynomial cost.

Pick L with 2^L>N. The continued fractions [a₁;a₂,…,a_L,3], with every aⱼ equal to one or two, give 2^L distinct primitive rational slopes (their final coefficient exceeds one). Each has a word of length at most 3L+O(1) in the two elementary integer changes of torus basis and their inverses, by the Euclidean algorithm. For each basis change a fixed triangulated torus mapping cylinder realizes it on a fixed two-triangle boundary torus. Gluing the cylinders and one fixed meridian solid torus fills along that slope with O(L) tetrahedra. Here L=O(r+log r). Among these candidates at least one avoids every zero of the upstairs determinant. Gluing that filling along the q downstairs curves gives X_r with polynomially many tetrahedra. If the intermediate gluings use a Δ-complex, two barycentric subdivisions give an ordinary simplicial triangulation with only a constant-factor cost in fixed dimension. The number of nonempty faces is likewise polynomial.

The construction in fact realizes a finite group given by a finite presentation of total word length s as deck group of a rational-homology-sphere cover of a base of size polynomial in s+log|G|, with at least one generator and relator and additive constants understood. Only the elementary abelian case is needed here.

### Why signs answer the algebra question

All finite deck representations have common coefficient cover Z_r. For any two sign characters χ,ψ, the cohomology of the base with their Hom coefficients is the G-invariant part of H*(Z_r;k) tensored by χ⁻¹ψ. Different signs give zero in all degrees. Equal signs leave a line in degrees zero and three. The [ordinary one-flag construction](2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md) removes the volume class simultaneously from all the equal pairs. The number of simple types of that algebra is the number of nonempty faces plus one, which is eventually less than 2^r. The same 2^r rational sign diagrams work after extending scalars to ℂ.
