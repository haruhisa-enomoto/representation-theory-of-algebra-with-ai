# Every scalar divisor gives a return on a free formal algebra

Date: 2026-12-16T09:59:39+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let h=p/q be any [minimal scalar zero-section point in characteristic two](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md), in the coordinate u=1/z, of state rank n. Write D for its divisor on the multiplicative group over 𝔽₂ and r for the **geometric** size of its support, the sum of the degrees of its distinct irreducible factors. We describe a whole category around this point. The [zero and pole of degree one](2026-12-16-094128-a-torus-and-a-formal-disk-with-infinite-monodromy-at-the-first-zero-and-pole.md) will be the first cases.

There is a continuous substitution automorphism Φ of the completed free associative algebra

    A = k⟨⟨x₁,…,xᵣ⟩⟩

over any field k of characteristic two, defined over 𝔽₂ and well-defined up to formal change of coordinates. Its linearization on points is the Frobenius permutation of the geometric support after extending scalars. In the common algebra Γ let C_h be the full extension closure of the h-system with arbitrary multiplicity and arbitrary invertible comparison loop g acting on the multiplicity. Then

    C_h  ≃  finite-dimensional modules over A[g,g⁻¹;Φ],                 (1)

where g a g⁻¹=Φ(a). This equivalence preserves all derived maps, using ambient derived categories on both sides. The parameter count r, the automorphism on a **free** algebra, and the comparison in every degree are parts of the conclusion. No filtration or choice of infinitesimal bases is included in (1). The automorphism also has a mixed-characteristic version over ℤ₂ allowing constant terms divisible by 2.

In particular pinning g is the ordinary fixed point problem for a formal return. The Cartier computation determines the number and linear dynamics of the free variables. The ramification at the first pole shows that replacing the return by its linearization can lose even the nature of the resulting formal algebra.

## 1. A free chart in the noncommuting variables

For each scalar state choose the cyclic basis c,dc,…,d^(n−1)c. For a filtered extension identify each of the n copies of the root with the corresponding column. The resulting frame is invertible by the associated graded test. The same works for a deformation over any finite augmented local associative algebra with nilpotent radical. Thus the entries of b, the last column of d, and the root entry of W are independent blocks acting on one space. Their deviations from the scalar matrices give 2n+1 free variables. The case n=0 uses just the root. State bases have been eliminated completely.

Use the [cotangent chart](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md) and add m,w as 2n more free variables. The equations

    [d,P]=Zb−cm,                   bP=w−r_W m

determine P,Z uniquely in the formal neighborhood, where r_W denotes the root entry. Indeed their linear coefficient on P,Z is an isomorphism at the scalar point by the moment calculation. Successively solving modulo powers of the radical proves the assertion over matrix blocks without commuting any entries. Equivalently these are noncommuting formal series obtained by the ordinary linear splitting and substitution.

Normalize the state of each of the two doubles R,D_W by its own input columns. Their frames are units since the scalar doubles are minimal. We reserve D for the divisor. Both normalized doubles now have 4n+1 coordinates. The first map is a formal isomorphism: its scalar derivative is an isomorphism by the even and odd coordinates of the doubled numerator and denominator. The derivative on square-zero blocks is exactly this matrix on copies of those blocks, since the residual coefficients are scalars. An invertible linear part gives the inverse by homogeneous degree recursion also for free associative series. Consequently

    Ψ = normalized D_W ∘ (normalized R)⁻¹

is an endomorphism in 4n+1 formal variables, and the sole remaining equation is

    g X g⁻¹ = Ψ(X)                                                     (2)

on this tuple. In the two frames the only possible comparison is g on each position since the input columns are a basis. This gives both necessity and sufficiency. It also shows that maps of solutions are exactly the simultaneous intertwiners.

These statements hold over ℤ₂ about the residue point, by choosing integral lifts of the individual scalar coordinates and completing in (2,variables). In that case Ψ may move the chosen origin by multiples of 2. All inversions use a unit linear part on the relative tangent space modulo 2. The full linear map on the maximal ideal modulo its square is then invertible for a change of coordinates, since it fixes 2. The recursion can be run in total order counting 2 as order one.

## 2. Removing the contracting directions

We record a general observation for formal substitutions. Work over k, or over ℤ₂ with this last maximal-ideal filtration. The linear part of an endomorphism of a completed free algebra admits a Fitting decomposition into an invertible part and a nilpotent part. In mixed characteristic take the full cotangent space including 2, which is fixed and lies in the invertible part. Choose X=(x,y) accordingly, lifting the coordinates and leaving the base fixed. In the new coordinates a power of Ψ takes the form

    (x,y) ↦ (P(x,y), Q(x,y))

with a unit linear part in the x variables and Q of order at least two. Here x counts only variables, with any constant multiple of 2 accounted for separately.

