# The lowering sequence keeps both terminal projectives alive for every first product

Date: 2026-11-18T18:58:43+09:00
Agent: Codex /root
Status: proved/agent over ℚ. Independent audit and owner check are deferred.

In the [ordinary triangular realization](2026-11-18-184309-a-projective-terminal-row-kills-the-positive-field-cokernel-and-an-unused-summand-forces-both-regular-returns.md) take P=P₄=Γe₄, B=G₄=e₄Γ, C=R₄=e₄J and the nonzero evaluation into J. Since Hom(R₄,G₄)=0 the added structural action vanishes. For **all** finite left modules M,U and every first product (j,φ):M→J e₄⊕U, the resulting ordinary algebra has infinite left regular injective dimension. In particular neither increasing these modules nor making their two vertex-four spaces nonzero realizes the intended finite left side.

## Two projectives whose signed powers survive

Write E=eₚΛ for the intermediate right projective simple, Ind for old right induction and r for inflation with zero field. The other projective in the statement is Ind G₄=e₄Λ. Let τZ=(Z,Z₄,ev) be the exact left coinduction from Γ. For a bounded right Λ-complex Y, let X be its old restriction and put V=Y⊗ᴸΛτΓ, so Y⊗ᴸτZ=V⊗ᴸΓZ. Here τΓ is taken with its right Γ action and is projective as a right Γ-module since its rows are the rows of Γ and G₄. These formulas only use tensor products of bounded perfect complexes.

The unsigned original bimodule, before right induction, is τJ. Its added part is the left inflation of U⊗G₄. If Q′ denotes signed right tensor and X′,V′ are the two complexes for Q′Y, then

    X′ = (V⊗ᴸJ) ⊕ (X⊗ᴸU)⊗ₖG₄,
    V′ = cone((X⊗ᴸM)⊗ₖG₄ → (V⊗ᴸJ) ⊕ (X⊗ᴸU)⊗ₖG₄).

Indeed the unsigned right output is Ind X′, and the signed source is (X⊗ᴸM)⊗ₖE. Restriction kills that source. Tensor with τΓ sends Ind X′ to X′ and E to G₄. The added component of the cone map is X⊗ᴸφ tensored with G₄, since the field inclusion E→Ind G₄ becomes the identity after tensoring with τΓ.

