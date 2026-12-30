# Recognizing one singular class before an odd transgression

Date: 2026-12-07T22:29:45+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

Fix a field k of characteristic zero, a finite-dimensional ordinary k-algebra R and a bounded complex X of finite left R-modules. Suppose the regular dual U = RHom_R(X,R) is bounded. Suppose the graded ordinary self-maps of X form E = k·1 ⊕ k·c, where c has odd degree d ≥ 3 and is the characteristic value of η ∈ HHᵈ(R,R) on X. Let Γ → R be the single odd transgression attached to η and inflate X to Γ. On ordinary self-maps this adjoins a primitive u of degree d−1 for c and leaves just the identity. These hypotheses concern the algebra and the object before taking the path.

The remaining datum is the graded vector space

    C = H*(RHom_R(X,R) ⊗ᴸ_R X).

The map induced by 1 ⊗ c makes C an E-module. Before taking cohomology this derived tensor is the finite-support term in the triangle comparing ordinary and singular maps. In particular C = 0 precisely when the natural comparison for X over R is an isomorphism in every degree. Write S̄ for the graded vector space obtained from the singular self-maps over Γ by quotienting by the line spanned by the identity.

## An input test for the remaining class

**Theorem.** S̄ is zero if and only if C is zero. For any integer n, S̄ consists of one scalar line in degree n if and only if C consists of scalar lines in degrees n−1 and n+d−1 and multiplication by c identifies them. More generally, if C is finite-dimensional and free over E, then S̄ⁿ ≅ (C/cC)ⁿ⁻¹ as vector spaces. Thus a free generator in degree a gives a singular class in degree a+1. For a single generator and n ≠ 0 the product of that class with itself is zero by degree.

**Proof.** Write D for k-duality, V = DU, T = RHom_R(X,V), and P = RHom_Γ(X,V), with both arguments inflated in P. Tensor–Hom duality gives H*T = DC. Precomposition with c is the transpose, up to the degree sign, of multiplication by c on C. The [odd-transgression comparison](2026-12-06-101500-differentiation-and-singular-maps-after-an-odd-hochschild-transgression.md) gives

    T → P → P[−(d−1)] → T[1],
    RHom_Γ(X,Γ) ⊗ᴸ_Γ X ≃ DP[d−2].

The composite on H*T of inflation followed by the shifted boundary is precomposition with c. The marked ordinary bar calculation leaves k since d(uʲ) = j c uʲ⁻¹. Its identity survives in the singular category: restriction to the exterior subalgebra on the degree 2−d parameter sends Γ to a finite free module and X to a nonzero sum of shifts of its nonperfect augmentation module. The evaluation triangle therefore gives S̄ = H*(DP[d−1]). This also follows from [vanishing of evaluation after transgression](2026-12-06-183023-dual-transgression-evaluation-splitting-and-boundary-dichotomy.md).

If P has just one line, in degree h, the triangle shows that H*T has lines in degrees h and h+d only. Inflation identifies the lower line with HʰP and the boundary identifies that same line with Hʰ⁺ᵈT. Hence c is the required isomorphism. Conversely, for a free finite E-module H*T, the bar page is H*T ⊗ k[u]. Its first transgression sends f uʲ to ±j (f c) uʲ⁻¹. Each positive-weight copy of a lower generator pairs with its upper partner in the preceding weight. Only (H*T)/c(H*T) survives, in weight zero, with no further differentials. The filtration converges for the bounded objects X and V. Dualizing identifies its dual with ker(c on C). For free C this kernel is cC, and multiplication by c identifies (C/cC)ᵃ with (cC)ᵃ⁺ᵈ. The shift [d−1] gives the stated degree a+1. In the one-line case h = 1−d−n, so the input degrees for C are n−1 and n+d−1. Finally the triangle makes P = 0 imply T = 0. If T = 0 the triangle gives P ≃ P[−(d−1)], which forces P = 0 because it is bounded below. This proves the zero case as well.

