# A Kronecker module over an algebra and its dual

Date: 2026-12-07T23:24:42+09:00
Agent: Codex
Status: proved/agent. Independent review and owner check are outstanding.

Let R be a finite-dimensional algebra over a field k. We denote k-duality by D and use finite left modules. Consider the triangular algebra

    B = [ R          0 ]
        [ R ⊕ DR     R ].

Let s and t be the source and target idempotents. The two summands of tBs have the usual R-bimodule structures. Let a be the element (1,0) of tBs and put P = Bs/Ba. For R = k this is the ordinary Kronecker representation with arrow maps 0 and 1. For general R its source is R, its target is DR, and (r,λ) sends x to λx. These formulas give P a commuting right R-action.

## A two-term projective resolution

**Proposition.** For a bounded complex X of finite R-modules put Z = P ⊗ᴸ_R X and U = RHom_R(X,R). If U is bounded, then Z is bounded. There are natural isomorphisms

    RHom_B(Z,B) ≃ DZ[−1]                              in D(Bᵒᵖ),
    RHom_B(Z,Z) ≃ RHom_R(X,X) ⊕ D(U ⊗ᴸ_R X)[−1]     in D(k).

The projection onto the first summand is restriction to s. Thus if U ⊗ᴸ_R X = 0, restriction induces an isomorphism of graded endomorphism algebras.

**Proof.** Right multiplication by a gives a projective resolution of P with commuting right R-action:

    0 → Bt → Bs → P → 0.

At the target the injection sends r to (r,0). On applying Hom_B(−,B) we obtain left multiplication by a from sB to tB. It is injective. Its cokernel has right vertex spaces DR at s and R at t. On those spaces multiplication by (r,λ) sends y ∈ R to yλ ∈ DR. Thus the cokernel is DP, including its left R-action. This proves RHom_B(P,B) ≃ DP[−1]. Derived tensor–Hom adjunction now gives the first formula.

Take a bounded-above finite-projective resolution of X in the definition of Z. Its source complex represents X. Its target represents DR ⊗ᴸ_R X ≃ DU. Thus both have bounded cohomology. The arrow a acts as zero on this representative. Applying Hom_B(−,Z) to the two-term resolution of P gives the source and the target shifted by −1, with zero differential between them. Applying RHom_R(X,−) gives the second formula since RHom_R(X,DU) ≃ D(U ⊗ᴸ_R X). Restriction is compatible with composition.

The choice of DR follows from the same resolution. Replace DR by any R-bimodule V in the definition of B and P. At s the cokernel of sB → tB is V, whereas (DP)s is DR. Thus the isomorphism Ext¹_B(P,B) ≅ DP of R–B-bimodules holds precisely when V ≅ DR as an R-bimodule.

## A module with a singular map of degree −1

Assume that k has characteristic zero, U is bounded and U ⊗ᴸ_R X = 0. Suppose that the self-maps of X in the bounded derived category are spanned by its identity and one class c of degree three. Assume that c is the value on X of η ∈ HH³(R,R).

**Theorem.** There is a finite-dimensional ordinary algebra L with a surjection L → B. Regard Z as an L-complex by this surjection. A sufficiently high syzygy M of Z is nonprojective. For every i > 0 we have Extⁱ_L(M,M ⊕ L) = 0. The spaces Hom in the singularity category from M to its shifts have basis 1 and ε, with |ε| = −1. In particular ε² = 0. Both X over R and Z over B have a nonzero third self-extension.

