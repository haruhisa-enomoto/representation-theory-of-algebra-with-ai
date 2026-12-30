# Möbius inversion and the large-projective limit in the stable Hall algebra

Date: 2026-12-12T21:27:14+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Use a split basic weakly symmetric finite-dimensional algebra A without semisimple blocks over the finite field of order q. Let S₁,…,Sₙ be its simples, C its symmetric Cartan matrix and c(X) the composition column. Write [X,Y] for the ordinary Hom dimension and use a subscript st for the stable one. Let Ω be syzygy and Σ its inverse. All infinite sums below have real coefficients.

## The stable product and pairing

Use the normalization of the [stable Hall calculation](2026-12-05-173110-stable-hall-counts-and-projective-classes.md). Let w_X be the ordinary submodule-count basis, so that the coefficient at w_E in w_X w_Y counts submodules isomorphic to Y with quotient X. Put

    f(X) = q^{−[X,X]} |Aut(X)|,        v_X = q^{[X,X]/2} f(X) w_X.

For a tuple a of nonnegative integers let

    f(a) = ∏ᵢ ∏_{j=1}^{aᵢ} (1−q^{−j}),       F = ∏_{j≥1} (1−q^{−j}).

In particular F is strictly between zero and one. The value f(X) is the product over indecomposable types in X of the corresponding scalar factors, replacing q by the size of that type's endomorphism residue field. This follows by passing the endomorphism ring to its semisimple quotient. Thus f(X) on projective-free representatives is intrinsic to the stable category.

In the v-basis one projective factor multiplies by direct sum, since it is injective and the two ordinary Hom dimensions between it and the other factor agree. Specializing v_P to 1 for every projective gives the stable product on v_X for projective-free X. The displayed basis change is used *before* this specialization. For exact biadjoint stable equivalences of Morita type the stable product is preserved, by the Hall calculation just cited. Give its real span the pairing making its basis orthogonal with squared norms f(X), and let ε extract the coefficient of the zero object. Then

    ε(v_X v_Y) = f(X) · 1_{Y≅ΩX},        ⟨x,y⟩ = ε(x Ωy).

Indeed, any extension with projective middle and projective-free ends is a minimal cover sequence, so Y=ΩX. Its classes in Ext¹(X,Y) are exactly the stable isomorphisms ΩX→Y, by the stable connecting map. For Y=ΩX their number is q^{[X,X]_st}f(X). Put P=P(X). In the ordinary v-product each class has weight

    q^{([P,P]−[X,X]−[Y,Y])/2 − [X,Y]}.

The cover sequence gives [X,P]=[X,Y]+[X,X]−[X,X]_st and [P,Y]=[X,Y]+[Y,Y]−[Y,Y]_st. Indeed the image terms at the ends in the two Hom sequences are the maps through projectives, using both projectivity and injectivity. Now [P,P]=[X,P]+[Y,P] and [Y,P]=[P,Y]. This gives the stated coefficient. Syzygy acts on the product by an automorphism, for example by the usual bimodule syzygy equivalence. Equivalently one can apply the transformation of ordinary Hall products in the cited calculation to the syzygy kernel with its exact adjoint, which induces inverse syzygy stably and whose composite with the kernel is the identity plus external projectives.

For finite sums the pairing implies ε(xy)=ε(y Ω²x), and hence

    ⟨xy,z⟩ = ⟨y,z Ωx⟩.

In particular either factor of a product can be an arbitrary coefficient function if the other has finite support. Evaluation at a fixed basis vector uses only a finite sum, by rotating against that vector. We use no algebra structure on the whole Hilbert space or on all coefficient functions.

## The inverse and its norm

Write S(a)=⊕ Sᵢ^{aᵢ} and |a|=Σ aᵢ. The following two coefficient functions in the stable basis are inverses in both orders, with absolute convergence at each coefficient.

    Z_A = image of Σ_{ordinary M} w_M,
    W_A = Σ_{a≥0} (−q^{−1/2})^{|a|} v_{S(a)} / f(a).

For a projective-free X the coefficient of the first is

    Z_A(X) = q^{−[X,X]/2} / f(X) · Σ_{p≥0} q^{−c(X)ᵗp−pᵗC p/2} / f(p).

Indeed p gives the projective multiplicities, and the ordinary coefficient is evaluated on X⊕P(p). As C has nonnegative entries and diagonal at least two, these Gaussian sums converge.

In the ordinary submodule-count basis W_A lifts with coefficients ∏ᵢ(−1)^{aᵢ}q^{aᵢ(aᵢ−1)/2}. At a fixed middle term, multiplying Z_A by this ordinary lift sums these coefficients over the semisimple submodules, all in its socle. For a socle multiplicity r the factor is

    Σ_{a=0}^r {r choose a}_q (−1)^a q^{a(a−1)/2} = ∏_{j=0}^{r−1}(1−q^j).

Here the braces count a-dimensional subspaces of an r-dimensional vector space, and the identity follows by expanding the product, or by induction using the recurrence for the subspace numbers. Hence only the zero object survives. The reverse order uses the top. With absolute values the factor is ∏_{j=0}^{r−1}(1+q^j), bounded by a constant times q^{r(r−1)/2}. At X⊕P(p) each such r is pᵢ plus a fixed integer. The total absolute contribution is at most a constant depending on X times

    q^{−Σ pᵢ²/2 + O_X(Σ pᵢ)}.

This justifies specialization and both orders of multiplication.

For any two such simple families in one stable Hall algebra, the vectors have

    ||W_A||² = F^{−n},       ⟨W_A,W_B⟩ = F^{−|S_A ∩ S_B|}.

