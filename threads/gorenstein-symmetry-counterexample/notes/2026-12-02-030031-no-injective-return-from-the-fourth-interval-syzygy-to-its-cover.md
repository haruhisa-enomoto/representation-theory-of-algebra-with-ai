# The inclusion of the fourth interval syzygy excludes finite left regular dimension

Date: 2026-12-02T03:00:31+09:00
Agent: Codex finite_side, with /root on the monomorphism formulation
Status: proved/agent, with the finite QPA and integer computations verified-computationally over ℚ. Independent audit and owner check pending.

Let R be the rational 336-dimensional algebra. In mod-R put Pᵢ=eᵢR, S=S₄, V=DT₄ with its s-arrow the identity, and K=ker(P₃→V). Write i:K→P₃ for the inclusion. Inside End_R(R⊕S⊕K) take any unital rational subalgebra A containing the seven object idempotents, all maps out of the five old projectives, and i. Then id(_A A)=∞. This conclusion does not require finite-dimensional parameter spaces of return maps to have monomial bases, and the new diagonal and intervertex maps can vary. More generally it suffices that A contain any monomorphism K→P₃. Postcomposition with i identifies End_R(K) with Hom_R(K,P₃): it is injective and both spaces have dimension 41. Thus any monomorphism equals i after an automorphism of K. Conjugating on the K summand takes the given category to one containing i and preserves all full old rows. The [endpoint Hom spaces and indecomposability calculation](../../../results/gorenstein-symmetry-counterexample/interval-bridges.md) give these two dimensions.

Use the ordinary composition endomorphism algebra, so the subcategory Cartan matrix C records maps from the row object to the column object. The five projectives of R are pairwise nonisomorphic, and S,K are distinct absolutely indecomposable nonprojective modules. A subalgebra of the local endomorphism ring of K containing its identity still has residue field Q and nilpotent radical. The seven objects therefore give the primitive types throughout the argument.

## What closure under composition forces

Write the lower rows of C as (u,1,c) and (b,f,d), where u,b have five entries in order 0 to 4. The first five rows and the upper bounds on all entries come from the full endomorphism algebra. The given i supplies lower bounds by allowing every map P₃→Y after it. In particular

```
0 ≤ u ≤ (8,20,20,10,2),
(30,50,35,13,2) ≤ b ≤ (43,91,85,41,8),
0 ≤ c ≤ 10,    0 ≤ f ≤ 4,    13 ≤ d ≤ 41.
```

Four further restrictions use the maps themselves.

1. Composing with the injection i gives c≤u₃.
2. If u₄=2, all maps S→P₄ occur. They generate the entire row u=(8,20,20,10,2) by postcomposition with old maps.
3. A map P₃→P₀ acts with rank eight from the ten-dimensional Hom(S,P₃). Consequently u₀≥u₃−2.
4. At each j form Eⱼ=Hom(K,Pⱼ)/im Hom(P₃,Pⱼ), with the denominator given by restriction along i. The selected maps define a subspace of Eⱼ of dimension bⱼ minus the corresponding lower bound. There is an old map P₄→P₀ inducing an injection E₄→E₀, where dim E₄=6. Thus b₀−30≥b₄−2.

The last three statements are calculated over Q by composing maps and taking ranks. The verifier obtains the displayed dimensions directly from the old algebra presentation.

## Finite-dimensional arithmetic

Write C in blocks [[D,B],[U,F]], with the five old rows first. The fixed old matrix D has determinant one. Put h=(1,4,6,4,1), w=(1,−1,1,−1,1), r=D⁻¹ B[:,K]=(8,−12,18,−26,40), and E=F−UD⁻¹B. Finite left regular dimension requires im_Z Cᵀ⊂im_Z C; inclusion already forces equality because the two images have the same rational dimension and the same index in their common saturation. When C is nonsingular this says C⁻¹ Cᵀ is integral. The four interval probes also require the entries of row S of this matrix in the old columns to be proportional to h. The K₀ test for the induced dual point requires an integer s with u·w+s(c−u·r)=1 and b·w+s(d−b·r)=4. These tests use the full old rows and the positive Tor orthogonality of K on the lowering modules. They do not require the choice of new return maps. [Four interval tests, including their individual Ext degrees](2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md).

