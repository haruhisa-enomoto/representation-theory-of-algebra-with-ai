# A three-vertex feedback algebra with its first simple return in degree three

Date: 2026-12-02T06:31:24+09:00
Agent: Codex and finite_gluing

Over ℚ there is a 59-dimensional algebra A with a grading by the Baumslag–Solitar group BS(1,3) for which all left injectives satisfy the integral graded projective Euler condition and some right injective fails it. Two arrows of the old radical-square-zero corner factor through the third vertex. The left simple Sᵥ no longer occurs in Ω²Sᵥ. Instead S₂ occurs twice in both Ω²Sᵥ and Ω³S₂. All left injectives have infinite projective dimension. In particular both regular injective dimensions of A are infinite.

The argument for the two infinite dimensions is proved/agent. The path presentation, its graded basis counts and eight individual syzygies over ℚ are verified-computationally.

## Presentation

Use travel order for paths and index the vertices by 1,2,v. Take the following arrows.

| Start | End | Arrows |
|---|---|---|
| 2 | 1 | β, γ |
| 1 | v | u, r |
| 2 | v | c |
| v | 2 | m₀,m₁ |
| v | 1 | n₂,…,n₁₁ |

Allow every arrow and the nonempty subwords of the following words. Set all other nontrivial words equal to zero.

    u m₀, r m₁, c n₁₁ u, β u, γ u, m₀ β u, m₁ β u, m₀ c, m₁ c,
    nⱼ u m₀, nⱼ r m₁    (2 ≤ j ≤ 11).

Impose the three further relations

    u m₀ = r m₁,     m₀ c = −m₁ β u,     m₁ c = m₀ β u.

Thus the two products mᵢc give the matrix with rows (0,−1) and (1,0) in the ordered basis (m₀βu,m₁βu). This matrix has no rational eigenline. The 47 minimal forbidden words and these three relations give the presentation in the verifier.

Set e=e₁+e₂, α=um₀=rm₁, δ=cn₁₁ and C=eAe. Then C is the radical-square-zero algebra with α from 1 to 2 and β,γ,δ from 2 to 1. Write nᵢ=mᵢβ for i=0,1 and mⱼ=nⱼα for 2≤j≤11. The left C-module eAeᵥ is C e₁⊕S₁⊕S₂, with respective generators u,r,c. The right C-module N=eᵥAe has n₀,…,n₁₁ as basis at 1 and m₀,…,m₁₁ as basis at 2. Its only nonzero radical actions on this basis are nⱼα=mⱼ for j≥2 and mᵢβ=nᵢ for i=0,1. Thus dim Nα=10 and dim(Nβ+Nγ+Nδ)=2. Finally eᵥAeᵥ has basis eᵥ, the twelve nᵢu and the ten nⱼr with j≥2. These corner bases follow either by reducing the listed paths or from the rational normal forms in the certificate. In particular every radical path from v back to v factors through an old vertex.

## The specified grading

Write G=⟨t,x | txt⁻¹=x³⟩. Degrees are written in the normal form xᵃtᵇ with a∈ℤ[1/3] and b∈ℤ. Give all of β,u,r,c,m₀,m₁ degree 1 and set deg γ=t⁻¹. Give n₂,…,n₁₁ the following degrees in order:

    1, t, x, x^(2/3), x^(1/3), 1, x, xt⁻¹, x^(2/3)t⁻¹, x^(1/3)t⁻¹.

Thus deg δ=x^(1/3)t⁻¹=t⁻¹x. Let η be the sum of the twelve degrees of n₀,…,n₁₁ in ℤG, and let χ=t⁻¹(1+x). All three binomial relations are homogeneous. The graded corner counts Hᵢⱼ for eᵢAeⱼ are

    [ 1       1   2     ]
    [ 1+χ     1   2+χ   ]
    [ η       η   2η−1  ].

