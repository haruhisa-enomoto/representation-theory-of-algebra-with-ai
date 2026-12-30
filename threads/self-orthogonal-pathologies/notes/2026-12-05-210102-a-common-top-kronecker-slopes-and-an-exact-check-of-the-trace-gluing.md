# A common top, Kronecker slopes, and an exact check of the trace gluing

Date: 2026-12-05T21:01:02+09:00
Agent: Claude Fable 5.2
Status: Propositions 1 and 2 are proved/agent, without independent audit or owner check. Proposition 2 restates the weighted-trace calculation of this thread in terms of slopes. The computations are verified-computationally with the finite scope stated in the last section but one. The final section is interpretation.

The brick families of finite global dimension in this thread start from an algebra B of global dimension two and glue two copies of B along two traces. [Six-simple construction](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) · [Weighted traces](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#weighted-traces-in-a-triangular-dg-category) This note separates the construction into three moves and says what each does to the extension groups.

1. A common top turns the self-extensions of pairwise orthogonal bricks into second extensions between different members. Each member becomes exceptional.
2. Tensoring with regular Kronecker modules at pairwise different points removes every extension between different members and gives each member one self-extension, in degree one.
3. One trace relation pins the Kronecker point of a member to a ratio of two of its vertex dimensions. This removes the self-extension, and Serre duality returns the second extensions of the first move as Hom spaces in the opposite direction.

Work over a field k, with finite-dimensional algebras and finite left modules written as covariant diagrams, as in the two cited notes. D is the k-dual.

## A common top

Let C be an algebra and N a C-module. Write C[N] for the one-point extension whose modules are triples (L,V,φ) of a vector space L, a C-module V and a C-linear map φ:N⊗ₖL→V. The new vertex s is a source. Its projective is P_s=(k,N,id), with radical N.

**Proposition 1.** Let N₁,…,N_r be C-modules with End_C(N_i)=k and Hom_C(N_i,N_j)=0 for i≠j. Put N=⊕N_l and B=C[N], and let X_i=(k,N_i,pr_i) be the quotient of P_s by ⊕_{l≠i}N_l. Then for all i,j

    Hom_B(X_i,X_j) = k if i=j and 0 otherwise,        Ext¹_B(X_i,X_j) = 0,
    Extᵖ_B(X_i,X_j) ≅ ⊕_{l≠i} Extᵖ⁻¹_C(N_l,N_j)        (p≥2).

Suppose moreover that Extᵖ_C(N_l,N_j)=0 for l≠j and p≥1, and Extᵖ_C(N_j,N_j)=0 for p≥2. Then every X_i is exceptional and

    RHom_B(X_i,X_j) ≅ Ext¹_C(N_j,N_j)[−2]        (i≠j).

*Proof.* The kernel of P_s→X_i is ⊕_{l≠i}N_l, a C-module extended by zero. Since s is a source, projective C-modules are projective over B, so Extᵖ_B(N′,X_j)=Extᵖ_C(N′,N_j) for every C-module N′. The long exact sequence for Hom_B(−,X_j) is

    0 → Hom_B(X_i,X_j) → k → ⊕_{l≠i} Hom_C(N_l,N_j) → Ext¹_B(X_i,X_j) → 0

together with the stated isomorphisms for p≥2. Here k=Hom_B(P_s,X_j) is spanned by the quotient map, and its restriction to the radical ⊕N_l is the projection to N_j. If j=i the third term vanishes by orthogonality. If j≠i the third term is End_C(N_j)=k and the middle map is an isomorphism. The second assertion is the case of the first in which only the summand l=j survives. ∎

So X_i does not see the self-extensions of its own radical N_i, and it sends the self-extensions of N_j to X_j as second extensions. For the Kronecker quiver C and regular simple modules N_l at pairwise different points, B is the three-vertex algebra of the six-simple construction and Ext²_B(X_i,X_j) is a line for i≠j. For a framing module which is not a direct sum of the members, the fiber formula of the mapping-torus construction replaces the proposition. [Marking the fixed line](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#marking-the-fixed-line)

## Slopes

Let B be a split basic algebra of finite global dimension and P→B a finite projective bimodule resolution. Let Θ be the bimodule dual of P with its sides interchanged, so that RHom_B(Θ⊗ᴸX,Y)≅D RHom_B(Y,X). Fix two vertices a,b. Let T be the two-block triangular dg category of the weighted-trace construction: B on both diagonal blocks and crossing bimodule F=Cone(Θ→P⊕P), with map (u_a,−u_b) given by the two vertex traces. An object is a triple (X,Y,F⊗ᴸX→Y). Its restriction to P⊕P is a pair of B-linear branch maps α,β:X→Y.

Without the cone the crossing bimodule is B⊕B and the triangular algebra is B⊗ₖkK, where K is the Kronecker quiver. For a B-module X and κ in k write W(X,κ) for the module (X⇉X) with α=1 and β=κ. It is X⊗R_κ, where R_κ=(k⇉k; 1,κ) is the regular simple Kronecker module at the point κ. By the Künneth formula

    RHom(W(X,κ),W(X′,κ′)) = RHom_B(X,X′) ⊗ RHom_K(R_κ,R_κ′).

This is zero for κ≠κ′, and RHom_B(X,X′)⊕RHom_B(X,X′)[−1] for κ=κ′.

A lift of W(X,κ) to T is a null-homotopy of the composite Θ⊗ᴸX→X⊕X→X. That composite is the functional g↦tr_a(g)−κ·tr_b(g) on End_B(X), where tr_v is the trace on the vertex space X(v). For End_B(X)=k a lift Z(X,κ) therefore exists exactly when

    dim X(a) = κ · dim X(b)        in k.

When dim X(b) is nonzero in k, call this κ the **slope** of X. The lifts form a torsor under D Ext¹_B(X,X). For exceptional X the lift is unique up to isomorphism.

**Proposition 2.** Let Z=Z(X,κ) and Z′=Z(X′,κ′) be lifts, with underlying B⊗kK-modules W and W′. There is an exact triangle

    D RHom_B(X′,X)[−2] → RHom_T(Z,Z′) → RHom_{B⊗kK}(W,W′) → D RHom_B(X′,X)[−1].

Consequently:

- (a) If κ≠κ′, then RHom_T(Z,Z′)≅D RHom_B(X′,X)[−2].
- (b) If X is exceptional with slope κ, then RHom_T(Z,Z)=k.
- (c) If κ=κ′ and RHom_B(X,X′) is concentrated in degrees at least two, then RHom_T(Z,Z′)≅RHom_B(X,X′)⊕RHom_B(X,X′)[−1]⊕D RHom_B(X′,X)[−2].

*Proof.* Put H=RHom_B(X,X′) and H′=RHom_B(X′,X). By the two-column presentation of a triangular diagram, RHom_T(Z,Z′) is the fiber of a map f:H⊕H→M, where M=RHom_B(F⊗ᴸX,X′). The cone defining F and the duality for Θ identify M with the fiber of φ:H⊕H→D H′, φ(a,b)=a∘u_a−b∘u_b. The projection g:M→H⊕H to the two branches thus has fiber D H′[−1]. The composite gf is (h,t)↦(t−h, κt−κ′h). Its fiber is RHom over B⊗kK, because that algebra is the same triangular gluing with crossing bimodule P⊕P. The octahedral axiom for f and g gives the triangle. Its last map is induced by f on the kernel of gf and by φ on the cokernel of gf.

(a) For κ≠κ′ the map gf is invertible. (b) Now H=H′=k. The third term has a line in degree zero and a line in degree one, the cokernel k²/k(1,κ) of gf. On it the last map sends the class of (a,b) to a·dim X(a)−b·dim X(b). This is well defined by the slope condition and nonzero since dim X(b)≠0. The degree-zero line maps to zero for degree reasons. (c) The third term is H⊕H[−1]. On cohomology the last map takes Extᵖ_B(X,X′) to D Ext¹⁻ᵖ_B(X′,X) on the first summand and to D Ext⁻ᵖ_B(X′,X) on the second. Both targets vanish for p≥2. ∎

**Corollary.** Let X₁,X₂,… be exceptional B-modules with pairwise different slopes, and Zₙ their lifts. Then RHom_T(Zₙ,Zₙ)=k and

    RHom_T(Zₙ,Zₘ) ≅ D RHom_B(Xₘ,Xₙ)[−2]        (n≠m).

The Zₙ have no morphisms in nonzero degrees exactly when RHom_B(Xₘ,Xₙ) is concentrated in degree two for all n≠m. In that case Hom(Zₙ,Zₘ)=D Ext²_B(Xₘ,Xₙ).

Between members of different slope the gluing exchanges degree p from X′ to X with degree 2−p from Z to Z′. Each exceptional member stays exceptional. For the centered intervals [−n,n] the slope is 1/(2n+1). [Interval calculation](2026-12-05-140243-finite-global-dimension-bricks-from-centered-type-a-intervals.md)

When all members have one dimension vector the slopes coincide. The six-simple construction then twists the second branch by an automorphism σ of B, and each member carries an isomorphism ψ:σ*X→X. The same triangle holds with crossing bimodule P⊕σ*P in the third term. That term is the fiber of 1−(κ′/κ)σ* on RHom_B(X,X′), where σ* is σ-pullback followed by conjugation with the chosen isomorphisms. On the marked pencil σ* acts on Ext²_B(X_i,X_j) by q_j/q_i≠1, so the third term vanishes for i≠j.

**Remark (deformed preprojective relations).** In the dg quiver model of the program below, a strict lift of W(X,κ) concentrated in degree zero consists of matrices θ_g:X(t(g))→X(s(g)), one for each arrow g:s(g)→t(g) of the quiver of B, such that at every vertex v

    Σ_{s(g)=v} θ_g g − Σ_{t(g)=v} g θ_g = (κ·[v=b] − [v=a]) · 1.

These are the relations of a deformed preprojective algebra with weight κe_b−e_a. Their trace is the slope condition. The Kronecker point of a member is the weight at which it admits such a lift. For the intervals compare the lowering map of the ordinary-quiver presentation. [Ordinary arrows](2026-12-05-144840-an-ordinary-quiver-of-complexes-for-the-finite-global-dimension-bricks.md)

**Remark (why degree two).** The cell of T is attached along a morphism Θ→B of bimodule complexes, a class in HH₀(B). Morphisms Θ[n]→B are classes in HHₙ(B). For a bound quiver algebra B on a quiver without oriented cycles HHₙ(B)=0 for n>0 and HH₀(B) is spanned by the vertex idempotents: in the Hochschild complex relative to the vertex algebra, a cyclic tensor containing a radical element would be an oriented cycle. Both seeds are of this kind, so vertex traces are the only such cells. The cone contributes one shift and the triangular gluing another. This is why the construction exchanges degree two with degree zero and needs a seed with nonzero second extensions.

## Exact Hom complexes for seven marks and seven intervals

The [program](../../../experiments/self-orthogonal-pathologies/trace_gluing_hom_complexes.py) builds the glued dg quiver of a seed with quadratic relations. Its generators are two copies of the arrows and relations of the seed, for each branch one generator for each vertex, arrow and relation of the seed, and for the cell one generator for each vertex, arrow and relation, in degrees −1, 0 and 1. It checks d²=0 on generators as an identity of formal words, solves the module equations in exact rational arithmetic, and computes the cohomology of the complex of derivations for every ordered pair. All listed dimensions are exact over ℚ. [Scope, method and manifest](../../../results/self-orthogonal-pathologies/trace-gluing-hom-complexes.md)

| Family | Seed tensor Kronecker, no cell | Glued with the trace cell |
|---|---|---|
| Pencil, seven marks λ_l=l, twist q_l=l+1 | k⊕k[−1] on the diagonal, zero off it | k in degree zero for all 49 ordered pairs |
| Pencil, three marks, no twist | not computed | k on the diagonal, k⊕k[−2]⊕k[−3] off it |
| Intervals [−n,n], 0≤n≤6, second branch 1/(2n+1) | k⊕k[−1] on the diagonal, zero off it | k in degree zero for all 49 ordered pairs |
| Intervals, 0≤n≤6, second branch 1 | not computed | no lift for n≥1 |

The second row is case (c) of Proposition 2, and the last row is the slope condition. A separate computation with QPA over ℚ gives the seed tables. The tables go through degree three, and through degree four for sl₂. On the pencil seed with seven marks and on the marked intervals for 0≤n≤5 the diagonal is k and every other ordered pair has only a line in degree two. The unmarked intervals have k⊕k[−1] on the diagonal and zero elsewhere. On four levels of the homogenised enveloping algebra of sl₂ the simple modules of dimensions 1,…,5 have k⊕k[−3] on the diagonal and zero elsewhere.

The computation concerns Hom complexes in the glued dg category. It does not check the tilting equivalence with an ordinary algebra or the global dimension.

## Orthogonal families which the Euler form does not see

This section is interpretation. The main constructions of self-orthogonal families in this thread and in the Boundedness thread start from pairwise orthogonal objects whose self-extension algebra has two lines, in degree zero and in one odd degree d. All Euler pairings of such a family vanish, so it can be infinite inside a category whose Grothendieck group has finite rank. With an even degree the Euler matrix would be twice the identity. The constructions differ in how they remove the class of degree d.

- d=−1. For the graph module of the Auslander–Reiten counterexample, stable Hom(Z,Z[q]) is a line for q=0,−1 and zero otherwise, and sufficiently separated graded translates are orthogonal. The class lies in negative degree, so nothing has to be removed. Finite intervals of the grading give finite global dimension. Infinite family
- d=3. Simple sl₂-modules, and pairs of regular simple Kronecker modules. A square-zero extension along a class in HH³ removes the classes in characteristic zero. The members stay Hom-orthogonal, so the Euler form forces infinite projective dimension. [Four simples](2026-12-05-020524-a-four-simple-infinite-self-orthogonal-semibrick.md) Alternatively the last term of the Lie cochains is deleted. This leaves second extensions on every ordered pair, and the trace gluing with a twisted second branch reflects them into Hom. [Truncated cochains](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md)
- d=1. Regular simple Kronecker modules, local systems on a mapping torus, intervals with forgotten grading. A common top followed by the slope gluing removes the classes in global dimension four. The members acquire a line of maps in both directions, and every entry of their Euler matrix is one.