Put X=(201,710,960,585,135), Y=(124,390,500,298,68). These are the rows of Bᵀ(D⁻¹Dᵀ)⁻¹, and h is fixed under D⁻¹Dᵀ. If C is nonsingular, the required row proportionality is equivalent to

    E₂₂(X−u) − E₁₂(Y−b) ∈ Qh.

The first bracket has unequal first and last entries, so E₁₂ cannot vanish. There exist t=l/m=E₂₂/E₁₂ in lowest terms and v with b=Y−t(X−u)+v h. The first and last entries give t=(56−b₀+b₄)/(66−u₀+u₄), which lies strictly between zero and one under the displayed bounds. The last two coordinates give

    t=(26−b₃+4b₄)/(45−u₃+4u₄),       v=b₄−68+t(135−u₄).

Writing E₁₂=c−u·r implies m divides E₁₂. The condition E₂₂=t E₁₂ expands to d=12+4b₄+t(c−18−4u₄). If Δ=m(b₄−28−f)+l(55−u₄), then det C=ΔE₁₂/m. This follows from det D=1 and the identities X·(D⁻¹B[:,S])=81, Y·(D⁻¹B[:,S])=40 and h·(D⁻¹B[:,S])=1. The S-row in its old columns is (m v/Δ)h, so Δ divides m v.

The verifier varies u₃,u₄,b₃,b₄ in the indicated intervals, determines t,v, and recovers the first three b-coordinates from u. It checks the bounds, the integral s, and all columns of C⁻¹ Cᵀ. For the latter the bottom two rows are E⁻¹ times

    [ Bᵀ−U D⁻¹ Dᵀ  |  Fᵀ−U D⁻¹ Uᵀ ].

Integrality of these two rows suffices because D⁻¹ has integer entries. There are 1,086 candidate dimension matrices before the four closure tests. Applying those tests in their stated order leaves 643, 444, 354 and zero respectively.

If C is singular, equality of the rational images requires ker C=ker Cᵀ. A common nonzero null vector has last coordinates (−l,m), where m≠0 since X≠u. Its old coordinates in the two equations force b=Y−t(X−u), t=l/m. Its last two coordinates impose both the left and right null equations for E, whence E₂₁=tE₁₁. The last equality gives f=40−80t. For f=0,1,2,3,4 and u₄=0,1,2 the value b₄=68−(40−f)(135−u₄)/80 is never an integer between 2 and 8. This rules out singular C.

## An actual subalgebra that passes the integral test

Keep all maps from the old projectives. Choose the two maps numbered 0 and 10 in the QPA basis of Hom(S,P₁). From K choose i, the maps numbered 0 and 1 in Hom(K,S), and map 2 of Hom(K,P₀), with zero-based indices. Take identities and close under composition. The selected maps from S generate no map S→K, as Hom(P₁,K)=0. The selected maps from K generate precisely the maps through the specified old projectives or through the two maps to S followed by a retained map from S. This describes an ordinary associative subalgebra. Its matrix is

```
 3   2   0   0   0  0   0
15  13   2   0   0  0   0
30  35  13   2   0  0   2
30  50  35  13   2  0  12
13  30  30  15   3  1  14
 3   2   0   0   0  1   0
33  52  35  13   2  2  13
```

It has dimension 521 and determinant one. The two K→S maps cannot extend over P₃ because Hom(P₃,S)=0. Its old S-row in C⁻¹Cᵀ is (−3,−15,−30,−30,−12), so the interval test excludes finite left dimension.

[Rational computation, exact search scope, output and replay instructions](../../../results/gorenstein-symmetry-counterexample/interval-return-subcategories.md).