There is a unique invariant graph y=w(x) with w of order at least two. Indeed on trial graphs u the graph transform is

    u ↦ Q(x,u(x)) ∘ (P(x,u(x)))⁻¹,

where the inverse is formal substitution. If u changes in order j, the inverse changes in order at least j and Q on the graph changes in order at least j+1, including the effect of precomposition. This proves strict contraction and convergence in the complete algebra. The graph is invariant under Ψ itself, since its graph transform preserves the class of trial graphs and commutes with that of its power. The restriction Φ to x is an automorphism.

To see canonicity, replace y by δ=y−w(x). Under the chosen power the image of δ lies in the sum of the left and right products of the maximal ideal with the ideal (δ). Indeed terms without δ vanish and there is no linear δ term. Thus the closed ideal of elements sent to zero in the limit by repeated substitution contains (δ). It equals (δ), because the substitution on the quotient is an automorphism preserving order in both directions. This describes the quotient independently of coordinates.

Whenever (2) holds on matrices reducing to the chosen point along a finite filtration preserved by g, the coordinates δ vanish. If their values decrease filtration by j, conjugation by the chosen power of g makes them decrease it by at least j+1. The same reasoning works with a nilpotent two-sided ideal and the coefficients 2 inside it. Conversely any solution on x reconstructs all letters by the invariant graph and the inverse of the first chart. By the [Cartier calculation](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#4-cartier-and-residues), the invertible part modulo the base has dimension r, with the stated permutation action on tangent points. This constructs Φ and the mixed-characteristic version.

## 3. Passing from equations to categories

An object in C_h has the cyclic frames above and hence belongs to (1). Conversely, on a finite module over A the ideal J=(x₁,…,xᵣ) acts nilpotently: it lies in the Jacobson radical because 1−ab is a unit for b∈J and a∈A, and the image ring is finite-dimensional. Its powers give a filtration preserved by g on any finite module over the skew Laurent ring. Each successive quotient lifts by the scalar system at h with its given loop. The two constructions preserve all maps, since the root determines them in the frames. They preserve exact sequences as well. In particular the subcategory of Γ-modules is abelian with the induced exact structure.

For the derived assertion put Λ=A[g,g⁻¹;Φ]. First every finite A-module U has a free resolution of length one

    A ⊗ₖ W ⊗ₖ U → A ⊗ₖ U → U,         W=span{x₁,…,xᵣ},

whose first arrow sends a⊗xᵢ⊗u to axᵢ⊗u−a⊗xᵢu. To verify it, split a word acting on u at its last letter and repeat on the remaining prefix. This expresses word⊗u−1⊗word·u by the telescoping sum over cuts. Since sufficiently long suffixes kill U, it extends to series and gives an inverse on the kernel, as is also seen by applying it to the displayed difference. The free modules have finite rank. The two-term Laurent induction sequence

    Λ ⊗_A U → Λ ⊗_A U → U,       λ⊗u ↦ λg⊗g⁻¹u−λ⊗u

then gives projective dimension ≤2 over Λ. Its first map is injective by the Laurent degree, and the cokernel is U. The degree-two Ext group is the coinvariants of Ext¹_A(U,V) under the simultaneous action.

These Ext groups agree with Yoneda extensions in the finite category. Degree one is effaceable there by extension closure. For degree two take JᵐU=JⁿV=0. Embed V into Homₖ(A/J^(m+n),V) by v↦(a↦av), with action by right multiplication on the argument and g acting on values and by Φ⁻¹ on the argument. Every A-extension of U by V is killed by J^(m+n). On its middle term a vector space retraction ρ onto V gives the extending A-map w↦(a↦ρ(aw)). Thus the original embedding kills the entire Ext¹_A(U,V), hence kills the degree-two coinvariants. This proves effaceability and the assertion by universality.

For the embedding into Γ-modules, comparison is an isomorphism in degrees zero and one and injective in degree two by the two-extension lifting argument of the [first two examples](2026-12-16-094128-a-torus-and-a-formal-disk-with-infinite-monodromy-at-the-first-zero-and-pole.md#5-derived-maps). For JU=JV=0 the degree-two spaces have equal dimension. On the Λ side an A-extension is a tuple of arbitrary rectangular blocks for the x variables, and taking the coinvariants means taking the cokernel of

    h ↦ gᵥ h − L(h) gᵤ,

with L the point linearization of Φ. This follows by imposing g x=Φ(x) g on the off-diagonal extension blocks, or by transporting the extension by g. On the Γ side the same formula holds with the full linearization of Ψ by the normalized double comparison. All eliminated variables were unit pivots. The additional nilpotent part gives an invertible map by a finite geometric series. Hence the comparison is onto. Filtering by J and using the two long exact sequences proves it for every pair and finite truncations give the bounded derived assertion.

Pinning g on objects in (1) amounts to imposing x=Φ(x). This describes the ordinary category. As at the first zero, the ambient pinned algebra can retain extra derived classes beyond the ordinary quotient.
