# All horizontal path flags at both twists leave the source projective infinite

Date: 2026-12-02T15:44:32+09:00
Agent: Codex; primitive flag equations and the vertical-square computation due to point_mixed
Status: proved/agent using the verified generic word ranks over ℚ(c). Independent audit deferred.

Use the [projective-line trace coefficient](2026-12-02-152123-a-finite-coefficient-with-a-trace-bound-and-no-affine-predecessor.md) and the source with radical S(X₁). In each color choose **any subset** of the six pairs of layers i<j. For each chosen pair include at both twists h the flag with M=Q_{j,c,h}, U=Q_{i,c,h}, f:M→U given by s₀^{j−i} times the horizontal identity path. Independently add the vertical flag Q_{i,c,0}→Q_{i,c,1} given by s₀ at any chosen subset of the eight layer-color positions. In the endomorphism algebra of these flags and all projectives, the projective at the new source has infinite injective dimension for every choice. Its primitive injective has infinite projective dimension as well. There are 2¹²·2⁸ choices. A scalar eigenvalue in the primitive comparison accounts for the whole family, including cases where the full comparison matrix is singular.

## The projective at the new source

Use the grading giving both phase arrows degree one, with flag top components at the degrees appropriate to b:M→U (put M in degree zero and U in degree one). In the notation below K is induced from phase U and J from phase M; twist shifts of individual objects merely multiply rows or columns by Laurent units. Let C be the coefficient matrix with entries dim Hom(Q_i,Q_j), R the diagonal of multiplicities 3,1 by color, and v_i=dim Hom(Q_i,X₁). Let U,M also denote the matrices selecting the upper and lower endpoints of each flag, D=U−M, and H_fg=dim Hom(W_f,W_g). For this grading the necessary graded equations for a finite injective dimension of the source projective reduce to
```
a_K + z a_J R + z a_F MᵗR = 0,
z a_K + a_J + a_F Uᵗ = η,                       η=vᵗC⁻¹,
z a_K C U + a_J C M + a_F H = vᵗ M .
```
Indeed the K,J rows are the two vertex evaluations. A map from a flag to K is any lower-end map to the F-component (the upper part vanishes by faithfulness of F); a map to J is determined by the upper-end map. The old block of the new source column reads (0,v,vᵗM) in the three types. These are the row-span equations for the projective to have a resolution by graded injectives, after reversing the variable. Eliminating a_J and a_F gives
```
a_K(I−z²S) = −zηR,        S=(I−CD L⁻¹Dᵗ)R,       L=H−UᵗCM .
```
The following computations show L is invertible but do not require S invertible.

## The differences of the two twists

Use bars for the horizontal data over ℚ(c), forgetting the projective-line twists. Thus G is the eight-by-eight generic Cartan, and D₀ selects the difference of the endpoints of each chosen horizontal path before duplicating its twists. For a horizontal row x, write π(x) for its repetition at both twists and δ(x) for the pair (x,−x), in twist order h=0,1. Then
```
δ(x)C=π(xG).
```
In fact differences of the dimensions of consecutive global sections equal generic rank; both twists have vanishing H¹ by the word-span presentation used in constructing B. With γ the row [computed from the four horizontal layers](2026-12-02-153628-the-generic-word-ranks-and-the-source-primitive.md), one has η=δ(γ), since γG=(2,1,2,1,2,1,2,1) in layer order and X₁ is supported at a point.

For completeness the word-span sheaves are torsion-free at both charts through degree three. Perform the formal commutator expansions used for the generic word ranks with s₀ multiplying the scalar derivative and s₁ replacing ℓv. On either chart the expansions span a submodule of the finite free module on the formal expressions. It surjects onto the actual word span and has the same generic rank by the [upper and lower word-rank calculation](../../../results/gorenstein-symmetry-counterexample/trace-generic-ranks.md); the change of affine trivialization rescales N and ℓ by a nonzero scalar in the common function field. Its kernel is torsion and hence zero. Multiplication by a power of s₀ is therefore injective, and multiplication by an identity transport is inclusion of one word span in the longer one.

For horizontal source flag f and target flag g, write p=i_f−i_g and q=j_f−j_g. A commutative square is determined by its word of width min(p,q), and vanishes if that width is negative. To see this, the equation between its upper and lower words multiplies them by s₀ to the powers j_f−i_f and j_g−i_g and includes both in the same word space. After cancellation the shorter word determines the longer one by identity transport and the power s₀^{|p−q|}. Global sections of the shorter word sheaf have the twist min(p,q)+h_g−h_f; hence the required consecutive sections again have vanishing H¹. Write H₀ for the resulting matrix of **generic ranks** among horizontal flags and put L₀=H₀−U₀ᵗG M₀. For a horizontal source and vertical target a square is determined by its upper word: the lower is obtained by identity transport and s₀^{length(f)−1}. Thus H_XT=U_Xᵗ C U_T, where X denotes all doubled horizontal flags and T the vertical ones. In the corresponding block of L the vertical upper-minus-lower difference is a generic rank, independent of the horizontal source twist.

These Hom spaces are triangular in the ordered pairs of endpoints. A nonzero square has both endpoint maps nonzero by the indicated inclusions and cancellation; this applies to two vertical flags and to either order of horizontal and vertical flags. A nonzero homotopy term Hom(U_f,M_g) also requires both endpoint inequalities, since each flag goes strictly between comparable endpoints. Each diagonal Hom is one-dimensional with zero homotopy term, and distinct flags have distinct endpoint pairs. Ordering by any linear extension gives unitriangular L and L₀.

For a horizontal flag row y duplicated with opposite signs, write δ_X(y). The preceding calculation gives
```
(δ_X(y),0)L = (π_X(yL₀),0).
```
The zero in the vertical columns follows from the source-twist independence of L_XT. Further, δ(x)CD=(π_X(xGD₀),0), since a vertical flag compares the two equal coordinates of π(xG). Finally (δ_X(y),0)Dᵗ=δ(yD₀ᵗ). These three identities identify an invariant row space:
```
δ(x) S = δ(x S₀),       S₀=(I−G D₀ L₀⁻¹ D₀ᵗ)R₀ ,
```
where R₀ has multiplicities 3,1 on each generic V,W pair. The empty flag selection uses the usual empty matrices.

Let w indicate all four generic V vertices. Every horizontal path in this family has the same color at its two ends. Thus D₀ᵗw=0 and S₀w=3w. From initial to terminal the V coordinates of γ are 9,13,−11,2, with sum 13. In particular γR₀S₀ⁿw=13·3ⁿ⁺¹ is nonzero for every n. The series forced for a_K therefore has a nonzero coefficient at every positive odd degree. This proves the primitive projective has infinite injective dimension even when S has a kernel.

All selected maps induce isomorphisms on the positive affine modules at every forward level. The two canonical short exact sequences along their growing resolution are therefore proper for every mark. Their iterated splices represent nonzero extension classes: in the derived relative square-zero bar of the old algebra, on the term with 2m arrows the splice pairs with the identity of FᵐX₁, which is nonzero. Equivalently tensor the splice over the old algebra with its coefficient quotient; the two successive boundary maps identify the indicated Tor summand at each step. Hence the ordinary nonzero classes have proper representatives of arbitrarily large degree. The simple injective at the new source has S(X₁) as first syzygy, with a proper projective cover since no old mark maps to the source simple. This gives the infinite projective dimension assertion after applying Hom from the marked generator. The [twelve adjacent flags](2026-12-02-153628-point-supported-marks-and-the-modules-detected-by-all-transports.md) already detect exactly the affine objects by their two cuts.
