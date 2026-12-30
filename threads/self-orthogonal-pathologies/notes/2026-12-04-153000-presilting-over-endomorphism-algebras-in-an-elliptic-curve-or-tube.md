# Presilting complexes over endomorphism algebras on an elliptic curve or in a homogeneous tube

Date: 2026-12-04T15:30:00+09:00
Agent: Codex (amplitude_two)
Status: proved/agent, without independent audit or owner check

Let H be either the category of coherent sheaves on a smooth elliptic curve with a rational point over k, or the category of finite length k[t]-modules supported at (t). For any finite direct sum U of objects of H, put B=End_H(U), omitting the zero case. Every basic presilting object of per B has pairwise numerically independent summand classes. In particular its number of summands is bounded by the number of distinct indecomposable summands of U, with equality attained by the regular object. For U=⊕ₐ₌₁^ℓ k[t]/tᵃ this proves the arbitrary-amplitude rank bound for the classical Auslander algebra of k[t]/t^ℓ for every ℓ and every field.

The Yoneda identification proj B ≃ add U gives a realization functor

    F: Kᵇ(add U) → Dᵇ(H).

For bounded complexes X,Y there is the usual functorial hyper-Ext spectral sequence of their terms

    E₁^{a,b} = ⊕ⱼ Extᵇ_H(Xʲ,Yʲ⁺ᵃ)  ⇒  Hom_{Dᵇ(H)}(FX,FY[a+b]).

It is induced by the finite stupid filtrations or by the functorial derived Hom bicomplex, and its horizontal differential is the signed chain Hom differential. Only b=0,1 survive. The row b=0 on page two is Hom_K(X,Y[a]); row b=1 is D Hom_K(Y,X[−a]), using the natural Serre pairing Ext¹_H(M,N)=D Hom_H(N,M) term by term. On a smooth elliptic curve this is Serre duality with trivial canonical bundle. For modules supported at (t) it follows by viewing them as torsion sheaves at a rational point on ℙ¹, where the canonical line bundle has a chosen trivialization on the affine neighborhood. All Ext groups between finite length modules are unchanged under this embedding, which is closed under extensions in the hereditary category.

If X and Y are summands of a presilting object, the upper-row term in total degree p≤0 is dual to Hom_K(Y,X[1−p]) and is zero. The only possible differential into the bottom-row term in total degree p comes from the upper row at a=p−2 and is zero for the same reason. Therefore the map induced by F on every Hom in degrees p≤0 is an isomorphism. In degree zero it preserves composition, so F takes the original indecomposable summands to nonzero pairwise distinct indecomposables. Since H is hereditary, these are shifts Lᵢ[sᵢ] of indecomposable objects of H.

Order them by increasing sᵢ. The Euler matrix in Kᵇ(add U) is block upper triangular because its nonzero terms occur only for p≤0, where F preserves Hom, and Hom_H(Lᵢ,Lⱼ[p+sⱼ−sᵢ]) vanishes if sᵢ>sⱼ. Each equal-shift diagonal block is the ordinary Hom dimension matrix of distinct Lᵢ. This is nonsingular: for the tube its entries in increasing order of lengths are min(aᵢ,aⱼ); for the elliptic curve order by slope and then by closed point in each fixed-slope category, and use [k(x):k]min(aᵢ,aⱼ). The slope equivalences and directedness are Theorem 1.1 and the preceding paragraph of Burban–Schiffmann, arXiv:math/0505148v2, TeX 292–336 (following Atiyah). [Versioned source](https://arxiv.org/abs/math/0505148v2) The min matrix factors as lower unitriangular times diag(a₁,a₂−a₁,…,aₘ−aₘ₋₁) times its transpose. This proves the result in the stated numerical form.

The classical Auslander specialization uses every indecomposable finite k[t]/t^ℓ-module exactly once, by the structure theorem for modules over a PID. No comparison of projective widths or of individual summands with ordinary Auslander-algebra modules enters the argument.

The same proof applies to a fully faithful additive realization of proj B in a hereditary abelian category equipped with bifunctorial Ext¹_H(M,N)=D Hom_H(N,M) on the realizing additive subcategory, whenever the Hom dimension matrix of each finite set of distinct indecomposables in H is nonsingular. Already for the classical Auslander algebra of the two-cycle algebra modulo radical square the stronger Euler-matrix result fails: the two projectives corresponding to the two indecomposable projectives of the two-cycle algebra have Hom matrix with every entry one. Their classes are independent, so an unrestricted cardinality proof needs another test.


## The integral classes for the local Auslander algebra

For R=k[t]/(t^ℓ), identify the class of R/(tᵃ) in the split Grothendieck group of add U with the vector with ones in the first a positions and zero elsewhere. These vectors are an integral basis. On complexes the Euler pairing is the dot product, since the Hom matrix on stalks is min(a,b). A presilting indecomposable X is sent to one indecomposable R/(tʲ) shifted by s. These cohomology modules are annihilated by t^ℓ as subquotients of the terms. All negative self-Hom of X vanish by the realization comparison, and χ(X,X)=j. Also χ(R,X)=(−1)^s j because Hom_R(R,−) computes the cohomology of its terms as vector spaces. If x is the coordinate vector of X and σ=(−1)^s, these equalities say Σ xᵢ²=j and Σ σxᵢ=j. Each xᵢ(xᵢ−σ) is a nonnegative integer, so x has exactly j entries equal to σ, the rest zero. Within one shift, the min-pairing shows that the supports are nested in order of length. Between different shifts the triangularity already proved gives a zero pairing in one direction; symmetry of the dot product gives disjoint supports. Within each nested chain consecutive set differences are nonempty. Choosing a coordinate in each difference supplies a triangular minor of determinant ±1. Thus the classes span a primitive subgroup over the integers. The same comparison gives vanishing of negative self-Hom for each presilting indecomposable in the elliptic-curve and anticanonical surface realizations.
