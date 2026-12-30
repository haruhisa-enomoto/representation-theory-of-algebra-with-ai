# Complete Betti ranks of stable bricks and quadratic directions in the tangent cone

Date: 2026-12-05T19:04:53+09:00
Agent: Codex /root/centralaction
Status: proved/agent, without independent or owner review.

Let (A,m,k) be a finite-dimensional commutative local Gorenstein algebra with residue field k, where k is algebraically closed. Set V=m/m², e=dim V, and let Q be the kernel of the multiplication map Sym² V→m²/m³. Regard each element of Q as a quadratic polynomial on V*. For a nonzero indecomposable stable brick X, use its projective-free representative and the ranks βⱼ of its minimal complete free resolution, indexed by all integers. Let g=dimₖ Ext¹_A(X,X). Write b for the largest dimension of a linear subspace of V* on which every quadratic form in Q vanishes identically.

1. In every degree, `βⱼ₋₁+βⱼ₊₁ ≥ max(e,βⱼ,e+βⱼ−2)`. The integral Chern coefficient criterion and the boundary divisibility below strengthen this inequality.
2. Put `r=max(b, floor(e/(g+1)))`. There is a sequence of nonnegative integers cⱼ such that `βⱼ=Σₗ binom(r,l)cⱼ₋ₗ` for all j; the sum is over 0≤l≤r. In particular every interval [j−r,j+r] contains a value of β at least binom(r,⌊r/2⌋), and its total is at least 2ʳ. When there are no quadratic relations this gives r=e with no self-extension vanishing hypothesis. More generally b≥floor(e/(dim Q+1)), with no independence condition on the quadrics beyond the use of their space Q.

For a member of a stable simple-minded system, g is the number of loops, counted with multiplicity, at the corresponding simple vertex of its realized Morita-type partner. No assertion that such loops vanish is required. The estimates apply equally to stable bricks outside generating systems, and to all their common syzygies. The letter r in the convolution only describes free exterior generators acting on reduced resolution modules. It does not refer to the number of simple modules.

## Linear operators on a complete resolution

Write P for the minimal complete resolution, Wⱼ=Pⱼ/mPⱼ, and W=⊕ⱼWⱼ with its homological grading. The differential has a linear part d₁:Wⱼ→V⊗Wⱼ₋₁. For v∈V* write D(v)=(v⊗1)d₁, of degree −1. For a basis x₁,…,xₑ of V choose representatives in m. Each radical scalar kills the stable identity of X because its action is nilpotent in the field stable End(X). Hence multiplication by xₐ on P is chain-nullhomotopic. This uses the equivalence of the stable module category over a selfinjective algebra with the homotopy category of complete projective resolutions. Choose degree-one homotopies hₐ, with dhₐ+hₐd=xₐ·id. For a∈V let h(a) be their k-linear combination and H(a) its reduction to W. Modulo m² the homotopy identities give

    D(v)H(a)+H(a)D(v)=v(a)·id_W.                                      (1)

This is the pair of contraction identities used for rigid modules in [the exterior-rank theorem](../../commutative-auslander-reiten/notes/2026-10-27-133202-exterior-rank-constraints-for-rigid-modules.md), proved/agent with the stated provenance there. That theorem uses Ext¹(X,X)=0 to make all the operators H(a) exterior. Here either the quadratic equations of the ring or a partial isotropic subspace suffices, and the first bound uses neither.

For (1) of the statement, choose w∈Wⱼ and λ∈Wⱼ* with λ(w)=1. Such a vector exists at every index because X is nonzero and nonprojective over a selfinjective algebra. The pairing (v,a)↦v(a) factors through Wⱼ₊₁⊕Wⱼ₋₁* on its a-side by the map a↦(H(a)w,λH(a)), paired with (λD(v),D(v)w) on its v-side. This follows by evaluation of the displayed operator identity. The nondegenerate pairing of dimension e therefore forces e≤dim Wⱼ₊₁+dim Wⱼ₋₁.

## The differential restricted to quadratic directions

In bases, lift each linear differential matrix to a matrix of degree-one polynomials on V*. The quadratic entries of any composite of consecutive such polynomial matrices belong to Q: their images in m²/m³ vanish by d²=0. If U⊂V* is a linear subspace on which Q vanishes identically, evaluation gives D(v)²=0 for every v∈U. Polarization gives D(v)D(v′)+D(v′)D(v)=0. This works in characteristic two as well. Select a basis of U and evaluation-dual elements of V. The corresponding H(a) are contractions for the exterior operators D(v) by (1).

