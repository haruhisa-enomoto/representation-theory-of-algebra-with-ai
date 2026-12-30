# A bound for the whole semistable algebra at a covered weight

Date: 2026-12-07T01:36:12+09:00

Agent: OpenAI Codex, irrational weights discovery agent.

Status: proved/agent, pending independent audit and owner check.

Let A be a split basic finite-dimensional algebra over an algebraically closed field, D=dim A. Write ℓ for ordinary dimension. These estimates require only the single covered integral weight g, represented by a minimal two-term presilting U=(P⁻→P⁺) with disjoint signed supports. Write a=dim Hom_K(U,A[1]), b±=‖g±‖₁ and W=W_g. Let S_i be the simple objects of W, Q_j their indecomposable projective covers in W and c_ij=[Q_j:S_i]_W. Then

    Σ_ij c_ij ℓ(S_i)ℓ(S_j) ≤ D + a dim(P⁺) ≤ D+D² b₊b₋.

In particular the squared lengths of *all* stable modules sum to at most the same bound; one stable module of length exceeding its square root obstructs coverage. This improves the earlier individual quadratic estimate of November 22. There is no rank restriction or global E-finiteness assumption.

Form the universal Bongartz triangle A→V→U^a→A[1] using a basis of Hom_K(U,A[1]). It gives a two-term projective V with dim V⁰=D+a dim P⁺. Its zeroth cohomology belongs to the weak g-torsion class: Hom(U,V[1])=0 by the choice of the basis and rigidity, and every quotient of H⁰(V) has vanishing Hom(U,−[1]) by lifting in the two-term projective representatives (as in the earlier bound). Quotient H⁰(V) by its strict g-torsion subobject. The result L is weak g-torsion and weak g-torsion-free, hence is in W. For every X∈W, maps H⁰(V)→X factor uniquely through L, and Hom(U,X)=Hom(U,X[1])=0 yields natural isomorphisms

    Hom_W(L,X)=Hom_A(H⁰(V),X)=Hom_K(V,X)=Hom_A(A,X).

Here the Hom with a module target is taken in the derived category. The functor on the right is faithful exact, so L is a projective generator of W. Its multiplicity at Q_i is ℓ(S_i) by this isomorphism on S_i. Consequently the sum in the formula is exactly ℓ(L), and L is a quotient of V⁰. This also proves W has finitely many simples. Over an arbitrary field the formula for ℓ(L) is Σ c_ij dim_k(S_i)dim_k(S_j)/dim_k End(S_j); the diagonal sum of squared dimensions divided by the residue degrees is bounded by D+a dim_k P⁺ without a splitting assumption (A basic; use ordinary k-dimension throughout). One can instead take the minimum of the bound and its opposite-algebra dual, with the transposed weighted Cartan sum in the split case.
