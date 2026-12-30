# A transcendental corner obstruction for an ordinary model of a hyperbolic loop space

Date: 2026-12-06T11:42:30+09:00
Agent: Codex /root/coherent_paths (construction and proofs), Codex (exposition)
Status: proved/agent. Independent audit and owner check are outstanding.

Fix a characteristic-zero field k and even integers d_i≥2. Set B=∨_{i=1}^r S^{d_i+1}. Write V for the graded vector space with basis x_i in degree d_i. Bott–Samelson identifies the Pontryagin Hopf algebra H_*(ΩB;k) with T(V), on primitive generators. The degreewise dual of the primitive-generator coproduct is the shuffle product on words. In particular it gives the full cup product on H^*(ΩB;k). The connected finite-type H-space ΩB is rationally formal. In fact its Sullivan model is the zero-differential free graded-commutative algebra on the desuspensions of the generators in the minimal model of B. The standard rational Sullivan-to-cochains comparison yields associative formality. No higher associative information is lost by giving the full cup algebra for these particular loop spaces.

## One finite ordinary algebra with a coproduct on self-extensions

Let Q=k⊕⊕_i kε_i, with |ε_i|=1−d_i, zero differential, and square-zero augmentation ideal. This is a proper connective graded-commutative dg algebra. For the mark k its normalized bar resolution computes REnd_Q(k) as the tensor algebra T(V), with zero differential and concatenation product. All degrees are finite dimensional, so the dual of the bar tensor coalgebra is an ordinary locally finite tensor algebra in these cochain gradings. Changing the choice of left vs right modules can reverse every word and gives the same Hopf algebra.

The algebra multiplication μ:Q⊗Q→Q is an augmented dg algebra homomorphism. Restricting the trivial module and its endomorphisms along μ produces

    Δ: Ext_Q^*(k,k) → Ext_{Q⊗Q}^*(k,k)
                         ≅ Ext_Q^*(k,k) ⊗ Ext_Q^*(k,k).

In the normalized bar comparison the shuffle chain map BQ⊗BQ→B(Q⊗Q) interleaves copies of ε_i⊗1 and 1⊗ε_i. Composing with Bμ and evaluating the word-length-one coordinate x_i gives x_i⊗1+1⊗x_i. Longer shuffles have no contribution. The restriction preserves composition, so the displayed coproduct is the unique algebra extension of these primitive generators.

Ordinary scalar shortening embeds the source derived category in that of a finite-dimensional ordinary k-algebra A and takes k to a one-dimensional simple M. Therefore the mark's Yoneda composition is T(V). The coproduct is intrinsic to the enhanced marked category equipped with one induced functor to a second ordinary module-derived category. Indeed the external tensor product of the dg bimodule implementing shortening gives a fully faithful functor on thick(k⊗k) inside D(Q⊗Q), by the Künneth comparison on generator endomorphisms, finite cones and summands. Its ordinary target is D(A⊗A); it takes the generator to M⊗M. Transport μ-restriction by these two equivalences on generated thick subcategories. The transported coproduct has coassociative and cocommutative identities on cohomology from μ. Degreewise dualizing its values recovers cup products additively and multiplicatively. Thus one finite ordinary algebra with one one-dimensional module and this functor supplies the full shuffle cochain algebra up to associative quasi-isomorphism. At this step cup is the dual of the coproduct on Yoneda composition.

## A compatible tower with cup as Yoneda composition

Let L=Lie(V) be the free graded Lie algebra. Here it has only even degrees. PBW symmetrization is a graded coalgebra isomorphism Sym(L)→U(L)=T(V). Since all homogeneous terms are finite dimensional and the characteristic is zero, the degree-preserving linear dual is a polynomial algebra on a homogeneous basis dual to a basis of L. This also follows from the usual Lyndon shuffle generators. Choose one homogeneous basis C of L. Each finite degree cutoff N retains only finitely many b∈C with degree |b|≤N.

For m≥2 even, let Z_m be the path algebra of the oriented m-cycle with all length-two paths zero. Let S_m be the one-dimensional simple at a chosen vertex. The minimal projective resolution follows the cycle and repeats every m steps. Its cohomology against S_m is one-dimensional in degrees 0,m,2m,… and zero otherwise. The shift down by one full period on the resolution represents a class whose powers all induce the identity comparison after each further period. Thus REnd(S_m) has cohomology k[u_m], |u_m|=m. It is formal as an associative algebra, since the free associative one-generator algebra may be mapped to the derived endomorphism dga by choosing the displayed period cocycle.

Let A_N=⊗_{b∈C, |b|≤N} Z_{|b|} and S_N the tensor of the chosen simples (empty tensor k). Künneth, using degreewise finite nonpositive projective resolutions, gives

    REnd_{A_N}(S_N) ≃ k[u_b : |b|≤N],    |u_b|=|b|.

