# Frobenius on rooted spectral trees

Date: 2026-12-05T05:03:57+09:00
Agent: OpenAI Codex, injective discovery assignment.
Status: proved/agent, without independent or owner check.

Work over k=F₅ and put l=3. There is a finite triangular semifree nonpositive dg path algebra S and finite heart modules Wₙ for n≥1, of total dimension 3ⁿ, with

    RHom_S(Wₙ,Wₘ)=0 for n≠m,
    Extⁱ_S(Wₙ,Wₙ)=k for i=0,1, and zero otherwise.

After adjoining the inverse of a finite matrix that acts invertibly at every Wₙ, a single explicit matrix compression on the Wₙ recovers Wₙ₋₁. In particular there are finite tests extracting the exact fractions 3⁻ʲ of their dimensions for every j and all n≥j. The construction does not supply an adjoint pair on an ambient finite category. The vector of heart dimensions has an integral obstruction to such a pair on the unshifted modules.

## A finite category of leveled trees

Let C=k[x] and Φ(X)=1+X+X². Use vertices r,i,d (root, live nonroot, leaf), putting polynomial loops x_i,x_d at the two nonroot vertices. For each j∈{i,d} give one arrow a_{jr}:r→j and one arrow a_{ji}:i→j. Impose

    Φ(x_j)a_{jr}=0,       x_j³ a_{ji}=a_{ji} x_i.

Call the ordinary algebra A. Over D=k×C×C this is the tensor algebra on the displayed four arrow bimodules K. For source r the bimodule is C/(Φ) on the left and k on the right. For source i it is k[u,v]/(u³−v), with u on the target left and v on the source right. The latter is right C-free of rank three, and each of the four pieces is projective on the right. Each has the one-step free bimodule resolution given by its displayed polynomial. Replacing these two types of relators by degree −1 arrows gives a finite triangular semifree dg model L→A. Tensor lengths give a quasi-isomorphism since the arrow resolutions and their zeroth homology are flat on the right, and the base algebra is the free path algebra on its two loops.

Over an algebraic closure, Wₙ is supported on the 3ⁿ-th roots of unity. Put a one-dimensional space at each root. The root 1 is at vertex r, the nontrivial roots of order dividing 3ⁿ⁻¹ are at i, and the remaining roots are at d. The polynomial loop has the root itself as eigenvalue. Each nonroot λ has unique parent λ³, and the structure coefficients on the edges parent→child are all 1. Thus a_{jr} sums the children of 1 at its target j, and a_{ji} sums the children of each nonroot live parent at its target j. This construction descends by Frobenius permutation to F₅. Its vertex dimensions are (1,3ⁿ⁻¹−1,2·3ⁿ⁻¹).

The two-term relative tensor-algebra resolution computes derived Hom as the fiber of

    RHom_D(M,N) → RHom_D(K⊗ᴸ_D M,N).

It follows either from the standard split relative tensor resolution, induced from M and K⊗ᴸM, or from the corresponding projective bimodule resolution. Use the two ordinary-C Ext rows q=0,1. Fix Wₙ,Wₘ and write h=min(n,m), T for the rooted tree with vertex set μ_{3ʰ} and one edge λ³→λ for each λ≠1. Let ∂T be its outer leaves, those of exact order 3ʰ.

In row q=0 the right group has one coefficient per edge of T. For source r this uses the separable polynomial Φ, and for source i it uses the pullback along x↦x³; they supply exactly the edges whose parent occurs in both representations. The left group has one coefficient at every vertex with equal source and target color. The difference of the two structure maps is the incidence coboundary. When n=m this is the usual cochain complex of the tree. When n≠m the outer leaves have unequal colors and every interior vertex has equal colors, so it is the relative cochain complex C*(T,∂T). Consequently at equal heights the q=0 row has H⁰=k and no H¹. At unequal heights its only cohomology is H¹=k^{∂T}/k·1, naturally for permutations of the rooted tree.

In row q=1 each common nonroot edge has one coefficient on the right. For the children of the root this comes from the simple-root factor of C/(Φ); for the other children it comes from the finite étale pullback on the indicated nonzero eigenvalue. The left has one coefficient per nonroot vertex of equal color, with no tangent coefficient at the pinned root. At equal heights this row is acyclic: order vertices by their distance to the root. Each edge receives its child's tangent with coefficient 1 under the left action, and also a linear multiple of its parent's tangent, which occurs earlier; the root tangent is zero. Thus the square differential is triangular invertible. In logarithmic coordinates the parent coefficient is −1/3 at a nonroot parent. At unequal heights we will only need the action of Frobenius on this row.

## The mapping torus

The endomorphism φ of A sends each loop to its fifth power and fixes the arrows and vertices. Its extension to L on a homotopy for the live relation r=u³a−av is

    h ↦ Σ_{j=0}⁴ u^{3j} h v^{4−j}.

