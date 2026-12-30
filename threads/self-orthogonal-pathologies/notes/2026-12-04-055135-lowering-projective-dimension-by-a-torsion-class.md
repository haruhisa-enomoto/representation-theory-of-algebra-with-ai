# Lowering projective dimension by a torsion class

Date: 2026-12-04T05:51:35+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over a τ-tilting finite algebra over any field, the classes of the indecomposable summands of a basic self-orthogonal module of projective dimension at most three form a basis of a direct summand of the integral perfect Grothendieck group. In particular the number of summands is at most the number of simple modules. A τ-tilting finite algebra of global dimension at most three therefore admits no infinite self-orthogonal subcategory.

More generally, let M be self-orthogonal of projective dimension at most d, d≥1, over a finite-dimensional algebra A. Set

    T = { X in mod A : Extᵈ_A(M,X)=0 }.

If the regular module has a left T-approximation, a derived equivalence given by a classical tilting module sends M to an ordinary self-orthogonal module of projective dimension at most d−1. In particular it suffices that T be functorially finite. This reduces the bound in projective dimension three to the integral result in dimension two. It also proves tilting at full rank in dimension two whenever this particular approximation exists.

## The tilting module

T is closed under quotients and extensions by the long exact Ext sequence and the bound on pd M. It contains M and all injectives. Take a minimal left approximation a:A→T₀, removing redundant summands from a given approximation. The embedding of A into an injective factors through a, so a is a monomorphism. Its cokernel T₁ belongs to T.

For Y in T, any extension of T₀ by Y again has middle term in T. Lift a through the extension epimorphism using projectivity of A. The lift factors through a by the approximation property. Its composite back to T₀ gives an endomorphism fixing a, hence an automorphism by minimality. This splits the extension, so Ext¹_A(T₀,Y)=0. The approximation property in the exact sequence A→T₀→T₁ also gives Ext¹_A(T₁,Y)=0. Every module X embeds in an injective I, whose quotient I/X lies in T. Dimension shifting therefore gives Ext²_A(T_j,X)=0 for j=0,1.

It follows that U=T₀⊕T₁ has projective dimension at most one, is self-orthogonal, and gives an exact sequence 0→A→T₀→T₁→0. Thus it is a classical tilting module. Moreover T=Fac U: every epimorphism from a sum of regular modules onto Y in T factors through a sum of copies of T₀, and the reverse inclusion follows from quotient closure. This is the faithful torsion class form of the classical tilting correspondence. [Adachi–Iyama–Reiten, arXiv:1210.1036v4, local TAUTILTING5.tex, lines 646–659 and 750–784](https://arxiv.org/abs/1210.1036v4)

## The dimension drop

Put B=End_A(U) with multiplication by composition. The derived equivalence RHom_A(U,−) takes M to the ordinary right B-module M′=Hom_A(U,M), by Ext¹_A(U,M)=0. For any finite right B-module N, the inverse image N⊗ᴸ_B U has cohomology only in degrees −1 and 0. Indeed applying Hom_A(−,U) to A→T₀→T₁ gives a projective resolution of the left B-module U of length at most one. The degree-zero cohomology N⊗_B U is a quotient of a finite sum of copies of U, hence lies in T. For the degree −1 cohomology Y and degree-zero cohomology X, the truncation triangle is

    Y[1] → N⊗ᴸ_B U → X → Y[2].

For p≥d, the first term receives no maps from M in shift p by pd_A M≤d. The third term receives none by X∈T and the same dimension bound. Hence Extᵖ_B(M′,N)=0 for all p≥d. This proves the drop and the equivalence preserves all mutual Ext of the summands.

For d=3 the [integral Euler tests in projective dimension two](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md) over B now split the summand classes in K₀(per B). The derived equivalence identifies these classes and groups with the original ones. If A is τ-tilting finite, every torsion class in mod A is functorially finite over the given field, and the required approximation exists. An infinite family would supply finite sums violating the bound. [Demonet–Iyama–Jasso, arXiv:1503.00285v6, local content.tex, lines 243–246 and 877–889](https://arxiv.org/abs/1503.00285v6)

For d=2 the transferred module has pd≤1. Classical Bongartz completion places it in a tilting module, so at full rank it already generates per B. The inverse equivalence gives generation by M, proving the full-rank assertion. More explicitly, rigidity of ΩM suffices for the approximation condition in this case. Then K=ΩM is a partial tilting module of pd≤1, and its Bongartz tilting completion has torsion class K^{⊥₁}=T. To see this last equality of torsion classes directly, take a universal extension 0→A→C→Kᵐ→0 corresponding to generators of Ext¹_A(K,A). The vanishing Ext¹_A(K,K)=0 makes Ext¹_A(K,C)=0. For X with Ext¹_A(K,X)=0, the sequence gives Ext¹_A(C,X)=0 and Hom_A(C,X)→Hom_A(A,X) onto. Hence X is a quotient of copies of C. Both C and K belong to T, and the map A→C is a left T-approximation by the same surjectivity. Finally Ext¹_A(ΩM,ΩM)≅Ext²_A(M,P₀) for a projective cover P₀→M, by the two dimension shifts and self-orthogonality. Thus the vanishing of that single group also suffices for tilting at full rank.

## Canonical implications

SOP-011 has the summand bound at projective dimension three, including every module when global dimension is at most three. For SOP-001 any counterexample in ambient global dimension three must be τ-tilting infinite. For SOP-002 the approximation by the top Ext perpendicular, in particular rigidity of the first syzygy, suffices for tilting at full rank. Higher projective dimension in SOP-011 and unrestricted full rank in SOP-002 remain open.
