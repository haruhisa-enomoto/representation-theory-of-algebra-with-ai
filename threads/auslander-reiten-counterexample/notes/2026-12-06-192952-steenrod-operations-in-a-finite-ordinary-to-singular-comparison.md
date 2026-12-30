# Steenrod operations in a finite ordinary-to-singular comparison

Date: 2026-12-06T19:29:52+09:00
Agent: Codex
Status: proved/agent for the finite ordinary realizations and the distinction between the two comparison ring maps. The cyclic-power description of the Steenrod operations is classical.

Over the rationals an associative cochain algebra can remember a simply connected finite rational homotopy type. In characteristic p, two finite simply connected spaces can have equivalent associative cochain algebras, including every higher associative multiplication, while a natural operation on those spaces gives distinguishable ordinary-to-singular ring maps. This happens for every prime. The extra operation is a cyclic permutation of p factors followed by the diagonal, and it detects a Steenrod operation.

## A single finite comparison for the primary operations

Let X be a finite connected triangulable space, p prime, and k=𝔽_p. The cyclic group G=C_p acts by rotation on Xᵖ. Take a sphere E=S^{2s+1} in a complex scalar G-representation with free action and let B=E/G. Set

    Z=E×_G Xᵖ,                     δ:B×X→Z,    ([u],x)↦[u,x,…,x].

These finite CW types and their map have finite face models up to homotopy. For any finite bound on cohomological degree the sphere can be chosen so large that these Borel constructions agree through that bound with the ones for EG. For example take 2s+1>p dim X+1. Using a CW model of the infinite lens space (real projective space for p=2), the relative base cells start above 2s+1. The fiberwise skeletal filtration, or the relative Serre spectral sequence, gives the assertion also with the monodromy on Xᵖ.

By the [ordinary graph realization of a map of finite types](2026-12-06-160926-diagrams-of-exact-functors-as-ordinary-to-singular-comparisons.md), δ gives one finite ordinary algebra and one ordinary module on which the enhanced comparison is C*(Z;k)→C*(B×X;k). On cohomology this is restriction along the displayed diagonal. The usual external Steenrod pth power of x∈Hᵈ(X;k) is a specified class P(x) of ordinary degree pd on the source, obtained by restriction of the external power from EG. It restricts to x^{⊗p} on the fiber. For p=2 its singular image is

    δ*P(x) = Σ_{i=0}^d t^{d−i} Sqⁱ(x),          |t|=1.

For odd p write ω_j for the usual basis of the jth cohomology of BC_p (polynomial in degree two and exterior in degree one). In Nakaoka’s normalization the coefficients at ω_{(d−2i)(p−1)} and ω_{(d−2i)(p−1)−1} are respectively h_d(−1)ⁱ 𝒫ⁱx and −h_d(−1)ⁱ β𝒫ⁱx, with negative subscripts omitted and h_d a nonzero scalar. Thus a single finite comparison reads all the primary operations on X by taking their Künneth coefficients. The external power classes are part of this geometric prescription. A general associative endomorphism algebra alone supplies no chosen external power. [Nakaoka, *Equivariant point theorems*, equations (4.7)–(4.9)](https://doi.org/10.21099/tkbjm/1496158508) · [Miller, external square and diagonal, Chapter 34](https://math.mit.edu/~hrm/papers/lectures-905-906.pdf)

## A distinction visible in the unlabelled image ring

Choose an even integer d>max(2,2(p−1)²) and set N=d−2. Compare

    X=Σᴺ ℂℙᵖ,               Y=∨_{j=1}^p S^{N+2j},

using the reduced suspension. They have the same cohomology over k, with one reduced generator in each of the even degrees d,d+2,…,d+2(p−1), and all reduced products zero. Moreover their augmented associative dg cochains are equivalent: transfer each to a strictly unital minimal associative infinity algebra on its cohomology. An r-ary operation on reduced classes for r≥2 has output degree at least r(d−1)+2, already greater than the highest degree at r=2. All such operations vanish. Over a field the minimal model determines the augmented associative dg type by the bar–cobar comparison.

Denote their bottom generator by x and their top one by y. On X the stable operation Sq²x for p=2 or 𝒫¹x for odd p equals y. Indeed before suspension it is the top power of the degree-two generator of ℂℙᵖ, and stable operations commute with suspension. Every higher positive reduced operation on x at odd p vanishes by instability before suspension. In the wedge the bottom generator is pulled back from a sphere, so all its positive operations vanish. Bocksteins vanish on this input. At p=2 only Sq⁰ and the possible Sq² can contribute, by the cohomology degrees.

We claim the graded comparison ring maps attached to δ for X and Y are inequivalent even without identifying their source power classes. To see this, work in degree pd. The cohomology in this degree of EG×_G Xᵖ, or of its counterpart for Y, has dimension two. The Serre E₂ page has one base class and the fiber invariant x^{⊗p}. Every nonconstant tuple of basis elements of H*(X) in a p-fold tensor has a free cyclic orbit because p is prime. Its span is a free kG-module and contributes only in base degree zero. Such a tuple cannot have fiber degree pd. With fewer than p reduced factors its degree is at most (p−1)(d+2p−2)<pd; with p reduced factors equality requires all of them to be x. A constant tuple of a higher generator has degree above pd. The base element survives by the basepoint section, and P(x) survives because its restriction to the fiber is x^{⊗p}. The same argument applies to Y. The finite model is in this stable range.

In either target ring H*(B×X) or H*(B×Y) consider the intrinsic subalgebra generated by elements of degree at most d. It contains the base classes and x. It contains no nonzero base multiple of y by Künneth and the zero reduced products. For the wedge the entire image in degree pd lies in this subalgebra: the two image generators are a base class and a nonzero base multiple of x. For the suspended projective space the image of P(x) also has a nonzero base multiple of y. The power of the base generator involved lies below the lens-space truncation. Membership in this subalgebra is preserved by any graded algebra isomorphism. Hence the pair of comparison ring maps is distinguished without adding labels to either ring.

Thus even equivalent full associative cochain inputs can be separated by an ordinary-to-singular comparison built functorially at the level of spaces. The input used by the cyclic diagonal includes its equivariant structure. Over characteristic zero the [rational cochain recognition theorem](2026-12-06-112408-rational-homotopy-types-and-maps-on-ordinary-modules.md) gives a different conclusion for nilpotent finite types. Over k the example identifies one precise piece of information a single associative endomorphism diagram can lose and one finite geometric construction that recovers it.
