# Adding the universal projective extension to the terminal interval family

Date: 2026-12-02T03:50:42+09:00
Agent: Codex finite_side and /root
Status: proved/agent. Independent audit and owner check pending.

Let R be the rational 336-dimensional algebra, let S=S₄ be its terminal right simple, and let U=DT₄. Write V for the universal middle term of dimension 162, W₆ for the syzygy of the dual of the six-dimensional module, and W(ℓ) for the syzygy obtained from a line ℓ of nonzero comparison classes. Each W(ℓ) has dimension 22. For a finite set of lines take G containing R,S,V and all W(ℓ), with W₆ and U independently optional. Both regular injective dimensions of End_R(G) are infinite. The [parameter family and universal extension of U](2026-12-02-034609-regular-dimensions-for-all-lines-of-terminal-interval-extensions.md) supply the notation and finite inputs.

The addition of V retains the successful local construction when W₆ is omitted and a single line is used. Indeed the kernel of W(ℓ)→U is P₄⁴, while Ext¹_R(V,R)=0. Thus the Hom sequence stays exact at V as well. For G=R⊕S⊕U⊕W(ℓ)⊕V the projective at U still has injective dimension two by the [one-step resolution over the other summands](2026-12-02-034129-two-independent-returns-resolve-the-projective-at-the-last-interval.md). This algebra has dimension 1821 and Cartan determinant 15.

## The universal middle term is absolutely indecomposable

From 0→L→V→U→0, with L=P₁⊕P₄⁶ projective, pull back along a projective cover of U. The pullback is projective, its map onto V has kernel ΩU, and consequently ΩV is stably isomorphic to ΩU. The [trace form for ΩU](../../../results/gorenstein-symmetry-counterexample/interval-bridges.md) has rank one in an endomorphism algebra of dimension 41. Thus ΩU is absolutely indecomposable, with local stable endomorphism ring.

For clarity Ω induces an isomorphism from the stable endomorphism ring of V to that of ΩV. For any map on ΩV, its composite into the projective cover of V extends over the cover since Ext¹_R(V,R)=0, and hence descends to an endomorphism of V. For injectivity, suppose the induced syzygy map factors through a projective. Extend the first map of this factorization over the cover using the same Ext vanishing. Subtract the resulting lift, so the remaining lift is zero on ΩV and descends to a map from V into its cover. This factors the original endomorphism through a projective. The stable ring is therefore local. No old projective P_i is a summand of V. The rational split tests persist under field extension since splitting off the absolutely indecomposable P_i requires a nonzero scalar in the composites Hom(P_i,V)⊗Hom(V,P_i)→End(P_i)/rad. Two nonprojective summands of V would give complementary nonzero idempotents in its stable ring. This proves absolute indecomposability and justifies treating V as a single primitive label in the Cartan test.

## The matrix with an arbitrary number of lines

Index sources and targets by P₀,…,P₄,S,U,W₆,W(ℓ),V. The new Hom column at V above its diagonal is (2,13,35,63,49,32,0,143,143). The new row before its diagonal is (80,152,132,62,12,6,7,62,55). The diagonal entry is 231 by applying Hom_R(V,−) to the universal extension sequence. In particular adjoining V changes the old rows at all five vertices. Every coefficient twist fixes the isomorphism class of V by uniqueness of the minimal universal extension, so the mixed Hom dimensions are independent of the line. The Hom dimension between distinct lines is 36 and the diagonal dimension at a line is 37.

Let n be the number of distinct lines, C their full Cartan matrix, A₀ the fixed-label block, b the common column into one line and c its common row out of the lines. The block on the n lines is I_n+36·1·1ᵀ. On the differences between line coordinates the action is the identity. On the fixed coordinates and a common line coordinate the remaining matrix is

    [ A₀   nb     ]
    [ c    1+36n  ].

It gives the determinant by direct restriction and computes the old entries of C⁻¹Cᵀ by solving with right-hand sides from A₀ᵀ and bᵀ. For n=0 the extra last coordinate contributes determinant one. The formulas are independent of including U.

| W₆ | det C | Entry (0,0) of C⁻¹Cᵀ | Entry (0,1) when needed |
|---|---:|---:|---:|
| included | −13 | 315/13 | |
| omitted | 43−28n | 9(36n−37)/(28n−43) | 5(300n−287)/(28n−43) |

In the second row, if both entries were integers the odd denominator 28n−43 would divide both 4608 and 24320 by eliminating n. Their gcd is 256. No odd divisor of 256 is congruent to 13 modulo 28. Thus C⁻¹Cᵀ is nonintegral in every case. The matrices C⁻¹Cᵀ and (Cᵀ)⁻¹C have determinant one and are inverses. Finite regular injective dimension on either side would make both integral. This proves the assertion for every finite set of lines. The [verifier and machine certificate](../../../results/gorenstein-symmetry-counterexample/terminal-interval-comparisons.md) record the fixed blocks and rational formulas.