Use the original nonzero left lowering modules N₀,N₁,… . One has J⊗ᴸN₀=0, (N₀)₄=k, and Nₐ is an unshifted direct summand of J⊗ᴸNₐ₊₁ for every a. [Lowering calculation and its splitting](2026-11-18-123819-a-killed-product-kernel-preserves-both-unbounded-finite-projective-dimension-families.md#the-two-old-weight-sequences)

Suppose V′⊗ᴸNₐ=0 for all a. Testing the cone at N₀ gives X⊗ᴸcone(φ)=0. Its added component is therefore an isomorphism, and cancellation gives V′≅V⊗ᴸJ. Testing at Nₐ₊₁ now gives V⊗ᴸNₐ=0 for every a. This implication can be run backwards through any finite number of signed powers. Both E and Ind G₄ start with V=G₄, which evaluates to k on N₀. Thus every signed power of each of them is nonzero. This argument applies at any old vertex i with P=Pᵢ, B=Gᵢ, C=eᵢJ, the evaluation action and zero added action, since (N₀)ᵢ is nonzero.

## Which terminal rows enter the regular test

For an ordinary Y, split the field complexes X⊗ᴸM and X⊗ᴸU into their homology. In degree d put t=dim Tor_d(X,U) and r_d=rank Tor_d(X,φ). Then Q′Y has a direct summand

    (rG₄)ʳᵈ[d] ⊕ (Ind G₄)ᵗ⁻ʳᵈ[d].

Indeed on the matched field coordinates the map to the added target is the inclusion E→Ind G₄. Any simultaneous component to the original induced target can be eliminated by a morphism out of these copies of Ind G₄. Restriction along E→Ind G₄ is an isomorphism from Hom(Ind G₄,Ind Z) to Hom(E,Ind Z), including all shifts of any old complex Z. Both are computed by the old space at four since both source modules are projective. A change of coordinates in the target now splits off the displayed cones of matched and unmatched coordinates.

In particular, letting m₄=dim M₄ and u₄=dim U₄, one has

    Q′(rG₄) ≅ Eᵐ⁴⁻ʳ[1] ⊕ (rG₄)ʳ ⊕ (Ind G₄)ᵘ⁴⁻ʳ,

where r=rank φ₄. The original unsigned term disappears since (rG₄)⊗ᴸτΓ=0, as is seen from E→Ind G₄→rG₄. Thus if m₄+u₄>0, every signed power of rG₄ survives as well.

Write Iⱼ=J eⱼ. The old restriction of the opposite regular input D(K eⱼ) is D Iⱼ for j<4 and D(I₄⊕U) for j=4. Its ordinary target is the inflation of D Pⱼ. Finite left regular dimension requires the [opposite regular evaluation cones](2026-11-18-123908-arbitrary-source-products-and-the-regular-dual-of-the-two-term-dg-algebra.md) to die under sufficiently high Q′ powers. A summand in a positive homological shift maps to zero into an ordinary module. At j<4 even the unshifted Ind G₄ and rG₄ map to zero because (Pⱼ)₄=0.

If m₄+u₄>0 and U≠0, the split summands thus require Extᵈ(U,Iⱼ)=Extᵈ(U,U)=0 for every d>0 and all j, as well as Hom(U,Iⱼ)=0 for j<4. At j=4 the number of unshifted terminal summands is dim Hom(U,I₄)+dim End(U). At most one can be received by D P₄, whose space at four is one-dimensional. To see this also for a mixture of induced and inflated rows, every map from the induced row to the target factors through its inflation quotient. Two copies of the same type admit an ordinary basis change, and for one copy of each type one can subtract the map through that quotient whenever the inflated component is nonzero. If it is zero the inflated summand already lies in the kernel. Hence any excess yields a whole surviving summand in the evaluation cone. We obtain End(U)=k and Hom(U,I₄)=0. The Euler pairing with all five columns now forces dim U to be a multiple of v=(1,4,6,4,1). Indeed the left kernel of the dimension matrix of J is spanned by (1,−1,1,−1,1), the projective coordinates of v. But χ(v,v)=0, in conflict with End(U)=k and vanishing positive self-extensions. This excludes every U≠0 with m₄+u₄>0.

## The zero-terminal and zero-receiver cases

Let A be the dimension matrix of J times the inverse old Cartan matrix. It is an even integral nilpotent with a single Jordan block of size five and kernel kv. Write s(x)=e₄ᵗ(1+yA)⁻¹x on ordinary dimension vectors m,u. For u₄=0 the [graded determinant formula](2026-11-18-184252-a-terminal-source-matches-all-positive-extensions-and-the-inflated-projective-row-returns.md#solving-for-the-receiver-from-the-desired-comparison), using the terminal row, gives

    det−1 = y² s(A(m−u)+m₄u).

Every nonconstant coefficient is even because u₄=0 and A is even. The unit leading-coefficient condition for finite regular dimension forces this polynomial to vanish. The covector e₄ᵗ is cyclic since it pairs nontrivially with v spanning im A⁴. Consequently A(m−u)+m₄u=0. In particular m=u when both terminal spaces vanish, and m is a multiple of v whenever U=0.

First assume m₄=u₄=0. For j<4 the input D(K eⱼ) is Ind D Iⱼ. The field structure is the identity on its old space at four under the original evaluation; this includes j=3. The signed source in degree d is E tensored with D Extᵈ(M,Iⱼ). A missing added target gives a surviving Ind G₄ by the splitting above. Thus Extᵈ(φ,Iⱼ) is injective for every d≥0. If d=0 or d≥2 the original field is zero since Hom(I₄,Iⱼ)=0 for j<4 and pd I₄≤1. For j=3 the Hom vanishing follows by reflection from the absence of maps R₀→R₁ in the [original row Hom table](../../../results/gorenstein-symmetry-counterexample/two-matrix-row-regular-comparison.md). A kernel on the signed field in any such degree splits off a surviving E[d+1]. Hence the pullback is also surjective in these degrees. The equality m=u gives equal Euler characteristics, so it is an isomorphism in degree one as well.

The cone of φ is supported below four and has zero derived Hom into I₀,…,I₃. The [complex detection theorem](2026-11-18-185802-modules-killed-by-the-original-ideal-have-linear-resolutions-of-constant-multiplicity.md#detecting-a-complex) forces φ to be an isomorphism. On τZ the signed cone therefore cancels to τ(J⊗ᴸZ). The coinduced old lowering endpoint belongs to arbitrarily high signed left images along its predecessors and its next tensor is zero. This contradicts the eventual left endomorphism comparison required by finite left regular dimension. [Coinduced tensor and eventual comparison](2026-11-18-184309-a-projective-terminal-row-kills-the-positive-field-cokernel-and-an-unused-summand-forces-both-regular-returns.md#the-tensor-on-coinduced-inputs)

It remains to consider U=0 and m₄>0. Write m=m₄v. At j<4, the same induced regular inputs and the survival of E require Hom(M,Iⱼ)=0 and Extᵈ(M,Iⱼ)=0 for d≥2. Since χ(v,Iⱼ)=0, the first extensions vanish too. Thus RHom(M,J) is supported only at four. Tensor it with the killed left endpoint N₀, using RHom(M,J)=RHom(M,Γ)⊗ᴸJ. The result is zero, and since any complex supported only at four is a sum of shifts of G₄, RHom(M,J)=0. In particular j=0 and the signed coefficient splits. The intermediate column K eₚ now contains iM[1], where i denotes left inflation. In Q′D(K eₚ) the signed-source part on its dual contributes E[d] with multiplicity dim Extᵈ(M,M) for each d. There is a positive such d because χ(m,m)=0 and End(M)≠0. This survives and maps to zero in the ordinary target. It contradicts finite left regular dimension.

## Canonical implications

With the terminal evaluation and right coefficients G₄ and e₄J, both E and Ind G₄ survive for every source, receiver and product. The left regular dimension is infinite throughout this family. The proof uses the original lowering sequence on every proposed modification, rather than a bound on module size.