The ordinary row sums by corner are (1,1,2), (3,1,4) and (12,12,23). Write C₀ for the top-left 2×2 block, b=(1,1)ᵀ and a=(η,0). Then H has blocks C₀, C₀b, aC₀ and aC₀b−1. Lower and upper unitriangular elimination gives diagonal blocks C₀ and −1. More precisely im H=im C₀⊕ℤG because the left lower unitriangular factor preserves this submodule. Transposition followed by inversion of group elements gives im H*=im C₀*⊕ℤG by the same argument.

For completeness, the coordinate difference of the two old rows identifies their images modulo the diagonal with χℤG and χ*ℤG. With y=t⁻¹xt=x^(1/3), these ideals are (1+y)ℤG and (1+y³)ℤG respectively. Their inclusion is strict. Indeed 1+y³=(1+y)(1−y+y²). If 1+y=(1+y³)d for d∈ℤG, its t-degree zero component yields the same equation in ℤ[ℤ[1/3]]. This is a domain in which the width of the support in ℤ[1/3] is additive on nonzero products. Cancelling 1+y would make the positive-width 1−y+y² a unit. Thus im H* is a proper submodule of im H.

The columns of H give the graded left projectives and the columns of H* the graded left injectives. For right modules, counting degrees after inversion exchanges the two matrices. A graded module of finite ordinary projective dimension has a finite graded projective resolution by successive homogeneous top lifts. Thus the strict inclusion proves that some right injective has infinite projective dimension and id(_A A)=∞.

## The return missed by the graded Euler condition

Write Pᵢ=Aeᵢ and Iᵢ=D(eᵢA) for left modules. Suppose an arrow γ:j→i survives modulo rad² A and (rad A)γ=0. If a vector h in the i-component of a left module X survives in its top and γh=0, then ΩX contains Sⱼ as a direct summand. Choose a minimal cover using h as one of the lifted generators. The copy of γ in the corresponding Pᵢ summand belongs to its kernel and to the socle. It survives the radical of the kernel, which lies in rad² of the covering projective. A socle simple surviving the top splits.

Here γ:2→1 satisfies these hypotheses. It is primitive, and the only primitive incoming arrows at 2 are m₀,m₁, both killed on appending γ. The primitive vector r of rad Pᵥ is killed by γ. Hence S₂ splits off Ω²Sᵥ. For S₂, appending m₀,m₁ defines the minimal cover Pᵥ²→rad P₂. Indeed the two arrows generate α and every nⱼα, and are independent in the top. The vector (r,0) in its kernel survives the top of the kernel because r is primitive. Again γ kills it. Hence S₂ splits off Ω³S₂. The nonprojective S₂ and then Sᵥ both have infinite projective dimension.

The left injective I₁ has cover P₂. To see this, the right socle of e₁A is spanned by α at vertex 2. At v the vectors u,r are detected independently by right multiplication by m₀,m₁. At 1 the idempotent fails the socle test. The cover has kernel of dimension (0,0,10). All radical loops at v factor through the old vertices, so this kernel is Sᵥ¹⁰. Thus pd I₁=∞ and id(A_A)=∞. The exact syzygies of the other two left injectives also contain Sᵥ.

| Left module | Syzygy | Dimension vector | Multiplicities of simple direct summands (S₁,S₂,Sᵥ) |
|---|---:|---|---|
| S₂ | 1 | (1,0,12) | (0,0,0) |
| S₂ | 2 | (3,8,34) | (0,0,0) |
| S₂ | 3 | (2,3,26) | (0,2,0) |
| Sᵥ | 1 | (2,4,22) | (0,0,0) |
| Sᵥ | 2 | (1,3,14) | (0,2,0) |
| I₁ | 1 | (0,0,10) | (0,0,10) |
| I₂ | 1 | (3,11,65) | (0,3,27) |
| Iᵥ | 1 | (2,6,143) | (0,2,119) |

The rational QPA calculation uses right modules over Aᵒᵖ for this table. At each vertex the rank of the composite soc X→X→top X counts the multiplicity of the corresponding simple direct summand. The graded basis and feedback ranks are measured over the original travel-order algebra.

[Exact rational verification](../../../results/gorenstein-symmetry-counterexample/feedback-pencil.md)
