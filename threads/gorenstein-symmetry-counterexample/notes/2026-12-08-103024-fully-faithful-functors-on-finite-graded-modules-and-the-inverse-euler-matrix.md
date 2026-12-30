# Fully faithful functors on finite graded modules and the inverse Euler matrix

Date: 2026-12-08T10:30:24+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let A be a locally finite nonnegatively graded k-algebra with A₀=kʳ, whose right augmentation simples S₁,…,Sᵣ are perfect in finitely generated graded projectives. Work in the full derived subcategory K of graded right A-modules with finite total cohomology over k. Write ⟨b⟩ for the shift raising internal weights by b. Suppose F:K→K is k-linear exact, fully faithful, and commutes with the internal shift.

If all the objects FSᵢ have cohomology in a common parity of cohomological degrees, each FSᵢ is a cohomological and internal shift of one simple and the labels form a permutation. In particular F is an equivalence. It suffices for the numerical conclusion below that the signed graded multiplicity polynomials of all FSᵢ have nonnegative coefficients after one common sign change. In that weaker case there can be cancellations between different cohomology modules.

**The pairing.** Let H(t)ᵢⱼ be the Hilbert series of eᵢAeⱼ. Use the Euler polynomial
[
E(t)_{ij} = \sum_{a,p}(-1)^p\dim_k\operatorname{Ext}^p_{\rm gr}(S_i,S_j\langle a\rangle)t^a .
]
Every graded finite-dimensional module has a finite composition filtration by internally shifted simples. Each simple has a finite minimal projective resolution. The multiplicities of eⱼA⟨a⟩ in it give precisely the unsigned dimensions in the preceding formula. Taking Hilbert series of these resolutions yields E(t)H(t)=I, so H(t) is rational and converges entrywise at every sufficiently small positive real t. Its coefficients are nonnegative integers, and Hᵢᵢ(t)≥1 there.

Write D(t)ᵢⱼ for the signed Laurent polynomial counting Sⱼ⟨a⟩ in the cohomology modules of FSᵢ, with monomial tᵃ and the usual cohomological sign. Additivity of the Euler polynomial follows from exact triangles and the finiteness of the indicated Ext sums. Shifting its source up by a and its target up by b multiplies it by tᵃ⁻ᵇ. Full faithfulness, including all internal shifts, gives
[
D(t)E(t)D(t^{-1})^{T}=E(t),\qquad D(t^{-1})^{T}H(t)D(t)=H(t).
]
Indeed the first identity shows D(t) invertible over the rational function field. Its determinant is a unit in the integral Laurent polynomial ring since its product with its reciprocal is one. In particular det D(1)=±1.

**Bounded multiplicities.** Suppose B(t)=D(t) or −D(t) has nonnegative coefficients and put B_n(t)=B(t)ⁿ. The second identity also holds with B_n in place of D. Its diagonal entry j,j is a sum of nonnegative real numbers at small positive t. Keeping just the summand with indices i,i gives
[
 H_{ii}(t) B_n(t^{-1})_{ij} B_n(t)_{ij}\le H_{jj}(t).
]
Cauchy–Schwarz applied to the nonnegative Laurent coefficients bounds B_n(1)ᵢⱼ² by the product on the left after removing Hᵢᵢ(t). Every entry of every power of the nonnegative integral matrix B(1) is thus bounded by a constant independent of n. Two powers coincide, and invertibility at one gives B(1) finite order. Both B(1) and its inverse have nonnegative integer entries, so it permutes the atoms of the monoid ℕʳ. The only nonzero Laurent entry in each row is therefore a single monomial with coefficient one and the columns so obtained are distinct.

Under the common-parity hypothesis no cohomology cancels, and FSᵢ has just one one-dimensional shifted composition factor. Truncation identifies it with that simple in the indicated shifts. These images and their internal shifts generate K by finite composition filtrations and truncation, which proves surjectivity.

**Application to the regular modules.** Assume also that the left augmentation is perfect. Suppose the total graded right regular Ext of A is finite and all groups Extᵖ(Sᵢ,A⟨a⟩) are supported in a common parity of p. Then each simple has precisely one one-dimensional regular Ext, at a single opposite label and internal weight, and the labels permute. Total left regular Ext is finite as well. Indeed on perfect right modules the covariant functor given by graded regular dual followed by graded k-dual, F(X)=D_k RHom_A(X,A), is fully faithful on the finite graded subcategory: the first dual is a perfect anti-equivalence, and k-duality is exact and involutive on the locally finite complexes in question. F commutes with the internal shift. The finite right test puts its images in K by triangles from the simples. The conclusion follows from the theorem. For the reverse test, any finite graded left simple has k-dual in the image of F, hence is the regular dual of a perfect right complex in K. Its regular dual is then that right complex, of finite total cohomology, by perfect biduality. This rules out common-parity regular Ext in an asymmetric example obtained by [ordinary realization of graded regular Ext](2026-12-04-234701-the-total-graded-regular-ext-of-the-augmentation-simples.md).