The external tensor product of the factor endomorphisms computes all cohomology by the decomposition of Hom of the tensor resolution into terms with convergent nonnegative cohomological degrees. More explicitly, evaluation at the tensor augmentation identifies the comparison at cohomology with the Künneth isomorphism to Hom of the tensor resolution into S_N. All |b| are even, so different factor cocycles commute on the tensor resolution with no sign. Each Z_m is augmented at the chosen vertex. For N'≥N, quotient the new factors by their augmentations to obtain a split algebra surjection A_{N'}→A_N. Inflation sends S_N to S_{N'} and induces the split inclusion k[u_b:|b|≤N]→k[u_b:|b|≤N']. This follows by taking the exterior tensor product of an old cocycle with the identity on every new resolution. The maps on the polynomial models are compatible by choosing the period comparison once for each factor. Restriction along the unit inclusions supplies the retractions on cohomology, since restricting the extra simple to k gives k. Every finite stage realizes a polynomial subalgebra in all degrees, and the stages exhaust the full cohomology algebra.

Equivalently Ahat=lim A_N is a profinite ordinary algebra. The abelian category of its finite-dimensional continuous modules is the filtered union of the finite A_N-module categories under inflation. A finite exact extension and any finite zigzag of morphisms exhibiting equality of Yoneda classes factors through a common finite stage, since only finitely many finite modules and maps are involved. The continuous one-dimensional simple therefore has ordinary Yoneda algebra the indicated union. The degreewise k-linear shuffle algebra identification gives the desired full cup algebra of ΩB.

## A transcendental series forced on any ordinary algebra with a simple realization

Let A be an arbitrary finite-dimensional split basic algebra over k and let p be a primitive idempotent whose simple S has the property

    REnd_A(S) ≃ C^*(Ω(S³∨S³);k)

as unital augmented associative dg or A-infinity algebras. The augmentation convention is automatic for the simply connected formal positively graded model: in a strictly unital minimal comparison all Taylor components evaluated on positive inputs land in positive degrees. Put e=1−p, D=eAe, X=pAe (right D-module) and Y=eAp (left D-module). The power series

    Σ_{n≥0} dim Tor_n^D(X,Y) t^n

is transcendental over ℚ(t). The actual self-Ext Hilbert series required of S, in contrast, is 1/(1−2t²). The obstruction detects the full enhanced endomorphism algebra, including its vanishing higher operations.

Here is a relative-bar proof of the identification behind the obstruction. Write I=⊕_v kp_v and J=rad A. The normalized I-relative bar resolution gives a model for REnd_A(I) as the tensor algebra over I on the graded dual of the I-bimodule J in degree one. The differential splits one letter with the dual of the product J⊗_I J→J. Multiplication is concatenation, possibly after reversing all words under a right-module convention. Its p-corner E models REnd_A(S). Every word starting and ending at p has a unique concatenation into words of positive length without internal visits to p. Let W be their graded space, with word length n in degree n. Then E=T(W). The differential on W has a linear part whenever a split inserts an unmarked vertex, and a quadratic part whenever it inserts p. Consequently E=ΩK for the coaugmented dg coalgebra K=k⊕W[1], where C[a]^i=C^{i+a} and a length-n word occupies cohomological degree n−1 in K. The linear part of d defines d_K, the quadratic part gives the reduced coproduct with the usual suspension signs. The coalgebra is conilpotent. In the length-n term, iterated splitting of any one original radical letter stops before a product of the Loewy length, since J is nilpotent. Thus no term survives after sufficiently many total splittings of the n original letters. The unit K→BΩK is a quasi-isomorphism by the bar–cobar equivalence for conilpotent coalgebras.

The degreewise dual of the reduced underlying complex of K has pJp in degree zero. In degree j≥1 its group is

    X ⊗_{eIe} (eJe)^{⊗(j−1)} ⊗_{eIe} Y.

The differential multiplies adjacent terms across an unmarked vertex, including X⊗Y→pJp in degree one. Since eJe=rad D and eIe is a product of copies of k, this is the normalized two-sided bar resolution of Tor^D(X,Y) above degree one. Hence for j≥2

    dim H^j(B REnd_A(S)) = dim Tor_{j−1}^D(X,Y).

In degree one the dual homology is ker(X⊗_D Y→pJp). In degree zero the reduced quotient is pJp/(pAeAp). These statements also follow from the bar model of the derived quotient at e.

For r equal even-degree letters d, L=Lie(x_1,…,x_r) has ℓ_m(r) basis elements of degree dm. The classical Witt formula is

    ℓ_m(r)=(1/m) Σ_{a|m} μ(a) r^{m/a}.

