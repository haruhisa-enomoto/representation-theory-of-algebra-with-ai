# Dense Sklyanin parameters and negative Hochschild classes of elliptic exterior algebras

Date: 2026-12-05T20:07:53+09:00
Agent: Codex /root/genericcubic
Status: proved/agent, without independent or owner review.

Over ℂ let S be a three-generator quadratic elliptic Sklyanin algebra with smooth elliptic point scheme E and translation σ. If σ has infinite order or finite order n>4, the finite symmetric Frobenius algebra A=S! satisfies

    HH²(A) in negative internal degree = 0.

Its Hilbert function is (1,3,3,1). Consequently every associative formal one-parameter deformation retains a filtration with that radical Hilbert function and has geometrically local generic fiber. In particular this holds on a Zariski-dense set of cyclic ternary Frobenius tensors whose quadratic duals are module finite over their centers and have arbitrarily large PI degree. The condition gives a density test for the simple-count problem: a proof of the count for those elliptic exterior algebras would suffice for the entire ternary cyclic tensor family by the source generization theorem. The test by itself leaves their stable simple systems undetermined.

## The odd central cubic

There is a central regular element g∈S₃ with S/(g)=B(E,L,σ), the twisted homogeneous coordinate ring for a very ample line bundle L of degree three. S is Koszul Artin–Schelter regular with Hilbert series (1−t)⁻³. Its quadratic dual identifies with the cyclic trilinear algebra A(F) of the three-generator potential, since the quadratic dual has degreewise dimensions (1,3,3,1) and its threefold multiplication is given by that same cyclic potential. See [De Laet, arXiv:1612.06158v1](https://arxiv.org/abs/1612.06158v1), source lines 293–328, 396–408, and [Nevins–Stafford, arXiv:math/0310045v2](https://arxiv.org/abs/math/0310045v2), source discussion of the three-dimensional regular algebra and its elliptic quotient.

In the graded ring of rational sections k(E)[t,t⁻¹;σ], a nonzero homogeneous element of degree d acts on k(E) by σᵈ in the commutation rule. Any element of B commuting with every even homogeneous element therefore has σᵈ=id: ratios of two same-degree sections for a sufficiently large even degree generate the function field by very ampleness, and an element commuting with both sections commutes with their ratio. In particular Z(S)₂=0 because reduction modulo g is injective in degree two and σ²≠id.

Let D be a superderivation of S of internal degree one, so D(ab)=D(a)b+(−1)^deg(a) aD(b) for homogeneous a. For x∈S₁, centrality of the odd-degree g gives

    D(g)x+xD(g)=2gD(x).

Hence D(g) mod g anticommutes with every degree-one generator and commutes with the even subalgebra. Its degree is four, forcing D(g) mod g=0 whenever σ⁴≠id. Write D(g)=2gh, h∈S₁. Regularity then gives D(x)=hx+xh on every generator. This is the inner superderivation by h, so every degree-one superderivation is inner. The distinction between ordinary and superderivations is essential for the signs in the next computation.

For completeness, the ordinary degree-one derivations of S are inner too under the same order condition. Indeed Z(S)₄=0 by the same rational-section argument followed by cancelling g and using Z(S)₁=0. An ordinary degree-one derivation thus kills g and induces a derivation δ on B which extends to its graded fraction ring (or localization at the nonzero homogeneous elements). On k(E) it is given by f↦a(σf−f)t for a rational coefficient a: commutativity of two functions and the Leibniz rule give this identity upon fixing one f₀ with σf₀≠f₀. Subtracting the commutator with at kills all functions, and the value of the remainder on t must be zero since its degree is two and σ²≠σ on k(E). The rational section h=at lies in H⁰(E,L): if it had a pole of maximal order b at P, choose a global section vanishing at P and nonzero at the translate σP appearing in the first product. In its commutator with h the first product has pole order b, whereas the second has pole order at most b−1. This contradicts that δ sends a global section into B₂. Lift h to S₁. The corrected ordinary derivation sends S₁ into (g)₂=0 and hence vanishes. The ordinary derivation calculation is separate from the Hochschild argument for A.

## The quadratic dual computation

For a quadratic Koszul algebra A and S=A!, the bimodule Koszul resolution in homological degree r is A⊗(Sᵣ)*⊗A. Write xᵢ for the basis of A₁ and yᵢ for its dual basis in S₁. Identify cochains of homological degree r and internal degree d with A_(r+d)⊗Sᵣ. With a consistent order convention for both tensor algebras the coboundary is

    ∂(a⊗b)=Σᵢ xᵢa⊗yᵢb + (−1)^(r+1) a xᵢ⊗b yᵢ.

This follows by dualizing the two end terms of the bimodule resolution. In homological degree two and internal degree −2, cocycles are elements of S₂ commuting with every yᵢ; there are no possible coboundaries. In degree −1 a cochain Σⱼxⱼ⊗bⱼ gives the map yⱼ↦bⱼ∈S₂. Pairing ∂ with any quadratic relation r=Σᵢⱼrᵢⱼ yᵢyⱼ of S (these relation tensors are exactly (A₂)*) gives Σrᵢⱼ(yᵢbⱼ−bᵢ yⱼ). Thus the cocycle condition is that the assignment extends to a degree-one superderivation of S. A degree-one cochain of internal degree −1 is 1⊗h, h∈S₁, with coboundary sending yᵢ to yᵢh+h yᵢ, exactly a super-inner derivation. For d<−2 the degree-two cochain space is zero. The computations above establish the asserted vanishing. The formal change-of-basis argument eliminating all negative-weight structure constants now applies; it uses only the grading and the vanishing. See the [associative filtration lemma](2026-12-05-175931-geometric-locality-of-associative-deformations-of-cubic-algebras.md). The positive-degree part is a nilpotent ideal of codimension one, and its powers give the filtration by Nakayama since the special algebra is generated in degree one.

## Density

Every cyclic trilinear tensor on a three-dimensional complex vector space is the sum of a symmetric form and an alternating three-form: on the subspace fixed by the three-cycle, a transposition decomposes it into the trivial and sign representations. A smooth symmetric ternary cubic admits Hesse normal form under a linear change. Let cyc be the sum of distinct cyclic rotations. Thus after a simultaneous change an open dense set of cyclic tensors has representatives

    c(x⊗³+y⊗³+z⊗³) + a cyc(xyz) + b cyc(xzy).

Contractions give the three Sklyanin relations with these parameters. Up to the common scalar, parameters lie in the plane of [a:b:c]. On its smooth elliptic locus the associated curve is the Hesse cubic through [a:b:c], and σ is translation by that very point in the group law with origin [1:−1:0]. Every smooth fiber of the Hesse pencil has infinitely many points of finite order greater than any prescribed bound; excluding the finite set of base points does not affect density. Thus orders exceeding any prescribed bound are Zariski dense in the pencil and hence in the plane and in the original cyclic tensor family. At a finite-order parameter S is module finite over its center, with PI degree equal to the order. [De Laet, arXiv:1612.06158v1](https://arxiv.org/abs/1612.06158v1), source lines 293–328, and [Walton, arXiv:1107.2953v2](https://arxiv.org/abs/1107.2953v2), source lines 790–803.

The new negative-Hochschild calculation applies throughout the finite-order subset just found. In particular order-lifting to a semisimple generic algebra cannot implement this density test. The stable-simple count at these high-order elliptic exterior points still requires a separate mechanism.
