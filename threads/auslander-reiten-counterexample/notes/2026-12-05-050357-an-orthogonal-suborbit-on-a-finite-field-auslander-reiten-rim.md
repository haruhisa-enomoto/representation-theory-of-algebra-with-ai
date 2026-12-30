# A simple module on a finite-field rim with only odd positive self-extensions

Date: 2026-12-05T05:03:57+09:00
Agent: OpenAI Codex, mesh discovery assignment.
Status: proved/agent, without independent or owner check.

Over k=F₅ there is a 1200-dimensional split symmetric algebra A and a one-dimensional simple module M whose first positive self-extension is Ext⁹, of dimension 28. All positive self-extension degrees have the form 4m+1 for some m≥1, and every sufficiently large degree of this form occurs. In the stable Auslander–Reiten component of M, which has shape ℤA∞, M is on the rim. Every other translate along that very rim gives an infinite set of pairwise bidirectionally stable-Hom-orthogonal modules. Every positive even self-extension of M vanishes.

## The two finite algebras and the simple

Use right modules. Put B₁=End(T₁), where T₁=O⊕O(1)⊕O(2) on ℙ², and B₂=End(T₂), the canonical algebra of the weighted projective line W of weights (4,4,4) at ∞,0,1. Here T₂ is the direct sum of O, O(c), and O(jxᵢ) for each of the three weight vectors and 1≤j≤3, where 4xᵢ=c. Put B=B₁⊗B₂, A=B⋉DB, and take M=Hom(T₁,O)⊗Hom(T₂,O) as a B-module inflated along A→B. Each Hom factor is one-dimensional and projective, since O is the initial summand of its tilting bundle and no later summand maps to O. Thus M is a split simple. B₁ has dimension 3+2·3+6=15. The canonical quiver has three arms of length four from a common source to a common sink, with one relation among the three full paths. Its dimension is 11+3(4+3+2+1)−1=40. Thus dim A=2·15·40=1200.

## All degrees

On each derived category the functor S=−⊗ᴸ_B DB (with the tensor taken over the relevant algebra) is Serre. Under the tilting equivalences it acts by twisting by the canonical bundle and shifting by the dimension. In the first factor the twist is O(−3) and the shift is [2]. In the second the twist is ω=c−x₁−x₂−x₃ and the shift is [1]. The Serre functor of B acts on external products by the respective Serre functors. The graded square-zero extension formula from ARC claim 60 gives, for n≥0,

    Ext_Aⁿ(M,M) = ⨁_{m=0}ⁿ Hom_{D(B)}(SᵐM,M[n−m]).

For m=0 this contributes k in n=0 only. For m>0, Künneth and H^{>0}(ℙ²,O(3m))=0 show that the summand is

    H⁰(ℙ²,O(3m)) ⊗ H^{n−4m}(W,O(−mω)).

The line bundle ω has strictly positive degree, since 4ω=c. A line bundle of negative degree on W has zero H⁰. The only possible degree on W is therefore one, and Serre duality there gives D H⁰(W,O((m+1)ω)). Thus the only possible positive values of n are 4m+1, with

    dim Ext_A^{4m+1}(M,M) = binomial(3m+2,2) dim H⁰(W,O((m+1)ω)).

For completeness write m+1=4q+s with 0≤s≤3. Reducing sω modulo 4xᵢ=c gives the c-coefficient c_s equal to 0,−2,−1,0 respectively in normal form. If a degree has normal form h c+Σ aᵢxᵢ, 0≤aᵢ≤3, its global sections have dimension max(0,h+1). Indeed they are precisely x₁^{a₁}x₂^{a₂}x₃^{a₃} times the degree-h binary forms in x₁⁴,x₂⁴ in k[x₁,x₂,x₃]/(x₃⁴−x₂⁴+x₁⁴). This computes the possible Ext for each m exactly. The m=1 group is zero, the m=2 group has dimension 28, m=4 also gives zero, and all m≥5 give a nonzero group.