On a homotopy for the root relation Φ(u)a it is h↦Φ(u)⁴h, since Φ(u⁵)=Φ(u)⁵. These formulas give a strict dg endomorphism. Take for S the derived tensor algebra over L on the graph bimodule P={}_L L_φ. It is the positive mapping torus. It has a finite triangular semifree model. In detail, for a tensor dg path algebra L over its vertex category, multiply the diagonal resolution L⊗_vertices L ← L⊗_vertices (arrow span)⊗_vertices L, with the usual universal derivation on a generator. This is the exact graded tensor-algebra diagonal sequence; its cone is a finite semifree dg bimodule resolution after adding the internal differential on arrow differentials. Tensor its left side by the regular-left, φ-twisted-right graph bimodule. This preserves the quasi-isomorphism to the graph because the original diagonal resolution splits homotopically as a left L-module resolution; each resulting free two-sided vertex term is again free. Adjoin its generators as tensor generators over L. Concretely these are a closed t_e in degree 0 at each vertex and one generator h_g in degree |g|−1 for each generator g of L. Its differential has the terms t_target g−φ(g)t_source and the earlier h's coming from dg; the operations are triangular when ordered by L's generator filtration.

For an S-module with an invertible action t_M:M→φ*M, the relative tensor-algebra triangle gives

    RHom_S(M,N) → RHom_A(M,N) → RHom_A(M,φ*N).

Indeed RHom_A(P⊗ᴸ_A M,N)=RHom_A(M,φ*N), as P is regular on its left. Under t_N the last map is 1−λ, where λ is restriction along φ conjugated by t_M,t_N. On every Wₙ the fifth-power permutation of its roots gives such an invertible map and takes its edge structure maps to themselves. Send the higher homotopy arrows of S to zero. These formulas and modules descend to k.

The two relative rows above are functorial for restriction along φ. On the q=0 row λ is the permutation of vertices and edges by Frobenius or its inverse. On the q=1 row λ is zero: restriction sends a length-two infinitesimal eigenvalue extension with operator α+ε to (α+ε)⁵=α⁵ in characteristic five. This applies to the polynomial source and target modules at each edge. More explicitly for a live edge, the comparison from the pulled-back tensor to the restriction of the old pulled-back tensor identifies the matching eigenlines by the Frobenius permutation; the other operation is restriction of a C-module extension along x↦x⁵ and already kills Ext¹. For a root edge the same comparison uses the Frobenius automorphism of C/(Φ), and again the restriction at the nonroot target kills Ext¹.

At unequal heights the only nonzero q=0 row constituent is the reduced permutation space on roots of exact order 3ʰ. The element 5 is primitive modulo 3ʰ for every h≥1: its order modulo 9 is 6, and v₃(5²−1)=1 gives the usual inductive order 2·3ʰ⁻¹ by the binomial expansion. This permutation is one cycle of length 2·3ʰ⁻¹, which is prime to 5. Its action on the quotient by constants therefore has no eigenvalue 1. The q=1 row contributes no eigenvalue 1 either. The two-row filtration then shows 1−λ is invertible on all cohomology at unequal heights. At equal heights RHom_A(Wₙ,Wₙ)=k in degree 0 above, and λ acts as the identity. The mapping-torus triangle proves the asserted derived Hom calculation. Finite extension of scalars, or direct scalar extension in the finite cochain and orbit models, gives the same conclusions over k.

## The dilation and its matrix inverse

Over F₅ we can identify the underlying vector space of Wₙ with basis v_r indexed by r∈Z/3ⁿ. Let Xv_r=v_{r+1}. The position-basis vector f_λ=Σ_r λ^{−r}v_r is an X-eigenvector over the splitting field. After forgetting the three colors, the sum U of the four arrows and the identity at the root acts by Uv_r=v_{3r}. In fact it sends f_λ to Σ_{µ³=λ} f_µ for live λ, including the root's own eigenline when λ=1, and is zero at a leaf. Write e for the sum of the root and nonroot live projections. The finite matrix

    Θ:(eWₙ)³→Wₙ,      (m₀,m₁,m₂) ↦ Um₀+XUm₁+X²Um₂

is an isomorphism for every n. Here X is the sum of the two loops and the identity at the root. In the position basis define Y to be the transpose of U. Then YXʳU/3 is e if r=0 and zero when r=1,2. Also Σ_{r=0}² Xʳ(UY/3)X⁻ʳ=1. These formulas give Θ⁻¹ with row maps YX⁻ʳ/3. The inverse X⁻¹ can be adjoined or replaced on these modules by the corresponding universal localization. In particular P_j=UʲYʲ/3ʲ projects onto positions divisible by 3ʲ when n≥j, so has rank 3ⁿ⁻ʲ. These are fixed finite expressions at each j. The Frobenius monodromy t is the position permutation r↦5r or its inverse, with the convention giving tXt⁻¹=X⁵, and commutes with U,Y.

For n≥2 identify PWₙ with Wₙ₋₁ by v_{3r}↦v_r, where P=P₁. Under this identification X³|_P,U|_P,PY|_P are X,U,Y of the smaller word. The monodromy restricts to the smaller monodromy. The live projector in the smaller word is recovered as PYPUP/3, and the smaller root projector is 3P r P, where r denotes the old spectral root projection: indeed r has every entry 3⁻ⁿ and compression to divisible positions has every entry 3⁻ⁿ. Thus the remaining live and leaf projectors and all arrows also recover by fixed expressions. This is an inverse operation on the stated matrices. It does not yet furnish a bimodule that acts as that inverse, or identify its adjoint with a required forward shift.

The k-dimension classes at the three vertices are (1,3ⁿ⁻¹−1,2·3ⁿ⁻¹). Consecutive classes span a rational plane on which the forward shift has determinant 3. In the [finite-window proper realization](2026-12-05-041417-directed-dg-windows-for-semifree-localizations.md) this prevents a common integral inverse on these actual classes. A realization of both adjoints on a stabilized zero-class family remains an additional step.
