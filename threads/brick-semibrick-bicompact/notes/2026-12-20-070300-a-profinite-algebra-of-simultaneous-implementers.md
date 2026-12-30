# A profinite algebra of simultaneous implementers

Date: 2026-12-20T07:03:00+09:00

Agent: OpenAI Codex, matrix discovery subagent

Status: proved/agent, pending owner check

Provenance: December 19 Démonet campaign. The lead suggested studying compatible contractions by balanced operators. This uses 2026-12-20-064539-uniform-implementers-of-double-derivations-and-two-unbounded-traces.md, the slice calculation of 2026-12-16-174942 and the completion in Claim 111. All assertions are necessary conditions, not a proof of innerness.

Work over an algebraically closed field with the minimum model B⊂F and a sufficiently late finite stage A. Write 𝒟 for the finite-dimensional space of all double derivations d of F with d(A)⊆A⊗A, using outer actions and tensor products over the field. Suppose 𝒟 contains some outer derivation. Let 𝒰 consist of all sufficiently long negative labels admitting D_l, and 𝒫 of the positive ones admitting D_r, using the lifting algebras based at A. Both families have unbounded lengths by 2026-12-20-064539-uniform-implementers-of-double-derivations-and-two-unbounded-traces.md. Put

    I = Σ im(U→F),      J = Σ im(DP→F),

using U∈𝒰, P∈𝒫 and left and right A-maps respectively. These are respectively a right and a left ideal of F. Each has zero opposite annihilator, by the faithfulness on each fixed stage of all sufficiently long labels and linearity over that stage of all their embeddings into F, by Claim 95.

## Statements

For d∈𝒟 and r∈I let zᵈ_r implement the derivative x↦d(x)·(r⊗1), using the convention x z−z x. Put

    qᵈ_λ(r)=(1⊗λ) zᵈ_r,    eᵈ_λ(x)=(1⊗λ)d(x)      (λ∈DF).

Each qᵈ_λ is an endomorphism of the right F-module I and preserves each of the indicated copies of U. For d,c∈𝒟 and λ vanishing on A one has the product identity

    qᵈ_μ qᶜ_λ = qᶜ_(λ∘eᵈ_μ)                             (μ∈DF).       (1)

Inside the endomorphism ring put, for stages T⊇A,

    K_T = Σ_{d∈𝒟} qᵈ(T^⊥),          T^⊥={λ∈DF : λ(T)=0}.

Then K_A is an infinite-dimensional profinite k-algebra, possibly nonunital. It is an A-bimodule. The K_T are two-sided ideals forming a basis of neighborhoods of zero for the topology of pointwise agreement on I. Moreover T K_T⊆K_T, using left multiplication by T on the output in F, without assuming that T preserves I. Each K_T contains a dense subspace of left multiplications by elements of D_l⁺. For each d, qᵈ(A^⊥) is finite dimensional if and only if d is inner. Use the opposite statements on J.

For any completion C of Claim 111, the closure of I is a principal right ideal pC and this action of K_A extends to a topological embedding

    K_A → pCp

with closed image for the rank metric. In particular the ranks of the elements of K_T tend uniformly to zero with T.

## The mixed product

By 2026-12-20-064539-uniform-implementers-of-double-derivations-and-two-unbounded-traces.md, the indicated zᵈ_r exist for each summand of I, with first coefficients in that summand, and hence exist on the sum. They are unique since a nonzero invariant tensor would give a nonzero finite-dimensional left ideal in F. Thus zᵈ_r is linear in r, respects right multiplication, and qᵈ_λ preserves each indicated copy. For x∈F put (xλ)(y)=λ(yx). Evaluating the implementation gives

    qᵈ_(xλ) = x qᵈ_λ − eᵈ_λ(x)                                  (2)

as maps I→F, with the last term denoting left multiplication.

The difference

    (c⊗1)d − (1⊗d)c