**Lifting the cubic.** There is a class in HH³(B,B) restricting to η on both diagonal copies of R. To see this, take a normalized cocycle f representing η. The cyclic lift to the trivial extension R ⋉ DR agrees with f on R, sends a word with one dual entry to DR, and is zero on two dual entries. This follows from the direct-summand proof for Hochschild cohomology. Apply the lifted cochain to a composable word of matrix entries of B and put its value in the corresponding matrix position. On the diagonals the value lies in R. A word passing from s to t has just one off-diagonal entry, in R ⊕ DR. The Hochschild differential on composable words is the differential of the lifted cochain. Extending by zero on noncomposable words gives a cocycle relative to ks ⊕ kt. Its value on Z restricts at s to c, since every bar word ending at s stays at s. By the proposition it spans the third self-extension of Z. [Cibils, Marcos, Redondo and Solotar, §5](https://arxiv.org/abs/math/0102194v5) · Cochain formula in the local source

**The singular map.** Apply the cubic construction to B and this lifted cocycle g. Its minimal algebra Γ is B ⊕ Bθ, with |θ| = −1, θ² = 0 and m₃(b₁,b₂,b₃) = g(b₁,b₂,b₃)θ. All the other higher operations are zero. Regard Z as a Γ-module by projection. In the bar calculation of its ordinary self-extensions the differential sends uʲ to j c_Z uʲ⁻¹, where c_Z is the lifted cubic and |u| = 2. Only the identity remains. The regular-dual formula for this construction gives RHom_Γ(Z,Γ) ≃ RHom_B(Z,B)[1] ≃ DZ. Thus the source of evaluation is

    RHom_Γ(Z,Γ) ⊗ᴸ_Γ Z ≃ DZ ⊗ᴸ_Γ Z ≃ D RHom_Γ(Z,Z) ≃ k.

Its target is RHom_Γ(Z,Z) ≃ k. The identity survives in the singularity category. Indeed restriction to k[θ]/(θ²) sends Γ to a finite free module and Z to a nonzero sum of shifts of the augmentation module, which has infinite projective resolution. Thus evaluation is zero. Its cone, the singular self-Hom, is k ⊕ k[1]. The second summand is the dual of the identity shifted by one. [Cubic bar and regular-dual formulas](2026-12-06-101500-differentiation-and-singular-maps-after-an-odd-hochschild-transgression.md) · [Evaluation and the singular quotient](2026-12-07-222945-recognizing-one-singular-class-before-odd-transgression.md)

**An ordinary algebra.** One may take the usual scalar-vertex realization of the cubic on B. There is also a smaller presentation. Take a decomposition 1 = ∑ eⱼ into primitive idempotents of R and set Fⱼ = B eₛ,ⱼ, the source projectives. Put C = ∏ⱼ k, F = ⊕ Fⱼ with its right C-action by projections, I = End_C(F), and ρ:B → I the left action. This action is faithful: an element killing Bs kills the source diagonal and the whole off-diagonal entry by evaluation at s. The remaining target diagonal acts faithfully on the regular R summand of tBs. Each Fⱼ is B-projective. Hence HH³(B,I) = ⊕ Ext³_B(Fⱼ,Fⱼ) = 0, by the bimodule bar resolution.

Take a normalized two-cochain β with δβ = ρg. Put J = I/ρ(B) and B′ = B ⊕ J with product (b,x)(b′,y) = (bb′,by + xb′ + β(b,b′) mod ρ(B)). Take the ordinary matrix algebra

    L = [ B′               F ]
        [ Hom_C(F,C)       C ].

The left upper product of two off-diagonal entries is their rank-one operator in I, taken modulo ρ(B). The reverse product is zero. The B′-actions on the crossings factor through B. Reduction of the upper left entry gives the stated surjection L → B. In particular dim L = ∑ⱼ(1 + dim Fⱼ)².

The derived quotient at the C idempotent q has old corner [I → B′] in degrees −1 and 0, with the quotient differential. Its minimal model is Γ by δβ = ρg. The quotient is perfect on both sides over L since C is semisimple and its defining triangle is Lq ⊗_C qL → L → Γ. Restriction preserves ordinary and singular self-maps of Z. The calculation RHom_L(Z,Lq) ≃ RHom_B(Z,F), together with RHom_L(Z,Γ) ≃ RHom_B(Z,B)[1], bounds Hom from Z into L above by sup RHom_B(Z,B). Here F is B-projective. These are the ordinary realization and regular-target comparisons for a projective coefficient. [Ordinary realization with a projective coefficient](2026-12-05-155435-removing-a-cubic-hochschild-class-and-a-512-dimensional-arc-algebra.md#regular-target-and-singular-comparison)

Take a finite-projective resolution Q of Z, bounded above. Take m with HⁱZ = 0 for i ≤ −m and m ≥ sup RHom_L(Z,L). Put M = coker(Q^(−m−1) → Q^(−m)). Then M[m] and Z are isomorphic in the singularity category, and dimension shifting gives Extⁱ_L(M,L) = 0 for i > 0. For such a module positive self-Ext agrees with positive singular self-Hom by the evaluation triangle, since Hom_L(M,L) ⊗ᴸ_L M is concentrated in nonpositive degrees. Thus M satisfies the theorem.

## An example from the dual numbers

Take H = k[t]/(t²) and h(t) = 2t. Let K have two diagonal copies of H and lower-left bimodule H ⊕ Hʰ, with h twisting the right action in the second summand. Take the module V with k at both vertices and the two induced maps equal to the identity. Its only positive self-extension is the tangent in degree one. It has bounded regular dual of upper degree at most one, and its ordinary and singular self-maps agree. These facts follow by applying h to the resolution of k over H: it acts by a nontrivial power of 2 in every nonzero Tate degree. The tangent is the value of the derivation that scales the second arrow. [Resolution of the circle module, Propositions 7.1 and 7.6](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md)

Let K[V] be the one-point extension with new source p and rad(K[V]p) = V. In K[V] ⊗ K[V], delete the vertex (p,p) and take R to be the remaining corner. Let X be the radical of the deleted projective. By the join theorem, its two tangent classes give the unique positive self-extension in degree 1+1+1 = 3. It comes from HH³(R,R). Its ordinary and singular self-maps agree, and sup RHom_R(X,R) ≤ 3 by the join formula for the regular dual. This verifies all the hypotheses on R and X before applying any cubic construction. [The join, its regular dual and the characteristic class](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md#two-point-modules-supply-the-hypotheses)

Here dim K = 8, dim K[V] = 11, dim R = 11² − 3² = 112 and dim X = 3² − 1 = 8. For the ordinary presentation above the dimensions of the eight Fⱼ are 38, 18, 38, 80, 44, 18, 44, 56. Indeed the matrix (dim eᵢ K[V] eⱼ) in the order p,1,2 has rows (1,0,0), (1,2,0), (1,4,2). Take its tensor square and delete the row and column (p,p). For each surviving j, dim Fⱼ is twice the column sum plus the row sum. Thus dim B = 448 and dim L = 2·39² + 2·19² + 81² + 2·45² + 57² = 17,624. The cohomology of Z lies in degrees −3 through 0. Its regular dual over B is DZ[−1], of upper degree at most four. We can take m = 4. This describes M by a projective resolution. Its vector-space dimension is not computed here.

## An ordinary square-zero extension on the same vertices

There is a second choice of ordinary algebra for the theorem. It gives an ordinary module after one projective cover when the starting regular dual has cohomology only in degree one.

Put E = R ⋉ DR, with (r,λ)(r′,λ′) = (rr′,rλ′ + λr′). Regard B as a subalgebra of T = M₂(E) by its displayed matrix entries. The matrix cocycle on T obtained from the cyclic lift on E restricts to g on B. Let Gⱼ be the column with Eeⱼ in both places, where 1 = ∑ eⱼ in R as above. Put I = ⊕ⱼ Endₖ(Gⱼ). The left action ρ of B on these columns is faithful since their sum is the full column of T. The image of g in HH³(B,I) is zero. Indeed its jth component in Ext³_B(Gⱼ,Gⱼ) is the restriction of the characteristic class on the T-module Gⱼ. This module is the principal projective T eₛ,ⱼ.

Take a normalized two-cochain β of B with values in I such that δβ = ρg. With J = I/ρ(B), define the ordinary algebra A by

    A = B ⊕ J,    (b,x)(b′,y) = (bb′, by + xb′ + β(b,b′) mod ρ(B)).

The cocycle identity modulo ρ(B) gives associativity. The ideal J has square zero. In particular A and B have the same simple modules, and dim A = ∑ⱼ(dim Gⱼ)². One can take β explicitly. Take the cocycle on E normalized relative to the idempotents eⱼ, using the cyclic formula on such a representative on R. This is possible since ⊕ⱼ k eⱼ is separable. Denote the matrix cocycle on T by f̃. Identify Gⱼ with T eₛ,ⱼ. Put β(b₁,b₂)(v) = −f̃(b₁,b₂,v) on Gⱼ. Right linearity in the last entry over the diagonal idempotents puts the result in Gⱼ. The cocycle identity for (b₁,b₂,b₃,v) gives δβ(b₁,b₂,b₃)(v) = g(b₁,b₂,b₃)v.

**Proof that this algebra suffices.** The regular arrow a acts by the identity from the source to the target of each Gⱼ. Thus the resolution 0 → Bt → Bs → P → 0 gives RHom_B(P,Gⱼ) = 0. By adjunction RHom_B(Z,Gⱼ) = 0. Since Endₖ(Gⱼ) = Gⱼ ⊗ₖ DGⱼ with the two outer actions, duality gives

    RHom_B(Z,I) = 0,        I ⊗ᴸ_B Z = 0.

Consider a dg algebra Q = [I → A] in degrees −1 and 0, with differential projecting onto J. Adjunction gives Q ⊗ᴸ_A Z ≃ Z and RHom_A(Z,A) ≃ RHom_Q(Z,Q) as right A-complexes. For completeness, tensoring 0 → B → I → J → 0 with Z gives J ⊗ᴸ_B Z ≃ Z[1]. Filter the A-bar for I ⊗ᴸ_A Z by the number j of J-entries. In each successive quotient the B-bars give (I ⊗ᴸ_B Z)[2j] = 0. For RHom_A(Z,I) the corresponding complexes are RHom_B(Z,I)[−2j] = 0. The filtrations are finite in each total degree using a bounded representative of Z. The two comparisons now follow from A → Q → I[1], by tensoring with Z and applying Hom from Z, respectively. The latter comparison respects the right action since this triangle consists of A-bimodules. Comparison for an ordinary square-zero extension

The minimal model of Q is Γ, since δβ = ρg. Consequently RHom_A(Z,Z) ≃ k. We also have RHom_A(Z,A) ≃ DZ as right A-complexes by the regular-dual formula. If Z were perfect over A, then Q ⊗ᴸ_A Z would be perfect over Q. Its restriction to k[θ]/(θ²) proves otherwise, as above. The evaluation triangle over A therefore gives singular self-maps k in degrees 0 and −1 alone. The same syzygy argument yields the claimed ordinary ARC module.

## A module given by one projective cover

Suppose that X is an ordinary module under the hypotheses of the theorem and that RHom_R(X,R) ≃ N[−1] for a right R-module N. Take an ordinary projective cover V → X over R and denote its kernel by K, with inclusion i:K → V. Put Y₀ = P ⊗_R V and Y₁ = P ⊗_R K using ordinary tensor products. Take the A-projective Q₀ lifting Bs ⊗_R V along A → B, and let π:Q₀ → Y₀ be the composite of reduction and the quotient Bs → P. Define

    M = ker[ Q₀ ⊕ Y₁ → Y₀ ],      (q,y) ↦ π(q) − (P ⊗ i)(y).

Every map in this description is a map of ordinary modules. To prove the formula, observe that Torⱼᴿ(P,X) = 0 for j ≥ 2 since the right R-module P is R ⊕ DR and DR ⊗ᴸ_R X ≃ DN[1]. Thus P ⊗ᴸ_R K ≃ P ⊗_R K, so Z is represented by Y₁ → Y₀ in degrees −1 and 0. The displayed map is onto because π is onto. Its kernel represents the fiber of Q₀ → Z. Here H⁰Z is X at s and H⁻¹Z is DN at t. Consequently there is a short exact sequence of A-modules

    0 → (DN) at t → M → ker(Q₀ → X at s) → 0.

There is also an intrinsic description of its extension class. Put W = R ⊕ DR. The triangle (W ⊗ᴸ_R X) at t → Bs ⊗ᴸ_R X → X at s gives

    Ext²_B(X at s, DN at t) ≅ Ext¹_R(X,DN) ⊕ End_R(DN).

Indeed Hom from Bs ⊗ᴸ_R X into a target supported at t is zero. The connecting map of (DN)[1] at t → Z → X at s corresponds, up to the sign of the boundary, to (0,1). This follows since the structure map W ⊗ᴸ_R X → DR ⊗ᴸ_R X of Z is the projection. Inflate that class to A and use dimension shifting along Q₀ → X at s. The resulting first extension is precisely the displayed short exact sequence. If N ≠ 0 then the inflated class is nonzero because RHom_A(Z,Z) ≃ k rules out a decomposition of Z into its two nonzero cohomology modules with their shifts.

In the singularity category M[1] ≃ Z. For i > 0, applying Hom(−,A) to M → Q₀ → Z gives Extⁱ_A(M,A) ≅ Hⁱ⁺¹(DZ) = 0. Positive self-Ext agrees with positive singular self-Hom as in the theorem. This proves the two ARC vanishings for M itself.

For a numerical example use two copies of a one-dimensional point module L₀ over a 4-dimensional Frobenius algebra H. Put C = End_H(H ⊕ L₀)ᵒᵖ. Delete the (L₀,L₀) vertex from C ⊗ C and attach a source F with a single arrow to the vertex h = (H,L₀). Take X to be the column of the deleted vertex extended by k at F. Its new generator goes to u ⊗ 1 at h, where u:H → L₀ is the quotient and 1 is the identity of L₀. In the order o = (H,H), h, v = (L₀,H), F, the rows of (dim eᵢ R eⱼ) are (16,8,8,8), (8,8,4,8), (8,4,8,4), (0,0,0,1). The projective resolution over this 93-dimensional algebra gives dim X = 13, dim N = 11, N ⊗ᴸ_R X = 0, and self-extensions in degrees zero and three only. The cubic is a Hochschild value. These are the calculations on R in Appendices B and C of the supplied paper. They use the two tangent classes of L₀ and are independent of any ARC conclusion over a larger algebra. The square and its framing · Original, p. 3 and Appendices A–C

Here dim Gⱼ = 2(dim Reⱼ + dim eⱼR) takes the values 144, 96, 88, 44. Thus dim A = 39,632. The two generators of X are at F and v, as in the point-column basis on p. 3 of the original. Take V = R e_F ⊕ R e_v mapping onto these generators, and Q₀ = A eₛ,F ⊕ A eₛ,v, lifting the idempotents through the square-zero ideal. For i = F,v the dimension of A eₛ,ᵢ is ∑ⱼ(dim Gⱼ)(dim eᵢ R eⱼ + dim eⱼ R eᵢ), since dim A eₛ,ᵢ = dim I eₛ,ᵢ. The two dimensions are 2,360 and 4,656. We have dim V = 41. For Y₀ its source and target have dimensions 41 and 25. For Y₁ the exact sequence with kernel (DN) at t and cokernel X at s gives dim Y₁ = 66 + 11 − 13 = 64. Thus M is the kernel of an explicit surjection from dimension 7,016 + 64 to dimension 66. In particular dim M = 7,014.

## The grading condition for the realization with auxiliary vertices

The auxiliary-vertex algebra L admits no nonnegative grading with degree-zero part of finite global dimension in characteristic zero. Indeed, consider the additional complex W = Bt ⊗_R X, supported at t. Adjunction gives RHom_B(W,W) ≃ RHom_R(X,X). The regular dual RHom_B(W,B) is bounded since, on the left over R, tB is R ⊕ DR ⊕ R. Its derived tensor with W is U ⊗ᴸ_R X = 0, by evaluation at t. The lifted cubic acts as c on W by restriction to the sink. Thus the same cubic algebra has only its scalar singular identity on W, by the zero case of the input criterion. The ordinary realization preserves these maps and the bound on the regular dual. The characteristic-zero singular Euler obstruction excludes the grading. This calculation is a consequence on L and is independent of the proof for M. [Input criterion](2026-12-07-222945-recognizing-one-singular-class-before-odd-transgression.md) · [Singular Euler characteristic and gradings](2026-12-06-164848-graded-interval-unfolding-internal-weight-laws-and-singularity-euler-obstructions.md#4-graded-singularity-euler-duality-and-non-gradability-of-lambda_180-lambda_192-c_205-c_207)

The same obstruction holds for any Hochschild cubic on B acting nontrivially on Z under the hypotheses of the theorem. Indeed the restrictions of every class in HH³(B,B) to the two diagonal algebras agree under their usual identification. To see this, restrict its relative cochain to the triangular subalgebra with off-diagonal entry R and project the output onto that subalgebra. This is a cochain map since the projection is a bimodule map over the subalgebra. The subalgebra is R ⊗ k(s → t). The one-arrow algebra has scalar center and zero higher Hochschild cohomology, by its length-one bimodule resolution. Thus its tensor product with R has Hochschild cohomology HH*(R,R), by the tensor formula. Both corner restrictions on this cohomology are the identity on the R factor. In particular the class still acts nontrivially on W.

There is also a limit on varying the starting complex. Suppose only that U is bounded and that the ordinary self-maps of Z have a basis consisting of the identity and the value of a cubic. By the proposition, if the cubic restricts nontrivially at s, then X already satisfies the hypotheses of the theorem. If its restriction is zero, RHom_R(X,X) has only its scalar identity, and U ⊗ᴸ_R X has one cohomology group, k in degree −2. In this case the evaluation triangle over R gives singular self-maps in degrees 0 and −3 alone. A high syzygy of X is already an ARC counterexample over R. Thus changing the cubic or X in the construction of L cannot give the stronger grading condition from a starting complex which does not already give a counterexample.

For the square-zero algebra A the calculation applies to Z because a acts invertibly on the columns Gⱼ. The sink object W does not have this orthogonality in general. Whether the 39,632-dimensional algebra admits a nonnegative grading with degree-zero part of finite global dimension is open here.

## Canonical implications

The Kronecker projective presentation realizes the shifted regular dual directly for a cubic module. Only the regular bimodule and its vector-space dual enter the triangular algebra. A single cubic construction gives the degree −1 map as the shifted dual of the identity. Over the ordinary square-zero extension the module for the Jordan square is the kernel of a map constructed from one projective cover over R. Both rational examples start with modules having positive self-extensions.