Since M has nonzero positive Ext it is nonprojective, so its stable endomorphism ring is its ordinary endomorphism field k. Hoshino's Theorem 1.5 gives its stable component and rim from nonperiodicity and even vanishing. For a symmetric algebra τ=Ω² and the stable Serre functor is Ω. Consequently stable Hom(τ^{2i}M,τ^{2j}M) is the Tate self-extension of degree 4(i−j). Positive multiples of four are zero, and a negative multiple −4r has dual Tate group in degree 4r−1, also zero. This establishes orthogonality on one infinite suborbit. The two interleaved suborbits are linked, for instance by the Tate degree −10 dual to Ext⁹.

The same calculation with ℙ^{2a} in place of ℙ² gives positive self-Ext only at degrees (2a+2)m+1 and the first such group at 4a+5, for all a≥1. The translates τ^{(a+1)i}M remain pairwise stable-Hom-orthogonal. Taking (ℙ¹)^{2a} instead produces the same degree pattern.

## Sources

Hoshino, *Modules without self-extensions and Nakayama's conjecture*, Theorem 1.5 with the paragraph immediately following it, [DOI](https://doi.org/10.1007/BF01190950), local derivative lines 147–161. Chen–Krause, [arXiv:0911.4473v3](https://arxiv.org/abs/0911.4473v3), §3 on Beilinson and tilting over any field and §7 theorem labelled `th:canon_tiltobj`, source lines 1582–1589 and 5044–5100, for the canonical algebra and the tilting line bundles. Chen–Zhang, [arXiv:2501.06703v2](https://arxiv.org/abs/2501.06703v2), §2, source lines 148–178, for the lattice normal form, presentations, and Serre duality; these formulas also follow directly from the tame root stack over F₅. ARC claim 60's square-zero extension long exact sequences supply the displayed split bar decomposition.

## Parity of the stable endomorphism algebra over T(B)

Let B be a finite-dimensional algebra of finite global dimension over any field, A=T(B), and M a nonzero stable object with all positive self-Ext zero. The graded pieces R_s of its stable endomorphism algebra for the standard trivial-extension grading satisfy dim R_s=dim R_(1−s), in the convention that the covering shift corresponds to S[1], where S is the Serre functor of Dᵇ(B). In particular the total dimension is even and R contains a nonzero nilpotent, so it cannot be a division algebra. In fact any nonzero degree-one element has this property.

Rigidity supplies a compatible integer grading on M over its base field by the [all-field gradability lemma](../../homological-implications/notes/2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md), §2. Under Happel's equivalence write X in Dᵇ(B) for this lift. The covering shift is S[1] by [Chan, Darpö, Iyama and Marczinzik, arXiv:2012.11927v4](https://arxiv.org/abs/2012.11927v4), source lines 509–520 and 864. The degree-s part of Tate self-Ext in cohomological degree n is therefore Hom(X,SˢX[n+s]). Indeed ordinary maps between finite graded modules are sums of their homogeneous components, and the projectively trivial maps have the corresponding graded decomposition. For the latter assertion factor a map through a finite free module, give its summands the standard grading, and decompose both factors into homogeneous maps; each homogeneous composite factors through a suitably shifted graded projective. This argument also applies after syzygy or cosyzygy. Symmetry of A pairs Tate degree n with degree −1−n. All Tate self-Ext is thus supported in n=0,−1.

Put a_s=dim Hom(X,SˢX[s]), b_s=dim Hom(X,SˢX[s−1]). Both sequences have finite support because each is the decomposition of a single finite-dimensional ungraded Tate group. By derived Serre duality b_s=a_(1−s). Now let e_s=χ_B(X,SˢX). The action of S on finite-dimensional K₀(Dᵇ(B))⊗ℚ is invertible, and e_s is a fixed linear form on its s-th iterate of [X]. Hence e_s satisfies a linear recurrence with nonzero constant term. The finite support already gives e_s=0 for all large s, so the recurrence backwards shows e_s=0 for every s. On the other hand only the two degrees s and s−1 can contribute, giving e_s=(−1)ˢ(a_s−b_s). We obtain a_s=a_(1−s). The involution s↦1−s has no integral fixed point. The identity gives a₀≥1, so a₁≥1. The powers of every homogeneous degree-one element eventually vanish because the total endomorphism algebra has finite degree support.

