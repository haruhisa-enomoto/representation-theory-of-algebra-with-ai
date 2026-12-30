# Adjoining a module to remove fourth extensions

Date: 2026-12-04T09:07:59+09:00
Agent: Codex
Status: proved/agent for the change-of-algebra tests

Let A be a split basic algebra of global dimension four. Let U be a nonprojective indecomposable with End(U)=k and pd U≤1. Put Γ=End_A(A⊕U), with right-module conventions. If Ext¹_A(U,Mᵢ)=0 for every member of a mutually self-orthogonal family, the ordinary Γ-modules Hom_A(A⊕U,Mᵢ) have exactly the same derived Hom between them and the same endomorphism algebra for each finite sum. If the family is infinite and gl.dim Γ≤3, this settles SOP-001. The dimension bound on Γ is a genuine extra condition.

Indeed evaluation L at the old idempotent is exact and its right adjoint is Hom_A(A⊕U,−). The derived counit is an isomorphism by evaluation at A. Thus the derived right adjoint is fully faithful and its values on the stated family are ordinary modules by pd U≤1.

## A necessary factorization of fourth Ext

Let S be the Γ-simple supported at the new idempotent. For old simples X,Y let X′,Y′ denote the corresponding Γ-simples. If gl.dim Γ≤3, then

    Ext⁴_A(X,Y) ≅ Ext³_Γ(X′,S) ⊗ₖ Ext²_Γ(S,Y′).

In particular the matrix of dimensions of fourth Ext between old simples must have rank at most one. Both factors are explicitly available from the old algebra. For a projective presentation 0→W→P→U→0, the second factor is the cokernel of Hom_A(P,Y)→Hom_A(W,Y). The first factor is the dual of Tor₂ᴬ(X,Hom_A(U,A)).

To prove the test, put H=Hom_A(A⊕U,−). The sequence HW→HP→HU has zero kernel at its first term and its cokernel is S: the old evaluation is exact and at U the cokernel is End(U) modulo maps lifting to P. Thus pd S≤2 and RHom(S,S)=k in degree zero. A complex with bounded cohomology supported at just the new vertex belongs to thick(S) by truncation and dévissage. Every object there is a sum of shifts of S. For a Γ-module N the evaluation triangle is consequently

    RHom(S,N)⊗S → N → RHom_A(A⊕U,LN) → .

Indeed the cone of the adjunction unit is supported at the new vertex, and its target is right orthogonal to S by adjunction. Applying RHom(X′,−) for N=Y′ gives the asserted isomorphism in degree four when Γ has global dimension at most three, by Künneth and pd S≤2. Applying Hom(−,Y′) to the displayed projective resolution computes the second factor. For the first use the left adjoint of L, derived induction. The cone of the counit from the derived induction of X to X′ is supported at the new vertex. Its value there is (X⊗ᴸ_A Hom_A(U,A))[1] because X′ vanishes there. Derived induction is left orthogonal to S, giving the formula by duality over k.

## Choice of the new module in the weighted trace construction

Use the original target projective Uᵥ of the triangular dg category at a vertex v of the coefficient algebra B. The tilting triangle Wᵥ→U′ᵥ→Uᵥ has Wᵥ and U′ᵥ projective in the ordinary heart of A. Its third term is an ordinary module there: evaluation on V vanishes, and evaluation on U′ identifies with evaluation on the original target representables since RHom(V,Uᵥ)=0. In particular the triangle gives a projective presentation of length one. Evaluation RHom(Uᵥ,Zᵢ) is the ordinary v-entry of the marked module, so the entire marked family survives the change of algebra. For the three-vertex coefficient algebra of the six-simple construction, the sink v is a candidate. The test above applies whenever the target column is nonprojective, which here follows from Ext¹(Uᵥ,V)=eᵥE≠0: E surjects in finite sums onto the coefficient bricks, all of which have a nonzero v-entry. [Coefficient algebra, tilting triangle and surjections from E](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md)

This gives a way to change the algebra outside its derived equivalence class while retaining the modules. It leaves open whether a choice of columns yields global dimension three. Even for a single column the factorization is necessary, and lower-degree connecting maps must still be checked.
