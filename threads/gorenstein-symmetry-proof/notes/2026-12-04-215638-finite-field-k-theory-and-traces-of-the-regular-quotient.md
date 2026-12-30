# Finite-field K-theory and Frobenius traces of the regular quotient

Date: 2026-12-04T21:56:38+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let A be a split basic finite-dimensional algebra over k=F_q of characteristic p. Suppose n=pd(DA_A)<∞, with no upper bound on n. Let Q be the idempotent completion of per(A)/thick(DA), with its canonical k-linear enhancement. Let G have j-th column equal to the class of the j-th primitive right injective in the basis of the r right projectives. Write K for nonconnective algebraic K-theory and E=K(k).

As E-module spectra there is a decomposition, not claimed canonical,

    K(Q) ≃ cofib(G:E^r→E^r) ⊕ N_Q,

where N_Q is 1-connective and all its homotopy groups are p-primary torsion. In particular after inverting p the entire spectrum is the displayed matrix cofiber. If d₁,…,d_t are the nonzero Smith diagonal entries of G, this is the direct sum of the summands E[1/p]/d_i and of r−t copies of E[1/p]⊕ΣE[1/p]. Finite-field groups of order q^j−1 therefore detect only the matrix G in this full localization, at every finite n.

There is also an integral calculation of all E-linear maps to the K-theory of k:

    0 → coker(Gᵗ:(k^×)^r→(k^×)^r)
      → [K(Q),E]_E
      → ker(Gᵗ:ℤ^r→ℤ^r) → 0 .

The last arrow restricts a map to the classes of the vertex projectives. For a k-linear exact functor Q→per(k) this vector consists of the ordinary Euler characteristics of their images. Thus every such map with zero vector has exponent dividing q−1 in the homotopy category of E-modules. Over F₂ its K-theory map is null. The same calculation with target K(k′) for a finite field extension k′ replaces k^× by (k′)^×, using dimensions relative to k′.

## Reduction modulo the radical

Let J=rad A. The maps k^r→A→A/J=k^r given by vertex scalars and reduction have identity composite. On perfect modules both maps are represented by extension of scalars. The first sends the j-th vertex simple to the j-th projective. On K-theory write K(A)≃E^r⊕N using this section, with N the fibre of reduction.

After inverting p the reduction is an equivalence. Here is an argument specific to finite rings. At each size m, the map GL_m(A)→GL_m(A/J) is onto with kernel 1+M_m(J), a finite p-group as is seen by its finite underlying order or by its radical-power filtration. The group homology extension spectral sequence gives a homology isomorphism over ℤ[1/p]. Group homology commutes with the union over m and the plus construction preserves ordinary homology. Thus the two connected K-theory spaces BGL^+ have the same ℤ[1/p]-homology under reduction. These are simple spaces (infinite loop spaces). The localized Whitehead theorem yields the corresponding isomorphisms on positive homotopy groups after inverting p. On K₀ the map is an isomorphism by lifting projectives over the nilpotent radical. Negative K-groups of an Artinian algebra vanish: negative ring K-groups are nil-invariant, and the semisimple quotient is regular. It follows that N is 1-connective and all its homotopy groups vanish after inverting p.

For clarity, the mapping vanishing needed integrally is

    [Σ^j N,E]_E=0    for every j≥0.

By Quillen's finite-field calculation, K_(2m)(k)=0 and K_(2m−1)(k)=ℤ/(q^m−1) for m≥1. Hence multiplication by p is an equivalence on the positive Postnikov truncation τ≥1 E. There are no E-module maps from N[1/p]=0 to that p-inverted truncation. There are also no maps from the 1-connective E-module Σ^j N to τ≤0 E=Hℤ, by the standard t-structure on modules over a connective ring spectrum. This proves the vanishing. The same proof works for target K(k′). Conversely [E,N]_E=π₀N=0.

## The Nakayama map and its cofiber

The functor ν=−⊗ᴸ_A DA is an exact k-linear fully faithful embedding per(A)→per(A) with essential image thick(DA). Thus nonconnective K-theory identifies K(Q) with the cofiber of K(ν) on K(A). These maps are E-linear by the multiplicative structure of K-theory on k-linear stable categories.

Under K(A)≃E^r⊕N the two off-diagonal components of K(ν) are null by the preceding mapping groups. The component on E^r is exactly G since endomorphisms of the free E-module E^r in degree zero are the integral matrices, and the classes of the images of the projectives are the defining columns of G. Taking the cofiber yields the decomposition above with N_Q the cofiber of an endomorphism of N. This spectrum remains 1-connective and p-primary, so maps N_Q→K(k′) vanish for the same reason. Applying [−,K(k′)]_E to the cofiber sequence for G now gives the asserted short exact sequence from π₁K(k′)=(k′)^× and π₀K(k′)=ℤ.

This is an invariant of the entire canonical compact quotient. A possible p-primary radical summand has not been determined. Vanishing of a K-theory map, even of the whole away-from-p spectrum, gives no conservativity result for the category.

## Sources for the general inputs