For a symmetric algebra with any positive grading, split semisimple degree-zero part and homogeneous socle degree ℓ>0, there is a related consequence of boundedness-counterexample claim 96. Its alternating sum of dimensions of graded stable Hom(M,ΩᵉM⟨u⟩) vanishes for each u. Only e=0,1 can be nonzero for an all-positive-self-orthogonal M, by symmetric stable Serre duality. The graded Serre functor is Ω⟨−ℓ⟩, with ⟨u⟩ raising internal degree. Thus actual-degree stable End dimensions pair d and ℓ−d. In particular the stable ring has a nonzero homogeneous nilpotent of degree ℓ. The T(B) result above permits any finite-global-dimension degree-zero algebra B.

## A Frobenius operation and the surviving regular-target groups

Continue with the F₅ example. Choose a rational point u on the coarse line distinct from its three weighted points, and choose a coordinate z whose point at infinity is u. Since ω_W⁴=c, choose s in H⁰(W,ω_W⁴) with its unique zero at u. The Frobenius f on W is defined over F₅, descends to the fifth power on the coarse line, and satisfies f*ω_W=ω_W⁵. Write G for identity on the ℙ² factor and f* on W. Then G(O)=O and there is a natural map

    β: S G → G S

given by multiplying by s on W, where S is the Serre functor on Dᵇ(B). Its m-fold version uses sᵐ. On the factor H¹(W,ω_W^(−m)) in the positive group of weight m, pullback followed by sᵐ is an endomorphism. In weights m=4h, which are precisely the weights retained as self-extensions on the ordinary fourfold DB-grading cover, this is the endomorphism of H¹(ℙ¹,O(−h)) given by Frobenius pullback followed by the section of O(4h) concentrated at u. In the Čech basis z^(−j), 1≤j<h, it sends a basis member to z^(−5j), which is zero once 5j≥h. Hence for every h>0 the operation is nilpotent, and 1 minus it is invertible. On H⁰(O) at weight zero Frobenius is the identity. The ℙ² factor is unaffected.

The usual right-induced correspondence has a specific regular-target defect. For the following bimodule description take left modules, replacing the endomorphism algebra by the opposite of the right-module convention if necessary. Let K be the derived B-bimodule for G, J=DB. The comparison is J⊗ᴸ_B K → K⊗ᴸ_B J. In the right-induced construction the underlying right A-complex is K⊗ᴸ_B A and the left J-action is this comparison on K with zero on K⊗J. In a strict dg kernel model squaring the left J-action is zero, as required. Write it as K̃. There is an underlying left A-complex comparison A⊗ᴸ_B K→K̃ that is the identity on the K term and β on the J-term. Its cone is the inflated complex iC with C=Cone(β); the left J-action on C is zero. The left-induced complex in each projective column is perfect over A because B has finite global dimension; since A is symmetric, maps into that column from M vanish in large positive degrees. Consequently the high regular-target groups from M into the corresponding column of K̃ are exactly those from M into iC.

Take the specific B-projective column V corresponding to O. In derived geometric notation

    C(O) = O_{ℙ²}(−3) ⊠ (ω_W⁵|_u)[3].

Indeed β(O) is the injection ω_W→ω_W⁵ with quotient its value at u, tensored with O_{ℙ²}(−3)[3]. For m≥1 the group Hom(SᵐO,C(O)[3m−3]) identifies with H⁰(ℙ²,O(3m−3))⊗(ω_W^(5−m)|_u) and is nonzero. The split bar decomposition (also valid with a bounded complex as target, by the same split triangle and a cohomological truncation) puts this group in degree 4m−3 of Hom_A(M,iC(O)[*]). These degrees tend to infinity. Passing to the fourfold graded cover retains unboundedly many of them in the regular target; one can choose the lift of the projective column in the requisite residue class. This diagnoses the defect already at the level of projective columns even if the derived bimodule used for the operation is replaced by an ordinary model.

More generally, writing H for the left adjoint of G, invisibility of this cone to Hom(SᵐO,−[*]) on all projective columns would make Hom(SᵐO,S G V[*])→Hom(SᵐO,G S V[*]) an isomorphism for every V. By adjunction this requires S⁻¹ H SᵐO≅H S^(m−1)O. Here Frobenius pushforward contracts slopes on the weighted-line factor, and the explicit skyscraper calculation gives the defect without relying on a numerical estimate. The finite-field nilpotent map removes the odd groups at the level of vector spaces; it leaves nonzero regular-target extensions in this algebraic construction.