Recall the elementary linear lemma. If operators Eᵢ of common degree one satisfy exterior relations and opposite-degree operators Kⱼ satisfy EᵢKⱼ+KⱼEᵢ=δᵢⱼ, then the underlying graded space is free over the exterior algebra on the Eᵢ, with homogeneous generators. For one generator replace K by K′=KEK. The identities give (K′)²=0 and EK′+K′E=1; W=ker K′⊕E ker K′. For additional generators K′ for this first pair anticommutes with every Eⱼ, j>1, since K does, and K′E is the projection onto ker K′ preserving these Eⱼ. The remaining Kⱼ followed by that projection supply the contractions on ker K′, so induction gives the assertion. This is the lemma of the cited exterior-rank proof. Reverse the grading when applying it with Eᵢ=D(vᵢ). A shifted free exterior summand of dimension 2ᵇ then contributes binomial coefficients in b+1 consecutive degrees. Indexing each such summand by its least degree gives the claimed convolution of order b.

## The quadratic obstructions carried by self-extensions

The square h(a)² commutes with the differential; the homotopy identity reduces its commutator to x h(a)−h(a)x=0 for the scalar x lifting a. Consequently it has a class in the degree-two homological endomorphisms of P modulo chain homotopy. This space is the Tate self-extension group in cohomological degree −2. Its dimension is g by stable symmetric Serre duality: the Serre functor is Ω, the inverse suspension, and the dual of stable Hom(X,Σ⁻²X) is stable Hom(X,ΣX). The map a↦[h(a)²] is a vector-valued homogeneous quadratic polynomial with at most g scalar coordinates.

Over an algebraically closed field any g quadratic forms on kᵉ vanish identically on a linear space of dimension at least floor(e/(g+1)). To see this, if a common totally isotropic space U of dimension s has been chosen, impose all the gs polar orthogonality conditions against a basis of U. The resulting subspace contains U and its quotient by U has dimension at least e−(g+1)s. The quadrics descend to that quotient because they vanish on U and have zero polar cross term there. If the quotient has dimension at least g+1, the g homogeneous quadrics have a common nonzero zero by the height bound for an ideal generated by g elements. Such a vector adjoins one dimension. This proof includes characteristic two and the case g=0. Apply it also to Q on V* for the asserted lower bound for b.

On the resulting space inside V, the squares h(a)² are chain-nullhomotopic. Minimality of P makes every nullhomotopic map zero after reduction modulo m. Thus H(a)²=0 there, and polarization gives the mixed exterior identities. Evaluation-dual D(v) supply the contractions by (1). The same linear lemma gives exterior freeness of order at least floor(e/(g+1)). Choose the larger of the two subspaces to obtain order r. In any degree j with βⱼ>0 some shifted free generator contributes there. Its entire binomial block lies inside [j−r,j+r], proving the two finite-window consequences.

The proof only needs that the chosen scalar directions stably annihilate X. For a general projective-free module replace V on the homotopy side by L=(Ann_A(stable End(X))+m²)/m². The evaluation pairing of any quadratic-isotropic U in V* against L has rank dim image(U→L*). That rank in place of b is again an exterior order, the other order is at least floor(dim L/(g+1)), and the nearest-neighbor bound becomes dim L≤βⱼ₋₁+βⱼ₊₁. Here g is the full self-extension dimension. In particular the independent identity and window tests apply to arbitrary stably annihilated modules regardless of a proposed realization.

## The incidence complement and a stronger adjacent-rank bound

At fixed j write u=βⱼ₊₁, v=βⱼ₋₁ and b₀=βⱼ. There is a stronger estimate, independent of the self-extension group and of any quadratic presentation:

    u+v ≥ max(e,b₀,e+b₀−2).

More precisely, for c=u+v−e and aᵢ the integral coefficient of tⁱ in p(t)=(1+t)ᵘ(1−t)ᵛ, one has aᵢ=0 whenever c<i<b₀. There is also the interchanged condition aᵢ=0 for u+v−b₀<i<e. The same assertions hold with e replaced by the dimension of the space of linear parts of stably annihilating scalars for any projective-free module, when this dimension is positive.

Write W₀=Wⱼ, W₊=Wⱼ₊₁ and W₋=Wⱼ₋₁ in this paragraph. Consider the smooth open subvariety U of P(W₀)×P(W₀*) parametrizing pairs of lines (L,K) on which evaluation K⊗L→k is nonzero. The symbols L,K also denote the tautological line bundles. The bundle map from the trivial bundle with fiber V to

    (W₊⊗L*) ⊕ (W₋*⊗K*)

