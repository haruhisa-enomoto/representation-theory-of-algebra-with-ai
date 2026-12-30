# Finite automata and generating series for indecomposable presilting classes

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Fix a finite-dimensional algebra over an algebraically closed field. Work in one closed projective sign orthant, identifying its lattice with ℕⁿ by changing the indicated signs. Let S be any infinite subset of the g-vectors of indecomposable two-term presilting complexes in this orthant. Its characteristic series is F_S(X)=Σ_{a∈S} X^a, with coefficients zero and one. The coefficient field of this formal series is independent of the ground field of the algebra.

**Theorem.** If a finite automaton recognizes S from synchronized base-b digits for any integer b≥2, an accepting loop gives an explicit missing integral weight. In particular, if A is E-finite, every such infinite S has a generating series transcendental over 𝔽_p(X₁,…,Xₙ) for every prime p, and its series over ℚ is not D-finite. Here D-finiteness means finite dimension over ℚ(X₁,…,Xₙ) of the span of all mixed partial derivatives.

## Extracting an integral weight

Use canonical most-significant-first digit columns, padding shorter coordinates on the left to the common length and excluding an all-zero first column. Either reading order yields the same class of regular languages by reversal. The accepted words have unbounded length. A repeated state on an accepting path in this language gives words u,v,w with v nonempty, such that u vʲ w is accepted for every j≥1. For any such word z, let [z] be its vector of integer values, evaluated coordinatewise. Set l=|v|, t=|w|. The represented vector is
```
a_j = b^{jl+t}[u] + b^t ((b^{jl}−1)/(b^l−1))[v] + [w].
```
The nonzero integral vector h=(b^l−1)[u]+[v] is its limiting direction. Indeed the canonical first column makes h nonzero, and the formula is a positive scalar multiple of h plus a fixed vector. The g-vectors are unbounded and distinct. An indecomposable two-term presilting class is primitive, since it extends to a silting basis. The corresponding rays are therefore distinct. Reinsert the signs of the orthant into h. A limit of distinct indecomposable rays lies outside the fan: at any nonzero point in the relative interior of a presilting cone, Asai's open torsion neighborhood contains at most one indecomposable ray. This is the [existing torsion-neighborhood argument](2026-11-18-142833-missing-null-root-directions-and-posets-at-branching-vertices.md). Thus h is missing. An infinite semilinear family is another immediate sufficient input, since an infinite linear component contains an ordinary arithmetic progression with nonzero period.

## Formal series

If the reduction of F_S modulo a prime p were algebraic, the zero-coefficient theorem of Adamczewski and Bell makes its zero set p-automatic. Its complement S is p-automatic too. For coefficients in 𝔽_p this is also the multidimensional Christol–Salon theorem. The preceding construction gives the missing weight. If F_S were D-finite over ℚ, the theorem of Bell and Chen for series with a finite coefficient set would make it rational over ℚ. Clear denominators in a rational expression, say QF_S=P with integral polynomials and Q nonzero. At any prime for which Q remains nonzero this identity makes the characteristic series rational, in particular algebraic, after reduction. This again gives a missing weight. See [Adamczewski and Bell, Theorem 1.4](https://arxiv.org/abs/1205.4091v1) and [Bell and Chen, Theorem 1.3](https://arxiv.org/abs/1606.04986v1).

The criterion concerns an infinite subset in its multivariate projective coordinates. Information about the number of classes at each total size does not encode their directions. There is also no universal automatic-subset assertion for brick-infinite algebras: for the three-arrow Kronecker algebra the two infinite strings of real roots have consecutive coordinates satisfying a_{r+1}=3a_r−a_{r−1}, a₀=0, a₁=1. Their two limiting slopes are quadratic irrational, also after the invertible integral change to projective classes. Its indecomposable two-term presiltings are these real-root modules and the two shifted projectives, by the hereditary rank-two classification. Hence it has no automatic infinite subset of indecomposable presilting classes, even though a missing integral weight is visible directly in the mixed orthant. This locates the additional hypothesis a generating-series route needs.

## Reading the coefficient from a polynomial matrix

There is a presentation-space description of the zero-one coefficient for the *full* indecomposable set. Fix a nonzero lattice vector g in the orthant, and let s be its number of nonzero coordinates. Form the projective terms P⁻,P⁰ with the corresponding disjoint support and multiplicities, the differential space M=Hom(P⁻,P⁰), and the universal tangent matrix
```
D_f : End(P⁻)⊕End(P⁰) → M,       (a,b) ↦ bf−fa,
```
with entries linear in the coordinates of f∈M. If its generic rank is below dim M, g is missing. Otherwise let h be the gcd of its maximal row-size minors in the polynomial ring k[M]. For dim M=0 put h=1. Let r be the number of distinct nonconstant irreducible factors of h, counted without multiplicity. Then the generic presilting differential is the sum of exactly s−r **distinct isomorphism types** of indecomposables. In particular g occurs in the full indicator precisely when it is primitive, the tangent has full generic rank and r=s−1.

To see this, write G=Aut(P⁻)×Aut(P⁰) and H for the stabilizer of a point of the unique open orbit O. The unit group of the chain endomorphism algebra is H, a smooth connected group. The orbit is G/H. The codimension-one components of the complement of O are exactly the prime divisors defined by the factors of h: the complement is the rank-drop locus of the displayed tangent. Unique factorization in the polynomial ring shows that the group of nowhere-vanishing regular functions on O modulo constants is free of rank r, with basis those factors. Indeed a rational function invertible on O has zeros and poles only along these divisors, and dividing by the corresponding powers extends it and its inverse over the full affine space.

On the other hand the same group identifies with the kernel of restriction of characters X*(G)→X*(H). Pullback to G takes an invertible function to a constant times a character. In this case one can see the assertion without a reductivity hypothesis: G as a variety is a product of general linear groups and affine spaces, using the radical of the two term endomorphism algebras. Its units modulo scalars are precisely the independent powers of the determinants on the multiplicity blocks. Such a character descends to G/H exactly when it is trivial on H (descent along the smooth homogeneous-space quotient). The resulting kernel has rank s−d where d is the number of indecomposable types in the generic complex. Indeed the semisimple quotient of the chain endomorphism algebra is a product of d matrix algebras: minimal complexes decompose in the chain category just as in the homotopy category, since null-homotopic endomorphisms of a minimal complex belong to the radical. On the corresponding multiplicity general linear group in H, the determinant characters of G have exponents given by the multiplicities of the indecomposable projectives in the terms of that summand. Thus the restriction matrix has columns the absolute-coordinate g-vectors of the d summand types. The sign changes are common in this orthant, and presilting summands have linearly independent g-vectors. This gives restriction rank d. Comparing the two ranks proves the formula. A class with just one summand type equals its primitive g-vector times its multiplicity, which gives the stated primitive test.

This calculation uses the elementary character argument for relative invariants of a prehomogeneous vector space; compare [Sato and Kimura](https://doi.org/10.1017/S0027763000017633). It provides an algebraic input for the series test, but supplies no recurrence for these factorizations as the multiplicities of the terms vary.

## Canonical implications

An infinite automatic family provides a missing integral weight directly from its recognizing automaton. Infinite subfamilies in any E-finite example would be excluded from D-finiteness and from algebraicity of their characteristic series modulo every prime.
