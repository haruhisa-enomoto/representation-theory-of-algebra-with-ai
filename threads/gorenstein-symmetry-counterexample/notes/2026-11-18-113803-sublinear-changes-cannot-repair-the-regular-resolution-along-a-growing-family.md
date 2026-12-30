# Sublinear changes cannot repair the regular resolution along a growing family

Date: 2026-11-18T11:38:03+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over ℚ use the five-vertex Γ, its bimodule J and the old left modules
M_m of dimension 16(m+1). Suppose an ordinary finite bimodule X
is an extension of J by U⊗ₖD T or of U⊗ₖD T by J, for finite left
Γ-modules U,T. Write h(E)=Σ_i dimₖ Hⁱ(E) for total cohomology
dimension. If both

    h(RHom_Γ(M_m,T))=o(m+1),      h(RHom_Γ(M_m,U))=o(m+1),

then id(_R R)=∞ for R=Γ⋉X. The same conclusion holds for a finite
filtration with J once and finitely many exterior tensor products
U⊗ₖD T satisfying these bounds. The correction can act nontrivially
at every old reflected or unreflected weight.

## The two sides of the left regular comparison

Put F=X⊗_Γ^L− and F₀=J⊗_Γ^L−. For a left complex Y write
Yᵛ=RHom_Γ(Y,Γ), a complex on the right. Finite id(_R R) requires a
uniform a such that for all l and n≥a

    (FⁿM_l)ᵛ ≅ (Fⁿ⁺¹M_l)ᵛ⊗_Γ^L X.                              (1)

This is the opposite-side form of the
[regular evaluation comparison](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md).
More explicitly, apply D to the isomorphism obtained by tensoring
the regular evaluation DX⊗^L X→DΓ on the right with FⁿM_l. The
result is RHom(FⁿM_l,Γ)≅RHom(Fⁿ⁺¹M_l,X). Perfectness over Γ
identifies the second complex with (Fⁿ⁺¹M_l)ᵛ⊗^L X.

For any fixed n and l>n the old F₀ⁿM_l is a sum of 2ⁿ shifts
of M_{l−n}. The two cohomologies at each lowering step split by
Ext²(M_j,M_j)=0, from sl₂ cohomology with coefficients End(V_j)
and the one-dimensional center. The old projective dual of each
M_j is D M_j[−4]. On the right D M_j⊗^L J has D M_{j+1} in degrees
−1 and 0, by the old reflection and the raising identity for L_j.
It also splits by the degree-two Ext vanishing. See the
[dual and central-character formulas](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md).
For the old sides of (1), at l>n+1 the total dimensions are therefore

    h((F₀ⁿM_l)ᵛ)              = 2ⁿ · 16(l−n+1),
    h((F₀ⁿ⁺¹M_l)ᵛ⊗_Γ^L J)    = 2ⁿ⁺² · 16(l−n+1).

The multiplicative difference is four even with n fixed.

A fixed derived tensor functor or projective dual over Γ takes a
complex of total cohomology dimension d to one of total cohomology
dimension at most C d, for a constant depending only on the functor.
Use successive truncations and composition series of their cohomology
modules. There are five simples and their images are bounded finite
complexes because Γ has finite global dimension. In any triangle the
difference between the total dimensions of two terms is at most the
total dimension of the third, regardless of shifts.

Replace one occurrence of J at a time in F₀ⁿM_l by X, starting at
the outermost factor. The changing term is a fixed functor applied
to (U⊗D T)⊗^L F₀ʲM_l for some j<n. For fixed n, each has total
dimension o(l+1) by the first hypothesis and the old splitting.
Thus taking the projective dual or subsequently applying a fixed
right tensor still changes either total dimension by o(l+1).
For the final rightmost bimodule in (1), the remaining comparison is
between right J and X on a sum of shifts of D M_{l−n−1}. Its changing
term has total dimension o(l+1) by the second hypothesis, using
D M_j⊗_Γ^L U≅RHom_Γ(M_j,U)[4]. This argument uses only triangles,
so it works in both extension orders and with finitely many factors.
The linear difference between the old sides cannot disappear under
these sublinear changes. Choosing any fixed n≥a contradicts (1).

## Universal extensions and a separate test on annihilated modules

For an ordinary T with J⊗_Γ T=0 put K=Tor₁^Γ(J,T). The
[universal ordinary extension](2026-11-18-113308-two-five-simple-algebras-changing-every-positive-reflected-step.md) uses
X=J⊗^L fib(Γ→T⊗D T), with kernel K⊗D T over J. For this X the
single hypothesis h(RHom(M_m,T))=o(m+1) suffices. Indeed
J⊗^L T=K[1] and D M_m⊗^L J raises the index, so old duality gives

    h(RHom(M_m,K)) = 2 h(RHom(M_{m+1},T)).

There is also an independent restriction without any size assumption.
For finite id(_R R) one must have RHom_Γ(N,T)=0 for every finite
left N with J⊗^L N=0 and DN⊗^L J=0. Suppose such an N detects T.
Every FY is in the image of F₀, hence RHom(FY,N)=0 by DN⊗^L J=0.
Here the equality follows by dualizing DN⊗^L FY. On the other hand
FN=K⊗(D T⊗^L N) because J⊗^L N=0. This is a nonempty finite sum of
shifts of K if K≠0. The left
[regular Hom comparison](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md) would therefore force
RHom(Fⁿ⁺¹Y,K)=0 for all Y and all sufficiently large n. Since
F₀M₀=0, FM₀ is itself a sum of shifts of K. Applying the comparison
again gives RHom(FⁿY,M₀)=0. This contradicts the epimorphism
H⁰(FⁿM_n)→M₀ from X→J and ordinary lowering. If K=0 then X=J
and the same endpoint already gives the contradiction.

The right regular dimension is infinite for every universal extension
in this paragraph, since its right functor kills H₀ and ordinary
right powers still surject onto H₀. Thus a counterexample here would
need a finite left regular side, a coefficient invisible to every such
N, and a failure of the sublinear bound on the old M_m.

## Canonical implications

Changing the derived steps at all weights can still be too small in
total dimension. At a fixed regular-resolution stage the unmodified
terms grow with a fourfold difference along the left family. The
[explicit two-row matrix coefficient](2026-11-18-113803-two-borel-weights-and-a-matrix-coefficient-with-linearly-growing-cohomology.md) attains linear growth
while vanishing on the nonselected scalar irreducibles.