* Blumberg, Gepner and Tabuada, *A universal characterization of higher algebraic K-theory*, version 4, source lines 398–427 on Verdier localization up to idempotent completion and the nonconnective K-theory cofiber. [Versioned source](https://arxiv.org/abs/1001.2282v4)
* Blumberg, Gepner and Tabuada, *Uniqueness of the multiplicative cyclotomic trace*, version 3, source lines 445–454 and 475–488 on the multiplicative structure for the nonconnective functor. [Versioned source](https://arxiv.org/abs/1103.3923v3)
* Quillen, *On the cohomology and K-theory of the general linear groups over a finite field*, Theorem 7 and its corollary. The corollary also gives the action of p-Frobenius on K_(2m−1) as multiplication by p^m. [Primary paper](https://doi.org/10.2307/1970825)

## Frobenius on the commutator quotient

Use the split basic algebra A over k=F_q, the full compact quotient Q, and its integer matrix G from the K-theory calculation above. Write H=HH₀(A/k)=A/[A,A], where brackets denote the linear commutator space. On H the map

    Φ_q([a])=[a^q]

is k-linear. The induced Nakayama map ν_* on HH₀ commutes with Φ_q. Consequently there is a unique operation Φ on HH₀(Q/k) compatible with Φ_q under the canonical quotient map. Its stable image is

    im Φ^m ≅ coker(G:k^r→k^r)     once q^m≥ the Loewy length of A.

On this space Φ is the identity. Its action on the complementary part is nilpotent. In particular Φ-invariant k-linear traces on HH₀(Q) correspond exactly to the vectors of ker(Gᵗ:k^r→k^r).

The operation with exponent p instead of q is Frobenius-semilinear and acts on the displayed stable vertex space by p-th powers of the coefficients. Traces commuting with this p-Frobenius and the ordinary p-Frobenius on k correspond exactly to the vectors of ker(Gᵗ:𝔽_p^r→𝔽_p^r). Such a vector is realized on A by the ordinary trace of a finite semisimple left module: choose the multiplicity of each vertex simple to be an integer in [0,p−1] representing the coordinate.

## Compatibility of the trace with Frobenius

Cyclic rotations of a word have equal class modulo commutators. In the expansion of (a+b)^p mixed words form orbits of length p, showing additivity of [x]↦[x^p]. For a commutator ab−ba the result vanishes because (ab)^p and (ba)^p are cyclic rotations. This proves descent and p-semilinearity. Iteration gives Φ_q.

For an endomorphism f of a finite projective write HS(f) for its Hattori–Stallings trace. On a free module, group the terms of the ordinary matrix trace of f^p modulo commutators by cyclic rotation of the p matrix indices. Only constant index tuples remain. Therefore HS(f^p)=Φ_p(HS(f)). A projective summand may be embedded in a finite free module and its map extended by zero, giving the same identity.

For a∈A the endomorphism of the regular right projective given by left multiplication has trace [a]. Under ν it becomes the left action on DA. Lift the latter to a chain self-map f of a bounded finite projective resolution of DA. The induced Hochschild class is Σ_j(−1)^j HS(f_j), the supertrace of the endomorphism on the finite complex. This formula follows by the usual graded matrix trace for finite complexes of projectives under Hochschild Morita invariance; boundaries have zero supertrace and the trace of an endomorphism is additive along the degree filtration. Lifting the action of a^p by f^p and using the termwise formula proves ν_*Φ_p=Φ_pν_*.

The vertex idempotents split H as their r-dimensional span and the kernel of H→HH₀(A/rad A)=k^r. The latter kernel is represented by radical elements and is killed by Φ_q^m once q^m≥ the Loewy length. The vertex span is pointwise fixed by Φ_q. Both summands are preserved by the commuting ν_* and the matrix on vertex classes is G reduced modulo p: the image of an identity endomorphism of a vertex projective is the identity on its injective resolution in projectives, whose supertrace is the alternating sum defining the column of G. Hochschild localization gives the exact segment HH₀(A)→HH₀(A)→HH₀(Q)→HH_−₁(A)=0. Its first map is ν_*, since the fully faithful Serre image equals thick(DA). Passing to the resulting cokernel proves every assertion about the stable image, q-invariance and p-equivariance. Hochschild localization is used with the ordinary k-algebra A in homological grading. [Keller, *Invariance and localization for cyclic homology of DG algebras*](https://doi.org/10.1016/S0022-4049(96)00085-0)

## The trace furnished by a rank witness

Assume A→U is an ordinary unital representation into an algebra with normalized faithful matrix rank, and the actual projective resolutions of all right injectives become contractible over U. This is available for every excess-one failure by the rank-witness theorem. Put d_i=rk(e_i). Taking the alternating rank in each contractible row gives Gᵗd=0, with d_i≥0 and Σd_i=1. The rational polyhedral slice with these equalities has a nonnegative rational point on the same support: alternatively use density of the rational kernel after setting its zero coordinates to zero. Clear denominators and divide by the common divisor to obtain a primitive nonzero vector v∈ℤ^r_{≥0} in the same kernel.

For the finite semisimple left A-module with vertex multiplicities v_i, the ordinary matrix trace descends along HH₀(A)→HH₀(Q) by the preceding theorem. It is nonzero, since at least one v_i is nonzero modulo p by primitivity, and it commutes with the p-Frobenius. Thus an ordinary normalized rank on the full localization really does yield a finite semisimple scalar trace at the level of the Hochschild commutator quotient. This constructs neither a finite exact module over Q nor an exact functor Q→per(k). The trace tests alternating ranks and the radical contributes no Frobenius-stable conditions. The distinction persists even when every defining equation in a finite matrix problem is retained, as the [bounded-defect ordinary comparison](2026-12-04-215638-partial-injective-tests-without-finite-matrix-representations.md) shows.