In fact the common basis elements correspond exactly to sums of the common simples by Krull–Schmidt. Each label contributes Σ_{a≥0} q^{−a}/f(a)=1/F by telescoping 1/f(a)−1/f(a−1). These vectors lie in the Hilbert completion even when the unweighted object mass diverges. The norm would give the count if equality of the two norms could be established independently. The inverse Z_A used here depends on the chosen presentation.

## A common coefficient function for nonsingular Cartans

Suppose C is nonsingular over the rationals. Put

    b(x,y)=xᵗ C⁻¹ y,        h(X,Y)=[X,Y]−b(c(X),c(Y)),
    Φ(X)=q^{−h(X,X)/2}/f(X).

This Φ is intrinsic by the [rational Hom formula](2026-12-05-144520-composition-vectors-and-ranks-of-maps-through-projectives.md). It satisfies

    (Φ v_U)(X) = q^{h(U,X)−h(U,U)/2} Φ(X),
    (v_U Φ)(X) = q^{h(X,U)−h(U,U)/2} Φ(X)

for all projective-free U,X. These are pointwise equations. No square summability is required of Φ.

For the proof, let G_d be the stable specialization of the finite sum of w_M over ordinary modules with c(M)=d, setting it to zero if d is outside the positive cone. For p=C⁻¹(d−c(X)) its coefficient at X is zero unless p is a nonnegative integral vector, in which case

    q^{b(d,d)/2} G_d(X) = Φ(X) / f(p).

Along d=d₀+C u with all uᵢ tending to infinity the scaled functions thus converge pointwise to F^{−n} Φ on the stable class of d₀ in ℤⁿ/Cℤⁿ and to zero elsewhere.

Count the maps U→M by their images R. For the diagonal operator D_U multiplying the X-coordinate by q^{h(U,X)}, this gives

    D_U G_d = q^{−b(c(U),d)} Σ_R |Surj(U,R)| G_{d−c(R)} w_R.

Here w_R denotes its specialization. The identity is just the ordinary count using [U,M]=h(U,X)+b(c(U),d) for M with stable representative X. After scaling by q^{b(d,d)/2}, the coefficient on each scaled G_{d−c(R)} is multiplied by

    q^{−b(c(U)−c(R),d)−b(c(R),c(R))/2}.

For every proper quotient of U this tends to zero, because c(U)−c(R) is nonnegative and nonzero. For R=U use |Aut U|w_U=q^{[U,U]/2}v_U. Multiplication by each fixed w_R commutes with pointwise limits by the finite coefficient property. Taking the limit, then summing over the finitely many stable classes, proves the first identity. Counting maps M→U by their images proves the second.

## The obstruction to comparing two inversions by exchanging sums

Define K(a)=∏ᵢ (−1)^{aᵢ} q^{−aᵢ(aᵢ+1)/2}/f(aᵢ). For every stable object X,

    Σ_{a≥0} K(a) q^{[S(a),X]_st} = Fⁿ · 1_{X=0}.

The same formula holds in the opposite Hom direction. Indeed the scalar power series Σ K(a)z^a equals ∏_{j≥1}(1−zq^{−j}), by the finite product formula followed by a limit. Every nonzero object is detected on each side by at least one simple, by ordinary socle and top and the vanishing of projective factorizations with that simple. In particular this identity depends only on two-sided detection.

Let T be another transported simple family, of size m, and let Hᵢⱼ=[Sᵢ,Tⱼ]_st. Summing

    K(a) K(b) q^{aᵗH b}

first in a gives Fⁿ, whereas summing first in b gives Fᵐ. Each inner series here is absolutely convergent. Joint absolute convergence holds exactly when H is a permutation matrix. Every row and column has a nonzero entry. If each has Euclidean norm at most one this forces a permutation matrix and the quadratic exponent is nonpositive before the linear decay. If a column h has squared norm greater than one, take b a growing multiple of the corresponding unit vector and a the same multiple of h. The summands grow quadratically in the exponent. The row argument is identical. For example the exterior algebra on three generators over a finite field of odd characteristic is symmetric, with a sole simple k. Take T=Ωk and the Hom direction from T to k. Its stable dimension is three since the top of the radical has dimension three. Thus even a syzygy self-equivalence need not admit this exchange of sums.

One refinement uses the ranks on arbitrary objects Z. For a stable map g:S(a)→T(b), let r_Z(g) be the rank of precomposition from stable Hom(T(b),Z) to stable Hom(S(a),Z). By stable Serre duality it is also the rank of postcomposition with g from stable Hom(Serre⁻¹ Z,S(a)) to stable Hom(Serre⁻¹ Z,T(b)). Replace q^{aᵗH b} in the display by

    Σ_{g:S(a)→T(b)} q^{−r_Z(g)}

using stable maps. For fixed b the sum in a with weight K(a) becomes Fⁿ times the probability that a uniform stable map T(b)→Z is monic in the A-model. Indeed the inner weight is the probability that this map kills g. The surviving choices for g have dimension linear in a, with coefficients the kernel dimensions on stable Hom from the Sᵢ. The scalar product formula detects whether all kernels vanish. That is precisely injectivity on the A-socle, equivalent to being monic. The ordinary representative does not matter since the endpoints are projective-free. In the other order the corresponding expression is Fᵐ times the probability that a uniform stable map Serre⁻¹ Z→S(a) is epic in the T-model, by the top test. These outer probability sums have finite support for fixed Z by ordinary dimensions. A fixed Z cannot repair joint absolute convergence, since r_Z(g) is bounded linearly in |a|+|b|.

## Canonical implications

The stable Hall product has a presentation-dependent inverse pair with one member of finite squared norm F raised to minus the simple count. There is also a common large-projective limit after scaling by Fⁿ in the nonsingular case. The missing comparison is an invariant normalization of that limit, or equivalently the equality of the two norms. The iterated sums alone give no such normalization.