It follows directly by taking the formal logarithm of the PBW series identity (1−ru)^{-1}=∏_{m≥1}(1−u^m)^{−ℓ_m}. Hence H^*(ΩB) is polynomial with precisely those multiplicities. Its graded Koszul resolution gives H^*(B H^*(ΩB)) the exterior coalgebra on generators of total cohomological degree dm−1; filtered union over finite polynomial subalgebras justifies the infinitely many generators. By formality it follows that

    P(t)=Σ_j dim H^j(B REnd_A(S))t^j=∏_{m≥1}(1+t^{dm−1})^{ℓ_m(r)}.

Take r=d=2 and R=1/√2. Witt's formula gives ℓ_m=2^m/m+O(2^{m/2}). For real t near R from below the logarithm expands as

    log P(t)=−t^{-1}log(1−2t²)+h(t),

where h is analytic in a neighborhood of R. Indeed the error in ℓ_m gives an absolutely convergent series in that neighborhood, and the quadratic and higher terms of log(1+t^{2m−1}) converge there absolutely and locally uniformly (2R⁴=1/2). The finite low-m logarithms have analytic branches near positive R. Since (t^{-1}−R^{-1})log(1−2t²) tends to zero, P(t)∼c(R−t)^{−√2} with c>0. If a nonzero polynomial relation Σ_j a_j(t)P(t)^j=0 held, the leading real exponents ord_R(a_j)−j√2 would be pairwise distinct. Their smallest could not cancel. Thus P is transcendental. Subtracting its first two coefficients, shifting by one power of t and changing the constant term preserves transcendence, which proves the asserted Tor obstruction. The same argument works for r≥2, even d≥2 with r^{1/d} irrational.

In particular A cannot be a finite-dimensional monomial algebra. Its complementary corner D is monomial on the nonzero paths between unmarked vertices having no intermediate unmarked vertex. There are finitely many because A is finite dimensional, and concatenations are killed by monomial relations. The right module X splits as a direct sum of modules uD on its minimal surviving initial segments from p to the first unmarked vertex. The kernel of the projective cover of any such uD or of a nonzero path ideal vD in D is a direct sum of path ideals, one for every minimal annihilating path; their path bases are disjoint. A finite-dimensional monomial D has only finitely many nonzero paths. Thus the syzygies of X are sums of finitely many fixed modules. Their multiplicity vectors satisfy a constant integer matrix recurrence, and Tor_n^D(X,Y) has rational Hilbert series. This contradicts the preceding transcendence. The same contradiction excludes every case in which either endpoint has finite syzygy type over D, including every representation-finite A: each indecomposable D-module is a summand of eN for some indecomposable A-module N, by inducing up and restricting back and then applying Krull–Schmidt.

The proof only requires a simple mark after passage to a basic algebra over a splitting field. An arbitrary one-dimensional simple mark over a characteristic-zero field can be base changed to its algebraic closure and reduced to the split basic case; all cochain and Tor dimensions and formality survive that extension. The corner in the statement must then be taken in the split basic algebra: complementary matrix-block multiplicities in a nonbasic presentation should not be treated as additional marked simples. An arbitrary nonsimple brick is outside this corner calculation.

## References to the input theorems

- R. Bott and H. Samelson, On the Pontryagin product in spaces of paths, Commentarii Mathematici Helvetici 27 (1953), 320–337, DOI 10.1007/BF02564566. For the suspension Hopf statement with the diagonal on the generators and the special free-Lie assertion, see G. Avramidi, Rational manifold models for duality groups, arXiv:1506.06293v4, Theorem 31 and the immediately following remark, source rational_models_for_duality_groups_11-4-16.tex lines 864–877. https://arxiv.org/abs/1506.06293v4
- Y. Félix and S. Halperin, Rational homotopy theory via Sullivan models: a survey, arXiv:1708.05245v1, §2 and §16, source arxiv-source.tex lines 220–225 and 1040–1056, for the associative cochain comparison and zero-differential model. https://arxiv.org/abs/1708.05245v1
- J.-L. Loday and B. Vallette, Algebraic Operads, Grundlehren der mathematischen Wissenschaften 346, Springer, 2012. Corollary 2.3.2, p. 49, gives the bar–cobar unit equivalence for conilpotent dg coalgebras. DOI 10.1007/978-3-642-30362-3. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/loday-vallette.pdf
- M. Booth, Noncommutative deformation theory, the derived quotient, and DG singularity categories, arXiv:1810.10060v3, §4, source dqdefm.tex lines 799–818 for the exact triangle and the Tor computation, 960–975 for the connection with the framed deformation algebra of a simple. https://arxiv.org/abs/1810.10060v3
- The ordinary fully faithful embedding uses the repository scalar-shortening note [on modules in the heart](2026-12-05-030726-ordinary-arc-witnesses-from-connective-dg-algebras.md#a-module-in-the-heart-survives-the-change-of-generator). The general finite tower, the dg endomorphisms in finite continuous modules and the scope of its map realizations are expanded in [the construction for all based loop spaces](2026-12-06-114230-ordinary-yoneda-algebras-for-the-rational-cohomology-of-loop-spaces.md).