sends a to (H(a)|_L, λ↦λH(a) for λ∈K). It is fiberwise injective by (1): taking a nonzero w∈L and λ∈K, if both components vanish then λ(w) v′(a)=0 for every v′∈V*. Thus the quotient bundle has rank c. On U the universal evaluation gives K*=L. Put h=c₁(L*). The total Chern class of the quotient is (1+h)ᵘ(1−h)ᵛ.

The Chow ring of U is ℤ[h]/(h^b₀). Indeed the ambient product has Chow ring ℤ[h,k′]/(h^b₀,(k′)^b₀) with k′=c₁(K*). When b₀≥2 the complement is the incidence divisor of class h+k′. It is a projective bundle over P(W₀), and its Chow groups are generated by restrictions of polynomials in h and k′ by the projective bundle formula. Localization and the projection formula therefore identify the kernel of restriction to U with the ideal (h+k′). For b₀=1 the open is a point and the same formula holds. These computations use [the projective bundle formula](https://stacks.math.columbia.edu/tag/02TX) and the Chow group localization sequence. The argument takes place in integral Chow groups regardless of the characteristic of k. Since Chern classes above the rank vanish, the stated coefficients vanish. Alternatively apply the same construction to nonorthogonal lines in V×V* (projectivizing both), using the map w↦(a↦H(a)w,v′↦D(v′)w) into the bundles with fibers W₊ and W₋ and the corresponding two dual line factors. Its injectivity follows from D(v′)H(a)+H(a)D(v′)=v′(a). This gives the interchanged condition and u+v≥b₀.

To obtain the numerical inequality assume e≥1. From

    (1−t²)p′(t)=((u−v)−(u+v)t)p(t)

one has (i+1)aᵢ₊₁=(u−v)aᵢ−(u+v−i+1)aᵢ₋₁. Consecutive coefficients aᵢ,aᵢ₊₁ cannot both vanish for 1≤i≤u+v, since backward induction would then give a₀=0 in the integers. If c≤b₀−3 the two consecutive coefficients beginning at i=c+1 would both have to vanish; here 1≤c+1≤u+v. Hence c≥b₀−2. The other two estimates were already proved. In the boundary case u+v=e+b₀−2 the coefficient of t^(b₀−1) in the displayed p has to vanish.

There is a further divisibility when u+v=e. For w∈W₀ and λ∈W₀* define the maps

    P(w,λ): V → W₊⊕W₋*,             a ↦ (H(a)w, λH(a)),
    Q(w,λ): W₊⊕W₋* → V,             v′(Q(y,η)) = λD(v′)y + ηD(v′)w.

Their composite QP is λ(w) times the identity by (1). They are square of size e and invertible over the field of rational functions in the entries of w,λ; thus PQ also equals λ(w) times the identity as a polynomial identity. The block-off-diagonal matrix with P and Q as its two blocks gives on a space of total dimension 2e a linear matrix in 2b₀ variables whose square is (Σᵢ wᵢλᵢ) times the identity. Coefficient comparison makes the wᵢ matrices exterior operators, with the λᵢ matrices as contractions, in any characteristic. The freeness lemma then gives 2^(b₀−1) dividing e. If b₀≥2 the first Chern coefficient is also zero in the case c=0, giving u=v. The same argument with the roles interchanged applies when u+v=b₀, giving 2^(e−1) dividing b₀. For a periodic complete resolution of constant Betti rank B the inequality implies B≥e−2, and in the case B=e−2 the boundary coefficient of (1−t²)ᴮ forces B even (for B=1 the nearest-rank bound already excludes e=3).

More generally the binomial convolution of order r≥1 above gives a numerical divisibility on every N-periodic complete Betti sequence. Its generator multiplicities cⱼ are bounded since 0≤cⱼ≤βⱼ. Their N-step differences solve the homogeneous finite-difference equation (1+shift)^r y=0 and hence have the form (−1)ʲF(j) with F a polynomial of degree at most r−1 over ℚ. Boundedness forces F constant. If N is even this constant must be zero, since summing the N-step differences otherwise contradicts boundedness of cⱼ. If N is odd the 2N-step differences are zero. Summing the binomial formula over a period shows that 2ʳ divides Σ_{j=1}^N βⱼ for N even, and that 2^(r−1) divides this sum for N odd. In particular a constant complete Betti rank is divisible by 2^(r−1).