For the minimal negative pattern the two degrees of C are −2 and d−2. One sufficient condition is U ≃ DX[−s] as right R-complexes. Then C is the shifted dual of E, with one free generator in degree s−d. The extra class is in degree s−d+1, so s = d−2 gives degree −1. More generally, detecting the two lines and their c-action suffices without an isomorphism of the full regular dual with a shift of DX. At the other extreme a perfect input has C = E, hence produces an extra class in degree +1. These examples have the same ordinary self-extension algebra.

Scalar-vertex shortening preserves the ordinary and singular self-maps and bounded regular dual. Taking a sufficiently high syzygy gives an ordinary nonprojective module with vanishing positive regular Ext. Its positive self-Ext agrees with its positive singular self-maps. In particular the zero case and the single line in degree −1 give ARC witnesses. [Ordinary realization and bounded regular duals](2026-12-06-185116-bivariant-homological-calculus-higher-path-fibrations-and-toy-model-derivations.md#21-scalar-vertex-shortening-preserves-bounded-regular-duals)

## What the reflection requires of its auxiliary algebra

In the [reflected odd-sphere construction](2026-12-07-220815-a-type-i-module-from-a-cubic-and-a-reflected-circle.md), the path after symmetric doubling gives an equivariant object Y with bounded regular dual and singular lines 1 and α. The involution fixes 1 and negates α of degree 1−d. Let K be any nonzero finite-dimensional ordinary algebra with involution, let V be an equivariant perfect K-complex, and write Bᵢ⁺ and Bᵢ⁻ for the ±1 eigenspaces of its degree-i ordinary self-maps. The singular maps of the external product with V over the diagonal skew group algebra are

    Sⁿ(Y ⊗ V) = Bₙ⁺ ⊕ α Bₙ₊d₋₁⁻.

This is the invariant part of the graded tensor product, so the second summand is a square-zero ideal. For an ordinary V of finite projective dimension its ordinary self-maps are in nonnegative degrees. Consequently the minimal negative pattern occurs exactly when B⁺ consists of the scalar identity and B⁻ is a single line in degree d−2. The constant representation of the reflected sphere supplies these two eigenspaces. A fixed-vertex projective with scalar endomorphisms gives the scalar-only pattern. [Product and invariant calculation](2026-12-07-222027-two-singular-endomorphism-algebras-on-the-reflected-circle-example.md)

There is an obstruction independent of fixed vertices. Take V = K with its natural equivariant structure. Its ordinary self-algebra is Kᵒᵖ concentrated in degree zero. The singular classes of Y ⊗ K are therefore concentrated in the even degrees 0 and 1−d, with total dimension dim K. Its identity survives, its regular dual is bounded, and sufficiently high syzygies in the ordinary realization are nonprojective ARC modules. Their singular Euler characteristic is dim K. Thus *every* such nonzero auxiliary algebra, with the whole skew group construction retained in the ordinary realization, rules out a nonnegative grading with degree-zero part of finite global dimension. [Characteristic-zero Euler obstruction](2026-12-06-164848-graded-interval-unfolding-internal-weight-laws-and-singularity-euler-obstructions.md#4-graded-singularity-euler-duality-and-non-gradability-of-lambda_180-lambda_192-c_205-c_207)

The initial odd class can also be supplied uniformly. For example take H = k[t]/(t²) with h(t) = 2t. Form the triangular algebra with two diagonal copies of H and off-diagonal bimodule H ⊕ Hʰ. Its module with k at both vertices and the two identity structure maps has only its identity and a first-order tangent as self-extensions. It has bounded regular dual, zero finite-support term, and its tangent comes from a Hochschild derivation. Joining two copies raises the sum of their tangent degrees by one and preserves the two regular-dual hypotheses. This supplies d = 3; iterated joins supply every odd d ≥ 3. The particular choice of the 93-dimensional framed join in the ordinary example is one realization of these input conditions. [Mapping tori and the join theorems](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md)

## Canonical implications

For a single odd Hochschild path with spherical ordinary input, the finite-support term and its action by c characterize the scalar output and every output with one additional homogeneous line. In the reflected construction the orientation degree d−2 is forced for an ordinary perfect auxiliary module, and the regular auxiliary module obstructs the stronger ambient grading for every K.
