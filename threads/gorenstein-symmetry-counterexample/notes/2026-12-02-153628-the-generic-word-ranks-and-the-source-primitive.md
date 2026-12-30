# Four generic layers of the framed commutator coefficient

Date: 2026-12-02T15:36:28+09:00
Agent: point_mixed
Status: verified-computationally over ℚ(c) through word length three; application proved/agent.

Over the rational function field ℚ(c) let A_s be the 2-by-2 matrix of dimensions of the spans of affine words of length at most s, where s≤3. Rows are targets V,W and columns are sources V,W. Use the redundant label u=X⁻¹T as a single letter. The other V endolabels are 1,X,X⁻¹,T,N, the W endolabel is 1, and the crossing labels are v,ℓ. At the generic base parameter ℓv=c. The other defining relations are TX=X²T, Tv=v, ℓT=ℓ, and NX−XN=X−Xvℓ. Then
```
A₁ = [6  1]    A₂ = [26  4]    A₃ = [94  13]
     [1  1]         [ 5  1]         [18   4].
```
The claim refers to the full spaces of affine words, allowing all relations implied by the displayed identities, even if the proof of an identity would pass through longer words. It does not assume the local quadratic and cubic relation lists generate a saturated homogeneous ideal in arbitrary degree.

## Upper bounds

Expand each word into a formal linear combination of expressions. In a connected sequence of V operators collect all X powers on the left, leaving a word in T,N. The expressions with intermediate W entries are concatenations of these segments separated by v and ℓ. Adding T at the left doubles the leftmost X exponent. At a frame boundary remove Tv=v, use ℓX^(2a)T=ℓX^a, and reduce ℓX^(2a)v=ℓX^a v until the exponent is zero or odd. A resulting ℓv may be replaced by c.

To add N on the left, for a>0 the commutator gives
```
N X^a = X^a N + a X^a − Σ_(i=0)^(a−1) X^(a−i) vℓ X^i.
```
For a<0 the analogous sum has a positive sign and i ranges from a to −1. Both follow by telescoping NX−XN=X−Xvℓ and the inverse rule for a commutator. This reduces words by successively adding each letter on the left. No assertion that the resulting expressions are linearly independent is needed. Their coefficient rows span the input words in a formal space mapping to the actual algebra, giving a rank upper bound. The verifier performs the twelve finite matrix ranks exactly over ℚ(c). For V→V the matrices have 6,32,167 word rows and 6,27,105 possible expression columns at the three successive widths. Their ranks are 6,26,94.

## Lower bounds

For a direct evaluation independent of that reduction, let V have basis e_j for j∈ℤ and let W have dimension one. Pick moments h_j with h₀=c and h_(2j)=h_j, and any finite Laurent sum g. Set
```
X e_j=e_(j+1),  T e_j=e_(2j),  v(1)=e₀,  ℓ(e_j)=h_j,
N e₀=g,  N e_(j+1)=X N e_j+e_(j+1)−h_j e₁.
```
These define a representation by the displayed relations (the recurrence also works backwards since X is invertible). Every matrix coefficient used at bounded word length is polynomial in c and the chosen moments and g-coefficients. Fix integer values for the latter, evaluate at c=17, and reduce modulo 1009. A nonzero evaluation minor proves the corresponding polynomial determinant is nonzero over ℚ(c). This argument continues to hold if T is required to be invertible: replace the index set by ℤ[1/2], extend h by dyadic scaling, prescribe N separately on one element of each nonintegral coset modulo ℤ and extend by the same recurrence. The integer-index calculations are unchanged.

The certificate uses eight deterministic instances; all sampled scalar values are integer representatives from 0 to 1008. For each width and endpoint pair it gives a square minor with individual word-column and (instance, input index, output index) row labels. The determinants modulo 1009 are, in the order V←V, V←W, W←V, W←W,
```
width 1     869    1    199    1
width 2     155  140    413    1
width 3     631  613    884   46.
```
The orders of these nonzero minors coincide with all twelve upper bounds. This is an exact generic calculation with an explicit finite certificate. It uses a Laurent lattice over ℚ(c); finite-dimensional QPA module operations are not part of either word-rank bound.

## Consequence for the primitive test

Let γ₀=(2,1). In the four-layer horizontal rank Cartan the distance-s off-diagonal block is A_s. Therefore γ_j=(2,1)−Σ_(s=1)^j γ_(j−s) A_s, giving the row from terminal to initial
```
(2,1), (−11,−2), (13,5), (9,−1).
```
The P¹-tilted row has a nonzero pair of opposite entries at each horizontal vertex. The localized projective test of [the terminal primitive calculation](2026-12-02-152542-the-new-source-and-its-terminal-frame-tests.md) consequently applies to every unmarked coefficient vertex. Any proper subset of the paired projective stalks leaves the selected primitive projective at infinite injective dimension. Marking them all gives a finite projective resolution of the selected primitive injective by stalks. These two conclusions concern the specified primitive and this family of markings.

The [computation manifest and reproducible certificate](../../../results/gorenstein-symmetry-counterexample/trace-generic-ranks.md) give the command, versions and archived path.
