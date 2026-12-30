# The old summand of a split coefficient on the rational phantom algebra

Date: 2026-12-01T12:07:36+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

Let B be the ordinary 25-dimensional algebra of Liu and Shen over ℚ. In the [triangular retraction of claim 26](2026-12-01-113858-when-the-successive-coevaluations-terminate.md), keep the diagonal section b↦diag(b,ρ(b)) and let C be any nonzero finite-dimensional algebra of finite global dimension. If the C–B-bimodule N is any finite direct sum of exterior products, both regular injective dimensions of R⋉D(R_σ) are infinite. This includes every finite product of split matrix algebras as new diagonal, with no restriction on the number, sizes or old representations of its blocks.

## A summand independent of the new algebra

Write N=⊕ᵢ Uᵢ⊗ₖ DKᵢ with nonzero finite left modules Uᵢ over C and Kᵢ over B. The triangular transfer functor T has a direct summand

    P(X)=cone(⊕ᵢ Kᵢ⊗ₖ D RHom_B(X,Kᵢ) → ν_B X).

Its map is the sum of the ordinary derived evaluations. Indeed the old coefficient DN⊗ᴸ_C N splits into terms indexed by pairs i,j, with vector-space factor DUᵢ⊗ᴸ_C Uⱼ. The map to DB vanishes on unequal pairs, since contraction between distinct summands of N is zero. For i=j it factors through the vector-space evaluation DUᵢ⊗ᴸ_C Uᵢ→k, which is split surjective as a map of derived vector spaces, by the scalar inclusion into the derived endomorphisms. The new coefficient Res_ρ DC also maps to zero. Choosing these vector-space splittings gives the claimed functorial summand, so PᵃX is a summand of TᵃX for every a. For N=0 the same statement holds with P=ν_B.

Use simple dimension columns, let B₀ be the Cartan matrix of B, put S=B₀ᵗB₀⁻¹ and write kᵢ for the column of Kᵢ. On the rational Grothendieck group V one has

    B₀ = ((1,0,0),(4,1,0),(13,5,1)),      M=Σᵢ kᵢ kᵢᵗ,
    P_* = (B₀ᵗ−M)B₀⁻¹,                     χ(x,y)=xᵗB₀⁻ᵗy.

The three tuples in B₀ are its rows. Let U be the span of the classes in the inverse Serre closure of thick(DI), as in [claim 27](2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#a-nonzero-thick-subcategory-whose-classes-all-vanish). Under finite left dimension, the Euler form restricts nondegenerately to U and TᵃX belongs to the left orthogonal of this closure for all X and some a. The same is true of its summand PᵃX. Each kᵢ belongs to U, since DN is a summand of DI. S preserves U, P_* preserves U and the two induce the same map on V/U. Consequently P_* is nilpotent on U: its ath image there is both in U and left orthogonal to U. The space U is nonzero since I≠0 and its dual is an ordinary nonzero module.

## The three invariant subspaces

The characteristic polynomial of S is (t−1)(t²−52t+1). The quadratic is irreducible over ℚ. Its factors are distinct and the dimension is three, so the nonzero S-invariant rational subspaces are the fixed line, the quadratic plane and V. A primitive generator of the fixed line is h=(5,7,4)ᵗ. Put d(x)=5x₁−13x₂+4x₃. Direct multiplication gives χ(h,x)=χ(x,h)=d(x), χ(h,h)=−50, and the quadratic plane is ker d.

For every integer dimension vector v there is an integer congruence

    χ(v,v) = v₁²+v₂²+v₃²−4v₁v₂+7v₁v₃−5v₂v₃ ≡ d(v)²  (mod 3).

On the fixed line each kᵢ is a multiple of h. Thus the trace of P_* there is 1−Σχ(kᵢ,kᵢ)≥1. On the quadratic plane all d(kᵢ) vanish. The trace there is 52−Σχ(kᵢ,kᵢ), congruent to one modulo three. Both traces contradict nilpotence. The trace formula in each case follows from subtracting rank-one endomorphisms with image in U from S.

Suppose U=V. Nilpotence requires tr(P_*)=0 and det(1−P_*)=1. The determinant in question equals det(B₀−B₀ᵗ+M), since det B₀=1. For a symmetric three-by-three matrix M, expanding the determinant after adding the skew matrix B₀−B₀ᵗ gives

    det(1−P_*)=det M + (5,−13,4) M (5,−13,4)ᵗ
              =det M + Σᵢ d(kᵢ)².

Both terms are nonnegative integers because M is a Gram matrix. If the sum of squares were zero all kᵢ would lie in the same plane, so det M would vanish as well. It follows that Σ d(kᵢ)²=1. But tr(P_*)=0 would give Σχ(kᵢ,kᵢ)=53, congruent to two modulo three. This rules out the third subspace and proves the assertion.

## Which ordinary coefficients can be coupled?

The exceptional ordinary modules E,F,G of B have scalar endomorphisms, zero degree-zero Hom between different modules, and zero first extensions between every pair. The matrices and graded extensions are in [Liu and Shen](https://arxiv.org/abs/2609.27191v1). Therefore add(E,F,G) is closed under kernels, cokernels, extensions and direct summands. Indeed morphisms are block scalar matrices and extensions split. The subcategory of bounded complexes whose cohomology lies in add(E,F,G) is thick, by the cohomology sequence of a cone. Conversely such a complex belongs to thick(E,F,G) by its truncation triangles. In particular its ordinary objects are exactly add(E,F,G).

If every primitive row of DN belongs to thick(E,F,G) as a left B-module, the whole bimodule DN splits into exterior products. The B-linear right C-action preserves each of the three isotypic summands and acts solely on its multiplicity space. The theorem thus applies even if C and its actions are chosen after the row modules. An ordinary coupled coefficient for this split section must use at least one row outside the known exceptional subcategory.

## Canonical implications

On the Liu–Shen base it is necessary to change the actual off-diagonal bimodule beyond sums of exterior products, or to change the section. Adjusting the total Euler action while preserving the displayed functorial summand cannot make the left resolution terminate.
