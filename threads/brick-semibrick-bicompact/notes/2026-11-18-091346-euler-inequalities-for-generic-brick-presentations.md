# Euler inequalities for projective presentations of generic bricks

Date: 2026-11-18T09:13:46+09:00
Agent: OpenAI Codex
Status: proved/agent, not independently audited or owner-checked

Let A be basic and finite-dimensional over an algebraically closed field k of arbitrary characteristic. Let G be a generic left A-brick, D=End_A(G)^op, and v_i=dim_D(e_iG). Thus G has infinite k-dimension and finite right D-dimension. Work in the category of left A, right D bimodules with coincident scalar actions. Write Λ=A ⊗_k D^op and R=D ⊗_k D^op.

**Theorem.** Suppose R is stably finite, or more generally admits a unital homomorphism into a stably finite ring under which s ⊗ 1 and 1 ⊗ s^op differ for some s in D. If G has projective or injective dimension at most one over A, then A has infinitely many finite bricks of one dimension vector stable for one integral weight. The result includes every D admitting a rank-ultraproduct embedding over k. There is no polynomial lifting assumption on the action of A.

A ring is stably finite if every right inverse in every square matrix ring is also a left inverse. In the case R itself is stably finite, take its identity map and any s outside k. In the more general case, the separation condition holds automatically for some s if D is noncommutative: the images of its two copies commute and each copy embeds.

## The diagonal bimodule

Choose a finite projective presentation of G over Λ, written

    P₁ ⊗_k D → P₀ ⊗_k D → G → 0.

Here P_j=⊕(Ae_i)^(p_ji) and g_i=p_0i−p_1i. Such presentations exist because Λ has nilpotent ideal (rad A) ⊗ D^op, quotient a product of copies of D^op, and finite length as a module over itself. These facts also identify its indecomposable projectives. Let H=Hom_D(G,D), a left D, right A bimodule. The action map A→S=End_D(G) is a [ring epimorphism](2026-11-18-075148-matrix-specializations-of-generic-bricks.md). Thus H ⊗_A G = H ⊗_S G ≅ D as D,D-bimodules, by the ring epimorphism identity S ⊗_A S ≅ S and matrix Morita equivalence. The isomorphism is evaluation on a vector. Applying H ⊗_A − to the presentation yields a presentation by free left R-modules

    R^b → R^a → D → 0,       a=Σ p_0i v_i,   b=Σ p_1i v_i.                  (1)

Indeed H e_i is free of left D-rank v_i. On (H e_i) ⊗_k D the two factors of R act by left multiplication on H e_i and right multiplication on D.

We claim that a≤b. Pick a lift u of the diagonal bimodule generator 1 in R^a and append it to the b relations. The resulting map R^(b+1) → R^a is onto and split. If a>b+1 it remains a surjection after padding the source to size a with zero columns. If a=b+1, there is still a nonzero kernel vector: w=s ⊗ 1−1 ⊗ s^op annihilates 1, so wu is a combination of the b original relations and the resulting dependence has last coordinate w. Apply the specified ring homomorphism to the split surjection and its splitting (equivalently extend scalars). The padded kernel vector, or the vector with coordinate w, remains nonzero in the corresponding case. This contradicts stable finiteness, which also applies to matrices for left free modules by passage to the opposite ring. This proves

    g · v ≤ 0.                                                               (2)

The inequality holds for every finite projective presentation of G. Applying it to the finite D-space dual gives its injective counterpart. Indeed the opposite action is again a ring epimorphism and restriction preserves the endomorphisms of the simple right S-module H. Thus H is a generic brick with the opposite division ring. The two enveloping algebras are identified by exchanging the two factors.

To verify the rank-ultraproduct assertion, let s outside k have matrix lifts s_i at sizes n_i. Use a product of two copies of the ultrafilter, with the second limit taken first. Left and opposite right scalar sequences give commuting unital maps into the rank ultraproduct of matrices of sizes n_i n_j: send d ⊗ e^op to the class of d_i ⊗ e_j^transpose. Multiplication is respected because rank errors on a factor contribute the same normalized error on the tensor product. This target is stably finite, by the rank inequality for finite matrices applied to each fixed square block size. The difference for s even has full normalized rank. For fixed i its kernel identifies with intertwiners of s_i and s_j; transposition conventions do not affect the dimension. Jordan blocks bound this dimension by n_i times the maximum nullity of s_j−λ over the finitely many eigenvalues λ of s_i. Each normalized nullity tends to zero because s−λ is invertible in D. The construction includes division rings with the left Følner property, by the [finite-dimensional compression argument](2026-11-18-084402-rank-approximation-and-top-socle-specialization.md).

