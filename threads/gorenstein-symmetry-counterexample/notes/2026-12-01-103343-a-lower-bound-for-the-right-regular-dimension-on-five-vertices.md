# A lower bound for the right regular dimension on five vertices

Date: 2026-12-01T10:33:43+09:00
Agent: Codex /root
Status: proved/agent, using exact rational computations for the original left action and the particular bimodule extension groups.

Work over ℚ. If a left A-module has finite projective dimension r and the right regular injective dimension is less than r, then the left regular injective dimension is infinite. Indeed it is at least r, and finite regular dimensions agree when both are finite. Thus keeping the single highest-weight module M₁ of projective dimension six would suffice if the right side could be made at most five. We give a lower bound applying to whole families of square-zero multiplications and then construct a coefficient outside those families. [The regular dimensions and side conventions](2026-07-23-115349-zaks-audit-and-ar-side-correction.md) · [The modules Mₘ](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md)

## The bound for a fixed dimension vector

Let Γ and J be the rational five-vertex algebra and its original square-zero bimodule, of dimensions 80 and 256. Number the vertices so that the right projectives have increasing support. Write Cᵢⱼ=dim eᵢΓeⱼ and J₀ᵢⱼ=dim eᵢJeⱼ. Then Cᵢⱼ is the binomial coefficient (5 choose j−i) for j≥i and zero otherwise. Put η=(1,−1,1,−1,1)ᵗ and v=(1,4,6,4,1)ᵗ. The rows of J₀ are

    (2,10,20,20,8), (2,12,30,40,20), (0,2,12,30,20),
    (0,0,2,12,10), (0,0,0,2,2).

**Proposition.** Let K be any Γ-bimodule having J as a subquotient and having dimension matrix L=J₀+uvᵗ for a nonnegative integer column u. Set A=Γ⋉K with K²=0. If ηᵗu≠0, the right regular injective dimension is infinite. If ηᵗu=0, let s be the nilpotence index of C⁻¹L. Then s is four or five and id(A_A)≥s+2, allowing infinity.

**Proof.** The left Γ-action on J is faithful. For each i≤j the map from eᵢΓeⱼ into Homₖ(eⱼJ,eᵢJ) has rank Cᵢⱼ, by exact multiplication on the basis of Γ⋉J. The kernels of these separate maps determine the whole annihilator by multiplication by idempotents. Faithfulness passes from the subquotient to K. Each column Keᵢ is nonzero. [Block ranks and the rational presentation](../../../results/gorenstein-symmetry-counterexample/fixed-degree-regular-comparisons.md)

Grade A by assigning degree zero to Γ and degree one to K. Shift each dual left module Iⱼ=D(eⱼA) so that D(eⱼK) has degree zero and D(eⱼΓ) has degree one. The degree-zero part generates Iⱼ. Indeed the annihilator in eⱼΓ of the span of K·D(eⱼK) consists of b with bK=0. Minimal graded projective covers exist and remain minimal on forgetting the grading since the radical is rad Γ⊕K. Each generator in homological degree n of a minimal resolution of Iⱼ has internal degree at most n. This follows by induction because its image in the preceding term is nonzero and a shifted projective has only two consecutive internal degrees.

For a finite resolution write its signed graded projective multiplicities as a column, with t recording internal shifts. The Euler identity for the five columns gives the corresponding columns of

    P(t) = (C+tL)⁻¹(Lᵗ+tCᵗ).

In particular finite right regular injective dimension makes every entry a polynomial. Matrix multiplication gives ηᵗC=vᵗ, Cη=v, ηᵗJ₀=0, J₀η=0 and vᵗη=0. If α=ηᵗu≠0, multiplying the Euler identity on the left by ηᵗ gives (1+αt)vᵗP(t)=tvᵗ. Evaluating at −1/α rules out polynomial entries.

Suppose α=0. Put N=C⁻¹L and N₀=C⁻¹J₀. Direct multiplication gives N₀⁴=16ηvᵗ and N₀⁵=0. Hence N₀ is a single Jordan block and its restriction to ker vᵗ=ker N₀⁴ is a single block of size four. The operator N agrees with N₀ there, and its whole image belongs to this hyperplane since vᵗC⁻¹=ηᵗ. Its nilpotence index s is consequently four or five. In both cases im Nˢ⁻¹ is the line spanned by η. For s=5 this follows by applying N₀³ on the hyperplane. For s=4 the Jordan blocks have sizes four and one, and the hyperplane already gives the required nonzero line.

The highest coefficient of P is in degree s. It is (−1)ˢ⁻¹Nˢ⁻¹C⁻¹Cᵗ, nonzero because C is invertible. Choose a column whose degree-s coefficient is λη with λ≠0. Suppose the corresponding Iⱼ has projective dimension at most s+1. A projective generator of shift s+1 could occur only in homological degree s+1, where its multiplicity must be zero because the Euler column has degree s. Thus at internal degree s+1 the only possible terms of the resolution come from generators of shift s in homological degrees s+1 and s. Exactness at that internal degree requires an isomorphism between their sums of columns Keᵢ.

The entries in this differential between generators of identical shift belong to rad Γ. A nonzero entry from vertex i to vertex j requires i<j. Therefore there can be no target of index zero and no source of index four, since K has nonzero columns at both vertices. The vector of target multiplicities minus source multiplicities is (−1)ˢλη. Its first and last coordinates have the same nonzero sign. A positive sign forces a target at zero and a negative sign forces a source at four. This contradiction proves the bound.

