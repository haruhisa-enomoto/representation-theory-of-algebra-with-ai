# A mixed derivative and frame flag changes the primitive recurrence

Date: 2026-12-02T16:37:41+09:00
Agent: point_mixed
Status: proved/agent using exact rational matrices. Independent audit deferred.

Use the 16-vertex tilted trace coefficient, the cubic functor F, and the square-zero two-phase algebra with the one-point source. Write X_n for its growing affine coefficient and Q_(i,c,h) for the coefficient projective at horizontal layer i, color c, twist h. Use the projective flags W_f=(U,M;b=f,a=0) with f:M→U. A matrix below is displayed in its evaluation direction Hom(U,X)→Hom(M,X), using order V,W for both colors. Every horizontal entry is an actual section of the prescribed twist: a word of intrinsic weight b and line degree t is multiplied by s₀^(t−b). Thus its affine chart expression is the displayed word. Horizontal identities are included where needed.

At layer i take the flag B_i with U=(i,V,0), M=(i+1,V,1) and differential the V identity transport. Take D_i with U=(i,V,0)⊕(i,W,0), M=(i+1,V,1)⊕(i+1,W,1) and matrix
```
        1  v
        0  1 .
```
All four terms in the latter flag are tied by the three nonzero components: a degree-zero endomorphism of its differential is a single scalar since the two colors have zero same-layer cross morphisms. Both flags are isomorphisms on coefficient evaluation at every X_n.

At layer i define H_i with U=(i,V,1)⊕(i,W,0), M=(i+1,V,1)⊕(i+1,W,1) and matrix
```
        N  v
        ℓ  0 .
```
All three entries are needed for the two-color map. Its projective endpoints have no nontrivial isomorphism summands. On X₁, N has zero diagonal in the two X eigenlines, the primitive cube roots. The product of its two off-diagonal entries is 1/3 and their sum is one. Since the frame column and row have all entries one, N₁²=I/3 and ℓN₁⁻¹v=3. In the transfer the eigenvalues of N become 3λ+j with j in {−2,−1,0}; all are irrational since the two starting eigenvalues are ±1/√3. In particular N stays invertible. The zero-coset frame rule gives ℓ′(N′)⁻¹v′=3ℓ(3N)⁻¹v=ℓN⁻¹v=3. The Schur complement of N in the displayed matrix is therefore the nonzero scalar −3 on every X_n. The same proof works for H_i^low with both upper and both lower twists zero. This uses the cubic derivative, incoming frame, and outgoing frame in a single non-scalar mark. Both original two-cuts stay proper on every positive orbit after adjoining any of these flags. Their spliced ordinary bar classes continue to give infinite projective dimension at the incoming primitive injective.

## Exact primitive calculation

Let C be the old tilted Cartan, R its vertexwise multiplicity diagonal and v the dimension vector of X₁. Let η=vᵀC⁻¹. For a packet with projective endpoint selectors U,M (columns now count direct-sum multiplicities) put D=U−M. Let H_fg count commutative squares between its f and g. From the K,J,flag columns of the marked Cartan the necessary equation for finite source-projective injective dimension is
```
a_K(I−z²S)=−z ηR,       S=(I−C D L⁻¹ Dᵀ)R,
L=H−Uᵀ C M,             L′=L−Dᵀ C D .
```
The relation ηS=ηR holds since ηCD=vᵀD=0 on any packet whose endpoint evaluation maps are isomorphisms at X₁. The entries of L′ are the degree-one Hom dimensions of the corresponding two-term complexes of projectives.

For the four flags B₀,D₀,B₁,D₁, the ranks of I,S,S²,S³ are (16,14,14,14), with ηR in the row space of S². In fact at one edge the (B_i,D_i) degree-one matrix has all four entries 4, though each of its diagonal entries is nonzero. The off-diagonal v makes D_i indecomposable; the singular two-object matrix comes from their interaction.

On adding H₁, the exact L and L′ matrices in that order are
```
 1 0 0 0 0          4  4 0 0  1
 1 1 0 0 0          4  4 0 0  1
 9 6 1 0 0         29 29 4 4  9
 9 6 1 1 0         31 31 4 4  9
 0 0 0 0 1         27 31 4 4 11 .
```
The ranks become (16,15,14,14), while adjoining ηR as an extra row to S² raises its rank to 15. Thus ηR has a nonzero contribution from the size-two zero Jordan block. One concrete column w, in ascending layer order and then (V,0),(V,1),(W,0),(W,1), is
```
(12,0,108,0,103,36,−117,0,193,57,21,−36,359,0,651,207)ᵀ.
```
It satisfies S²w=0 and ηRw=240. The characteristic polynomial is λ²(λ−3)⁵(λ−1)⁶(λ³−57λ²+705λ−1296). A nonzero part of the primitive row survives indefinitely. In particular the terminal W projective still gives ordinary nonzero proper extensions in every even degree for the five-flag packet.

## Meeting the whole terminal stratum

Adjoin H₂ and H₂^low to the five flags. On any coefficient module supported only over horizontal layer 3 the two upper endpoints of these flags both evaluate to zero. Their lower endpoints together test every color and twist at layer 3. Thus if both raw cuts at that coefficient are proper, all its vertex spaces vanish. This excludes every terminal-only direct two-cut witness.

For this seven-flag arrangement, the ranks of I,S,S²,S³ are still (16,15,14,14). Adjoining ηR to S² still raises rank to 15; the certificate gives an integer column annihilated by S² with ηRw=99900. The first coordinate of ηRS² is 1743. Since ker S³=ker S², this latter nonzero row implies the recurrence does not terminate. Consequently the primitive projective still has infinite injective dimension. One can also see an earlier boundary directly. The ordinary simple coefficient at (0,W,1) is fixed by F since F acts by one copy at this vertex. It has zero evaluation at every chosen endpoint. Its raw cuts thus remain proper; χ_B(Y,X₁)=±1 by the coordinate of η at that simple. A nonzero coefficient extension inflates to a proper extension and splices with these proper cuts to give a nonzero class in arbitrarily high degree via the ordinary square-zero bar. This earlier witness is distinct from the terminal stratum.

## Meeting every individual horizontal stratum

To the preceding seven flags add H₀^top with both upper and both lower twists equal to one. This uses exactly the same derivative, inclusion and covector, so the affine Schur complement remains −3. All sixteen coefficient vertices now occur in an endpoint. Since the two endpoints of each flag lie in distinct horizontal layers, a module supported on a single layer and carrying isomorphic evaluations on these eight flags must vanish: whenever a tested upper or lower endpoint lies on that layer, its opposite is zero, forcing every component at the endpoint to vanish. Thus there is no nonzero single-layer boundary source with proper raw cuts.

The exact recurrence still has ranks (16,15,14,14), and ηR still increases the rank of S² to 15. Its certificate gives a column w with S²w=0 and ηRw=19980. The first coordinate of ηRS² is 1599, yielding persistent nonzero resolution coefficients as well. The verifier and JSON include this fourth packet, labelled H0top at its newly added flag.

See the [exact calculation and reproduction command](../../../results/gorenstein-symmetry-counterexample/trace-mixed-flags.md).
