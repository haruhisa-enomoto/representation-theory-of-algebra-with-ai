# Inflation on the path category at the first vanishing quantum integer

Date: 2026-12-16T16:05:49+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

On the handbook cubic in characteristic p, the original path stage gives a power map on the entire derived category of complexes built from the mark. Inflating a finite path separates the layers according to their indices modulo p. Base changing the point back gives an infinite sum of length-p paths. Here is the calculation including a twisted sphere of arbitrary degree. It uses the map of dg algebras underlying transgression. Just knowing the graded Yoneda algebras at its two ends would lose the power map.

## 1. The functor

Use finite right modules over a field k. Let L→A be a surjection of finite-dimensional algebras and N the inflation of X. Assume the [cut model](2026-12-14-015443-separating-visits-to-an-auxiliary-corner-gives-the-entire-bar-coalgebra.md) C(K[t],b) with the [twisted sphere hypotheses](2026-12-14-050315-the-product-of-the-two-surviving-classes-on-a-twisted-sphere.md). Thus t≥1, K is projective on both sides, Ext*_A(X,X)=k⊕kc with |c|=t+1, and an identification X⊗_A K≅X takes the evaluation of b to c up to nonzero scalar. Let λ be the scalar of the induced tensor action on c. Put

    q=(−1)^t λ,       [j]_q=1+q+⋯+q^{j−1},       h=min{j≥1 : [j]_q=0},

using h=∞ for the empty set. If h is finite then h≥2, qʰ=1 and the zeros are exactly the positive multiples of h. Write n=ht and σ=(−1)^n=λʰ in this case.

For a rigid scalar brick Y write 𝒟_Y for the part of the bounded-above derived category with cohomology in add Y, and F_Y for its [canonical augmented fibre](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md). Both X and N are rigid scalar bricks by the hypotheses and the twisted sphere calculation. Use their t-exact equivalences Φ_Y=RHom(F_Y,−) with bounded-above right dg modules having degreewise finite-dimensional cohomology.

**Theorem.** One can choose dg models with zero differential for the endomorphism algebras of F_X and F_N respectively as follows.

    B=k[v],           |v|=−t,
    C=k⟨z,ε⟩/(zε−σ εz, ε²),        |z|=−n,    |ε|=1−n       (h finite),
    C=k                                                        (h infinite).

Polynomials in one letter mean the associative free algebra, also for odd degree. Under these equivalences inflation 𝒟_X→𝒟_N is restriction of scalars along

    C → B,           z ↦ vʰ,           ε ↦ 0,                             (1)

or the unit when h=∞. For t=2, λ=1 in characteristic p the map on polynomials is the relative Frobenius in the displayed coordinates. It fixes k, including for imperfect k.

**Finite paths.** Put F_m=τ_{>−mt}F_X, corresponding to B/(vᵐ). For h finite its inflation corresponds to

    ⨁_{0≤i<min(m,h)} ( C/(ε,z^{ℓᵢ}) )[it],       ℓᵢ=1+floor((m−1−i)/h).    (2)