In the earlier 528-dimensional family u=(6,6,0,0,0) gives s=5, hence id(A_A)≥7 even with arbitrary actions satisfying the proposition. Moving the coefficient to u=(0,2,2,0,0) or (0,0,0,2,2) gives 400-dimensional algebras with s=4 and id(A_A)≥6. The determinant of C+tL is identically one in all three examples.

## A coefficient with a different right dimension vector

We next take a right factor B of dimension vector b=(1,3,3,1,0) and a left factor U of vector u=(4,10,8,2,0). Write Y=U⊗ₖB, and take K to be an ordinary bimodule extension of Y and J in either order. The new algebra again has dimension 528. The first three power ranks of C⁻¹(J₀+ubᵗ) are 3,1,0, so P has degree three. Its degree-three coefficient in the last column is 44η. The endpoint argument gives a lower bound of five in this case. We can therefore test a right regular dimension of exactly five. The actual bimodule actions impose a stronger obstruction.

Use increasing arrows for right modules. Take B=L₀⊕E, where L₀ is the quotient of e₀Γ by the right submodule generated by s+4z, e and fh, and E has just the scalar arrow s from vertex 2 to vertex 3. The dimensions of L₀ are (1,3,2,0,0). Take U=DW, where W=H²⊕T². The module H has first two spaces of dimensions 2,1 with e and s the first and second coordinate projections. To describe T take its left dual, with exterior degrees 0,1,2 placed at vertices 3,2,1. Use all four exterior generators e,f,h,z in degree one and retain ef,eh,ez,fz as a basis in degree two. The four exterior arrows act by left wedge followed by projection, and s acts by d₀+2z∧, with d₀ the trivial-coefficient Lie differential of the presentation. All unspecified vertex spaces and arrows vanish. [Matrices and extension calculations](../../../results/gorenstein-symmetry-counterexample/fixed-degree-regular-comparisons.md)

These modules keep M₁. In the projective resolution of Mₘ, tensoring with L₀ gives dimensions (m+1)(1,3,2) and successive differential ranks m+1 and 2(m+1) for m=0,1. Indeed the exterior basis of L₀ is 1 in degree zero, f,h,z in degree one and fz,hz in degree two. The first differential projects onto the z coordinate by (m−4)I. The second maps the f,h coordinates to fz,hz by (m−4)I up to the exterior signs. The Lie differential on e,f,h has image in the ideal generated by e and fh, so it gives no further terms in these two diagonal blocks. On E the sole nonzero differential is the identity between its two spaces with their weight coefficients. Thus B⊗ᴸMₘ=0 for m=0,1. Tensor with K has the same values on these two modules as tensor with J. The lowering formula gives pd(_A M₁)=6 for either extension order. Also B⊗ᴸU=0 by the vanishing of Extⁱ(B,W) in all degrees, checked into H through degree one and T through degree three. A right module supported at vertices 0 through j has injective dimension at most j because the cokernel of its injective envelope is supported through j−1.

Both exterior factors meet every returning quadric point for the displayed direct sums. Evaluating the point resolution on E gives zero x maps and nonzero cohomology. Evaluating the right point resolution into H has a map from a two-dimensional space to a one-dimensional one and hence a nonzero kernel. Field duality gives the two tensor nonvanishings. [Point resolutions](2026-12-01-091847-nonsplit-coefficients-and-a-return-after-two-tensor-products.md#two-necessary-conditions-on-the-multiplication)

Nevertheless Ext¹ over Γᵉ vanishes between J and Y in both orders. For b′ in {L₀,E} and w in {H,T} the tensor–Hom adjunctions reduce the two groups to H¹ of

    RHom(w⊗ᴸJ,b′),        RHom(b′,RHom(Dw,J)).

The potentially contributing groups in the first case are Ext¹(w⊗J,b′) and Hom(Tor₁(w,J),b′). In the second case they are Ext¹(b′,Hom(Dw,J)) and Hom(b′,Ext¹(Dw,J)). All four vanish for each of the four pairs in the rational calculation. The truncation triangles give both asserted vanishings. By long exact sequences and the exactness of the exterior tensor over the field, these vanishings persist for arbitrary successive extensions of L₀,E and of H,T in their respective factors.

Thus J splits off K. For any returning point Yₓ, tensoring it n times with J in the derived category gives a direct summand of the corresponding iterate with K. The old iterate has cohomology Yₓ in degrees 0 and −n. The composite through its top and bottom cohomology produces a nonzero self-map of degree −n. Stabilization of all graded endomorphisms under sufficiently many tensors is necessary for finite right regular dimension. Applying the same argument to the left point proves that both regular injective dimensions are infinite. For the displayed split factors one can already see the right failure after two steps. The group Hom(E⊗J,H) has dimension two, with Tor₁(E,J)=0 and higher Ext into H zero. The two copies of H yield at least four copies of E as direct summands in the second tensor of E with K. [The two regular comparison arguments](2026-12-01-091847-nonsplit-coefficients-and-a-return-after-two-tensor-products.md#two-necessary-conditions-on-the-multiplication)

## Canonical implications

The balanced vector v puts the target upper bound five out of reach regardless of the two bimodule actions. The changed vectors b,u permit that bound in the graded Euler calculation and retain the degree-six witness. For the specified factors, even after extensions within either filtration, the two mixed first extension groups vanish. Consequently the old point summands still force both regular dimensions to be infinite.