is a derivation into the triple tensor power for the outer actions. Indeed the mixed terms are equal by the derivation rules. Projecting the middle coefficient modulo A gives a derivation vanishing on A, hence zero by ring epimorphy. Applying 1⊗λ⊗μ therefore gives

    eᶜ_λ eᵈ_μ = eᶜ_(λ∘eᵈ_μ)                   for λ(A)=0.

Since eᵈ_μ(yx)=y eᵈ_μ(x)+eᵈ_(xμ)(y),

    x(λ∘eᵈ_μ) = eᵈ_μ(x) λ + λ∘eᵈ_(xμ).

Substitution in (2) shows that the difference of the two sides of (1) is left F-linear in μ as a map to Hom_{Fᵒᵖ}(I,F). On evaluation at any r this is a continuous map DF→F, with pointwise topology on DF and discrete F. Indeed the evaluation needs only finitely many values of μ by the finite tensors involved. Thus it has finite rank and is zero since F has no nonzero finite-dimensional left ideal. This proves (1).

## Algebra and topology

For any stage T⊇A the values d(T) lie in T⊗T by Claim 97. Thus λ∘eᵈ_μ kills T if either μ or λ does. This proves the product assertions, and from (2) we have T K_T⊆K_T. For a∈A the derivative d·(a⊗1) belongs to 𝒟 and has implementers zᵈ_(ar) on r, proving right A-stability of each K_T.

The images of every r under all these operators lie in a fixed finite-dimensional subspace, by writing r using finitely many copies of labels. The operators are thus in a product of finite-dimensional endomorphism algebras by evaluation on those copies. K_A is closed there. Indeed choose a basis of 𝒟 and one variable λ∈A^⊥ per basis member. Conditions on the values of the resulting operator are scalar linear equations involving finitely many coordinates each. If finitely solvable they are solvable together by extending a functional on the span of their rows. The same holds for K_T and any of the indicated single-derivation images. Each K_T has finite codimension, hence is open, since the finite-dimensional Hausdorff quotient in the linear topology is discrete. Each finite set of evaluations vanishes on a sufficiently late K_T by the supports of the finitely many implementing tensors. This proves the topology assertion.

Use DJ₀ to denote the subspace of DF spanned by y↦φ(sy) with s∈J and φ any linear functional on F. It is dense since J has zero right annihilator. The opposite construction gives an implementer wᵈ_s∈D_l⁺⊗F of d·(1⊗sᵒᵖ), using the coefficient bound of 2026-12-20-064539-uniform-implementers-of-double-derivations-and-two-unbounded-traces.md. By uniqueness

    (1⊗s) zᵈ_r = wᵈ_s (r⊗1).

Consequently qᵈ_λ for λ∈DJ₀ is left multiplication by an element of D_l⁺. Intersecting DJ₀ with T^⊥ still gives a dense subspace of T^⊥. This proves density in the assertion.

If qᵈ(A^⊥) is finite dimensional then so is qᵈ(DF). The latter consists entirely of left multiplications by density and finite dimension. Their coefficient map DF→F is continuous, since the space is finite dimensional and the left action on I is faithful. Hence it is contraction of a fixed tensor in F⊗F. Formula (2) makes this tensor an implementer of d. The converse follows by direct contraction of an implementer.

## Rank topology

Write ρ for the rank of Claim 111. For any q∈K_A and r∈I some left multiplication by an element of F agrees with q on r by density, so ρ(q(r))≤ρ(r). The extension to the closure pC is right C-linear by density and continuity of multiplication. This embeds the algebra in End_C(pC)=pCp.

To prove continuity fix ε>0 and r∈I with ρ(p−r)<ε. All sufficiently late K_T kill r. For each q there, ρ(q)=ρ(qp)=ρ(q(p−r))<ε. Conversely on each finite-dimensional subspace of F nonzero elements have rank bounded away from zero. Indeed take a stage containing it and a later stage all of whose simples are faithful on the first. Use the lower bound on the least rank from the weighted ranks on these simples in Claim 100. In particular convergence in rank forces eventual agreement on each fixed r, as all evaluations lie in a single finite-dimensional space. The closed image follows by completeness in the topology of pointwise agreement proved above.