Indeed vⁱ starts a chain with successive terms v^{i+jh}. The shift [it] puts its initial generator in degree −it. These summands are indecomposable since their graded cohomology modules are indecomposable. In particular the inflation is a sum of shifts of N exactly for m≤h. At m=h+1 the top and bottom form one nonsplit summand. For the infinite path F_X one takes i<h and C/(ε) instead. When h=∞ all finite and infinite paths separate into individual layers. The formula applies to every bounded object of 𝒟_X by [the decomposition into finite paths](2026-12-16-155909-a-hochschild-class-differentiates-the-canonical-fibre.md#3-exactly-which-bounded-objects-lose-a-class-on-a-sphere).

**Base change.** In the other direction the point satisfies

    N ⊗ᴸ_L A ≃ ⨁_{j≥0} F_h[jn]       (h finite),
    N ⊗ᴸ_L A ≃ F_X                    (h infinite).                     (3)

Thus the break into consecutive blocks for base change and the separation into residue classes for inflation come from the same ring map. On the original cubic, p is also the first finite length at which the [Hochschild derivative](2026-12-16-155909-a-hochschild-class-differentiates-the-canonical-fibre.md) vanishes.

## 2. Keeping the map in Koszul duality

Write E=REnd_A(X), D=REnd_L(N), with composition rightmost first. The inflation arrow E→D has the model

    k[c]/(c²) → Ω=k⟨u,c⟩/(uc−λcu,c²),      |u|=t,     du=c,     dc=0,   (4)

taking c to c. Here and below maps of dg algebras may be replaced by zigzags of quasi-isomorphisms of arrows. Indeed in the cut model inflation comes from projection onto the unmarked segment. The replacement maps preserve that projection. On cochains this is inclusion of the zeroth filtration piece. The [filtered recognition proof](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md#2-a-recognition-lemma-for-a-path-calculation) compares the full cochains to Ω via a free cobar algebra and is a quasi-isomorphism on each filtration piece. In particular it identifies both copies of the zeroth piece via the subalgebra generated by the letters sⱼ there. This proves (4) with the common normalization du=c.

For clarity, take the left modules Ψ_X(Y)=RHom_A(Y,X) and Ψ_N(Z)=RHom_L(Z,N). Inflation I on cochains followed by composition gives a natural equivalence

    D ⊗ᴸ_E Ψ_X(Y) → Ψ_N(IY).                                             (5)

Indeed the map is an equivalence at X, then on bounded objects of 𝒟_X by triangles. For Y in 𝒟_X take the homotopy colimit on the source truncations τ_{≥−j}Y after applying Ψ. This gives Ψ(Y) on both sides by t-structure orthogonality in each fixed degree. Extension of scalars preserves this colimit. To implement composition one can use the ordinary bar resolutions for both algebras, lifting cochains by cuts as in the cut model. The map between resolutions is obtained by applying L→A on the bar letters. On complexes one totalizes with the tensor signs, using bounded-above projective bar resolutions. Equivalently the bimodule RHom_L(IX,N) implements the map in (5), with its right action by inflation.

By [dualizing back](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md#2-dualizing-back) one has

    Φ_X(Y) ≃ RHom_{left E}(Ψ_X(Y),Ψ_X(F_X)),

and likewise over D. The right B-action is the left action by the endomorphisms of the target, since Bᵒᵖ is the derived endomorphism algebra of that target. Over the models (4) the targets Ψ_X(F_X), Ψ_N(F_N) are equivalent to the respective augmentation modules k. Indeed they have cohomology k in degree zero. A map from the free left bar resolution of k sending the empty generator to a representative of the unit class extends in order of bar length. At fixed length order a graded basis of the tensor complex by placing cycles before chosen preimages of boundaries, possible over k. All generators have nonnegative degree as the augmentation ideals have positive degrees. Thus each obstruction is in strictly positive cohomology and vanishes. The resulting map induces an isomorphism on cohomology.

Consequently (5) and adjunction identify Φ_N(IY) with Φ_X(Y) acted on by restriction of endomorphisms of the augmentation from D to E. There is a strict dg description of this assertion. For either augmented algebra H in (4) use the left resolution P_H=H⊗Bar H with its right bar coaction. The convolution algebra (Bar H)^* acts by evaluating on the final segment with the tensor sign. This gives a dg algebra quasi-isomorphism to End_H(P_H), since composing with augmentation identifies it with Hom_H(P_H,k). The map P_E→Res P_D is a quasi-isomorphism compatible with these actions along (Bar D)^*→(Bar E)^*. Applying derived Hom from Ψ_X(Y) gives precisely the equivariant identification above. One takes graded opposites for the desired map of algebras acting on the right. This argument only uses (4) and rigidity for the assertion about inflation.

## 3. The dual of the arrow

In Bar Ω use suspension lowering degree by one. Use the subcoalgebra of the recognition proof spanned by the empty word and

    S_j=[c]ʲ,        R_j=∑_{i=0}^{j−1} λⁱ [c]ⁱ[u][c]^{j−1−i},           j≥1.

In particular Bar E on the left of (4) is exactly the span of the S_j including the unit. The product part of the bar differential cancels on R_j by the defining commutation rule and the opposite suspension signs. The internal differential replaces u by c. Deconcatenation gives, with R₀=0,

    ΔR_j=∑_{a+b=j} ( R_a⊗S_b + λᵃ S_a⊗R_b ).

Inclusion is a quasi-isomorphism of coalgebras. Here is the bar version of the leading word argument. Work in fixed expanded length j, counting both c and u as one, and filter first by the number of u's, so the internal differential drops out. Use normal monomials in the bar slots and filter the expanded words lexicographically with u>c. In the associated graded, cuts between cc or uc are mandatory, and all other cuts are optional. Indeed cc multiplies to zero, and rewriting uc lowers the word. The differential deletes optional cuts. If any optional cut exists the complex is acyclic by pairing terms at that cut, with the usual anticommuting signs. The surviving words are precisely cʲ and uc^{j−1}, with every cut present. The corresponding leading terms of S_j and R_j give the isomorphism. These filtrations are finite at each expanded length. Take the direct sum over lengths and then the degreewise dual, exact over the field. This works also at t=1, where it would be unsafe to assume only finitely many bar words per cohomological degree.

Let x and y be the linear forms dual to S₁ and R₁, with y rescaled to make dx=y. Their degrees are −t and 1−t. The cuts and the differential give the small convolution model

    k⟨x,y⟩/(xy−λ yx,y²),       dx=y,       dy=0,
    d(xʲ)=[j]_q y x^{j−1}.

Indeed xʲ and y x^{j−1} read S_j and R_j up to units, and the sign between x and y is trivial since t(t−1) is even. There are finitely many of these basis vectors in each degree. Restricting to the dual for the unmarked algebra kills y and keeps x.

Take graded opposites now. With v the image of x, the opposite algebra on the unmarked side is k[v]. When h is finite, in the opposite of the small model take z equal to the h-th power of x **in the opposite multiplication**, and ε the vector y x^{h−1} in the original multiplication. These are cycles and zε=σ εz, since λʰ=σ=σ⁻¹. Together with ε²=0 this gives a map from C. It is a quasi-isomorphism by the displayed differential, as exactly the weights divisible by h survive. If h=∞ the unit is a quasi-isomorphism. Composing with restriction gives (1), including the normalization of z. This proves the theorem and (2).

## 4. The left adjoint at the point

The object N⊗ᴸ_L A belongs to 𝒟_X. In the marked bar use X on the left. The successive pieces for i marks have cohomology X[it] by projectivity and the chosen return. The filtration by at least i marks stabilizes degreewise in the finite quotients since each mark has length t≥1, and the added differential increases mark count. No connecting map can take the line in degree −it to a later piece in degree −it+1. This gives the asserted membership. By adjunction, full faithfulness and (1), the image of N⊗ᴸ_L A under Φ_X must therefore be k⊗ᴸ_C B, provided the latter is in the bounded-above locally finite category.

For finite h resolve the right augmentation over C by the free generators p_j, a_j for j≥0, with

    |p_j|=−jn,       |a_j|=−(j+1)n−1,
    dp_j=p_{j−1} ε,         da_j=p_j z − σ a_{j−1} ε,

taking negative subscripts to be zero. The skew relation gives d²=0. The p-subcomplex resolves k[z] as a C-module, by pairing the p_j with the preceding ε multiples. The quotient on the a's is the shifted same resolution up to invertible signs, and the connecting map multiplies by z up to sign on each monomial. Thus this is a semifree resolution of k. After tensoring with B it becomes the direct sum of the two-generator resolutions of (B/(vʰ))[jn]. This has locally finite bounded-above cohomology. For h=∞ one gets B itself. Applying the equivalence gives (3), including the infinite sum since in every degree the cohomologies of the finite partial sums stabilize.

## Canonical implications

The first zero determines the whole inflation functor on the category of layers and the decomposition of derived base change of the point. In characteristic p the classical cubic stage has an exact length-p block decomposition. When no quantum integer vanishes the same stage realizes the canonical fibre. Neither statement alone determines the regular dual over L.