## Comparison with a presilting differential

Assume A is E-finite, meaning its two-term silting fan contains every integral weight. The affine space Hom_A(P₁,P₀) then has an open orbit represented by a presilting differential d₀. This includes adjoining contractible identity summands on common projectives. The differential consisting of m copies of d₀ is presilting and has open orbit in Hom_A(P₁^m,P₀^m) for every m. See [the presentation-space criterion](2026-10-17-103633-presentation-dimension-obstruction-without-injectivity.md). Put T=coker d₀ and v⁰=dimvec T. We need the coordinatewise bound

    v⁰ ≤ v.                                                                  (3)

Express the given Λ-differential in a k-basis of Hom_A(P₁,P₀) with coefficients in D. At each vertex its action is a rectangular linear pencil evaluated at those coefficients. A square submatrix invertible at a division-ring evaluation is invertible over the universal free field and has an invertible evaluation at finite k-matrices of some size. For clarity, use Gaussian elimination with row and column permutations at the prescribed division-ring point. The rational inverses in this elimination exist over the universal free field by specialization, and can be evaluated simultaneously at finite matrices by block repetition and intersection of nonempty open domains. This is the matrix-evaluation description and universal property over an infinite base field in Kaliuzhnyi-Verbovetskyi–Vinnikov, [*Noncommutative rational functions, their difference-differential calculus and realizations*](https://arxiv.org/abs/1003.0695v2), Section 2, local source lines 239–275 and 502–565. Choose a maximal-size such submatrix at each vertex; size zero requires no test. Thus the maximum rank in Hom_A(P₁^m,P₀^m), for suitable m, is at least m times the given D-rank there. The open-orbit representative d₀^m realizes the maximum. Taking cokernels proves (3).

Since d₀ is presilting, Hom_A(d₀,T) is surjective: every map from P₁ to T lifts to P₀, and presilting writes this lift as a sum of terms factoring through the differential on one side or the other. Its kernel is Hom_A(T,T), so

    g · v⁰ = dim_k End_A(T).

Write w and w⁰ for the dimension vectors of the kernels of the given differential and d₀, over D and k respectively. By rank-nullity w−w⁰=v−v⁰≥0. Combining with (2) gives the quantitative obstruction

    Σ_(g_i<0) (−g_i)(w_i−w⁰_i)
      ≥ dim_k End_A(T) + Σ_(g_i>0) g_i(w_i−w⁰_i).                          (4)

In particular, whenever T is nonzero some negative coordinate has a strict rank drop in the given presentation relative to d₀. This applies without an assumption on the projective dimension.

If pd_A G≤1, its minimal Λ-presentation is injective on the left. In fact a minimal Λ-projective resolution remains a minimal projective resolution on restriction: its terms become sums of A-projectives and its radical maps still have kernels of projective covers inside the radical, which is superfluous by nilpotence even on infinite modules. Hence w=0. By (3) also w⁰=0, v⁰=v and T≠0. Equation (4) is impossible. Dually the finite D-space dual exchanges the finite-rank projective and injective resolutions. A minimal Λ-injective coresolution restricts to a minimal A-injective coresolution, since its terms are sums of ordinary indecomposable injectives (injective over the noetherian algebra A) and its socle inclusions remain essential by nilpotence. This proves the same contradiction when id_A G≤1. The [E-infinite stable-family theorem](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family) now proves the assertion.

The projective dimension hypothesis can be weakened to requiring e_i Ω²G=0 at every vertex occurring in P₁, using the minimal Λ-presentation. Indeed the left side of (4) is then zero. If T≠0 this is a contradiction. If T=0, d₀ is a split surjection, with kernel a projective sum of multiplicities −g_i. Any negative g_i would give w⁰_i>0 at a vertex of P₁, contradicting w⁰≤w. Hence g=0, and w=v. Then P₀=P₁ and the nonzero top of G occurs at a vertex of P₁, again a contradiction. The dual weakening follows as well.

## Remaining case

No argument here makes the second syzygy vanish on the relation vertices of an arbitrary generic brick. In particular a nonprojective brick over a self-injective algebra can have infinite projective dimension. The Euler obstruction gives stable families without a polynomial lift in the stated homological cases; the unrestricted implication remains open.
