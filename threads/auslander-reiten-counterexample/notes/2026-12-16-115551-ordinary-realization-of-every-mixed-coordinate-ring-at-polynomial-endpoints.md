# Realizing the coordinate ring of a mixed extension by an ordinary algebra

Date: 2026-12-16T11:55:51+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [classification by projective schemes](2026-12-16-115321-polynomial-endpoints-force-small-projective-schemes-and-linear-resolutions.md) imposes strong conditions on mixed extensions. There is **no additional restriction from finite ordinary realization** at the level of these graded maps. This uses the same input of infinite grade as the [two-axis construction](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md). It generalizes its last step and gives no independent construction of the input.

## 1. Statement

Let p,q≥1 and write S=k[x₁,…,xₚ,y₁,…,y_q], with one unit of polynomial weight corresponding to two cohomological degrees.

* Over any field k, let C=S/I be any nonzero homogeneous quotient. There is a finite-dimensional ordinary algebra Γ and two finite right modules X,Y of infinite grade such that

      [X,X]=k[x₁,…,xₚ],     [Y,Y]=k[y₁,…,y_q],      [Y,X]=0,
      [X,Y]=C z,            |z|=1.                                      (1)

  Here brackets denote graded derived maps. The S-actions are exactly the two compositions.
* Over any nonzero commutative base k, take C as above satisfying the separation condition. This means that C₀=k and every positive weight is the direct sum via the two pure polynomial inclusions. Then (1) can be realized by finite projective k-algebras and k-projective modules, all finitely generated over k. The statement persists under arbitrary commutative base change. Over ℤ the underlying modules are finite free.
* The extension on z is exceptional precisely for separated C. In those cases adding the ordinary source with radical this extension gives an augmentation line of infinite grade with scalar derived endomorphisms. It is an injective simple on every field fibre. The line used to implement the mixed maps has p+q+2 vertices in the separated construction.

In particular every configuration allowed by the classification including the nonlinear quadric example occurs. This is a statement about the possible graded data on two points. It does not classify enhancements of that data.

## 2. The finite input from commutative algebra

Over a field use a minimal graded S-free resolution of C. It is finite, as is seen by computing Tor with the residue field using the Koszul resolution on the variables. Write each generator of weight w in homological degree i in cohomological degree

    e=2w−i.

With the usual differential to the preceding term the resulting object L is a finite cell dg S-module, since the entries have cohomological degree twice their polynomial weight. Its cohomology is C in doubled weights by taking internal weights separately. The initial generator 1 has degree zero, and the differential of every other cell uses only cells of **strictly lower** degree e, by minimality. All e≥0. Set d=max e.

In the separated case such a resolution is available over the arbitrary base k with finite projective k-modules of generators and remains a resolution after base change. Here are details to avoid flatness or finiteness issues on the base. Each Cₙ is free and the kernel of S→C is degreewise finite projective, commuting with base change. Fibrewise [the linear resolution theorem](2026-12-16-115321-polynomial-endpoints-force-small-projective-schemes-and-linear-resolutions.md#7-the-resolution-is-forced-in-every-characteristic) shows this kernel is generated in weight 2. Take its entire weight-2 part as the k-module of generators. Surjectivity from the induced S-module holds degreewise by checking finite cokernels at all residue fields. The new kernel is again degreewise finite projective and commutes with all base changes. Induct using weight i+1 at homological degree i≥1, since on every residue field each previous step was minimal. The process terminates after i=p+q−1 as all further kernels vanish on residue fields. Thus d=p+q+1. Throughout, cell modules induced from projective k-modules are allowed in L.

## 3. Periods acting on complexes

Retain the notation R,s,V,B,F,S₀,H,U of the [two-cycle construction](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#restriction-to-a-two-cycle), writing S₀ for the character there called S. In particular

    [s,R]=0,       [s,V]=k ι,       [S₀,B]=0,       F(S₀)=U,

and restriction F to H identifies [S₀,S₀] with [U,U]=k[u], |u|=2. Write J_s,J_V and L_s,L_V for the auxiliary triangular algebras and injective marks, with restriction ρ_s,ρ_V to R, from [the independence calculation](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#keeping-the-two-variables-independent). In this paragraph and below these integral formulas are extended to k. Their derived map computations persist since over ℤ the bar terms are finite free, the cohomology groups are free by the cited calculations and the complexes split onto them. This also gives the stated identifications after arbitrary base change.

For m=p+q use

    A₁=B^⊗p ⊗ J_s,             Z₁=S₀^⊠p ⊠ L_s,
    A₂=B^⊗q ⊗ J_V,             Z₂=S₀^⊠q ⊠ L_V,        K=H^⊗m ⊗ R.

Here ⊠ is external tensor product. Define the exact functors G₁,G₂ to right K-modules as in the independence calculation. G₁ uses F on the first p positions, fixed U on the last q and ρ_s on the last R-factor. G₂ uses U on the first p, F on the last q and ρ_V on the R-factor. Thus

    P=G₁Z₁=U^⊠m ⊠ s,          Q=G₂Z₂=U^⊠m ⊠ V,       [P,Q]=S d₀,

where d₀=1⊠ι. The pure x and y actions are the corresponding periods. At regular inputs G₁A₁,G₂A₂ the last R-factor is R. Both Zᵢ have infinite grade, with self-extensions their respective polynomial rings. All these computations follow by the same external tensor argument on projective resolutions as for a single variable.

Splice [the natural two-extension of H-modules](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#a-functorial-two-extension) indefinitely to the left. This gives a nonpositive resolution Π(N)→N with alternating terms P₀(N),P₁(N). On the unaugmented complex there is a degree-two chain map τ which is identity two places ahead wherever the target exists and zero otherwise. It represents the period at U. Apply this resolution to each H position of G₂A₂ and totalize, leaving the last R-factor unchanged. Call the resulting complex of (A₂,K)-bimodules Π. It is bounded above, has finite projective terms on the input side and resolves G₂A₂. Indeed the terms of the period construction are sums of idempotent summands on that side, and the resolutions split as complexes on forgetting the output action. Each of the m even shifts τ gives a closed endomorphism of Π. They commute strictly, so Π is a left dg S-module, compatibly with both bimodule actions.

## 4. A finite complex of exact functors

Form L⊗_S Π, using the cell complex of §2 on the right over S. It has no terms above d and has finite projective terms on the A₂ side. After forgetting the output action it splits in the derived category as the sum over its cells of G₂A₂ with the given projective multiplicities, placed in the degrees e. To see this, attach the cells in increasing e. Each new quotient is left-projective cohomology concentrated in degree e. Its connecting map to the preceding complex shifted by one vanishes, since that complex has no cohomology in degree e+1. The degree-zero cell is the initial copy Π.

Truncate below zero by taking the cokernel from degree −1 at zero. The truncated complex T has left A₂-projective terms. Indeed the nonnegative cohomology modules are projective there and the terms in degrees >0 are projective, so the two exact sequences of cycles and boundaries split successively downwards, including the last sequence at degree zero. The discarded exact tail is split on the input side by the same downward induction. All constructions preserve the separate last factor of G₂A₂, since the differential acts only on the first m positions. In particular every term at this input still has the final regular R as a tensor factor. These arguments apply over the general base of §1. The cokernel and the quasi-isomorphism to T commute with arbitrary base changes and with tensoring by any right A₂-module.

## 5. The mixed maps

Write T(Z₂)=Z₂⊗_{A₂}T. We claim that the map from Q to T(Z₂) induced by the initial cell gives

    [P,Q] → [P,T(Z₂)],                       S d₀ → C d₀,                 (2)

the quotient map with the two endpoint actions. To compute it, resolve P by Π(U)^⊠m ⊠ P_s where P_s is a projective resolution of s. Denote this complex by P′ and put Q′=Z₂⊗_{A₂}Π. The chain map d′:P′→Q′ is the identity on the periodic factors and P_s→s→V on the last factor. Polynomial multiples of d′, using the periodic shifts of Q′, give a quasi-isomorphism

    S → Hom_K(P′,Q′).

Indeed augmentation on Q′ and the computation in §3 identify every monomial with its corresponding basis class. The bounded above projective complex P′ takes quasi-isomorphisms to quasi-isomorphisms under Hom. Now map

    L → Hom_K(P′,L⊗_S Q′),           l ↦ (v ↦ l⊗d′(v)).

This is a chain map, and on successive cell quotients it is the preceding quasi-isomorphism with the prescribed shifts and projective multiplicities. Thus it is a quasi-isomorphism. The initial cell gives exactly (2). For the postcomposition action, the maps G₂A₂←Π→L⊗_S Π→T of bimodule complexes give a natural morphism of derived functors. It intertwines the action at Z₂ on Q with the action on T(Z₂). The precomposition action is automatic. Since (2) is onto, these are the required x and y actions on the quotient.

Use the ordinary directed line D on vertices 0,…,d with consecutive arrow products zero and simple ℓ at 0. Put A₀=K⊗D, F₁=G₁⊠ℓ and let F₂ send an input to its tensor product with T, read as a diagram on that line. Both are exact ordinary functors. The resolution of ℓ gives

    [F₁Z₁,F₂Z₂]=[P,T(Z₂)]

with the actions in (2), as in [the four-vertex version](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#imposing-the-mixed-relation-with-four-vertices). In degree zero the generator is an actual module map, since the target complex is nonnegative. On regular targets A₀,F₁A₁,F₂A₂ every component has the final regular R factor. Thus maps from F₁Z₁ to these three targets vanish in every degree by [s,R]=0.

## 6. Returning to ordinary extensions

Form the ordinary triangular algebra with diagonal A₁,A₂,A₀, entries F₁A₁,F₂A₂ in the first two rows of the last column, and zero remaining off-diagonal entries. Take X supported on Z₁ in the first row and Y induced from Z₂ in the second. Use induction from each block, denoted Iᵢ. The short resolution

    0 → I₀(F₁Z₁) → I₁Z₁ → X → 0

and the adjunctions give (1) and infinite grade of X and Y, exactly as in [the two-endpoint calculation](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#the-extension-and-the-injective-simple). Specifically the first term has infinite grade by the three regular-target calculations above, and the middle term and Y by the corresponding facts for Z₁,Z₂. Maps from the middle term to Y, and maps from Y to X, vanish. The connecting isomorphism shifts (2) up one degree. The actual map representing the mixed generator gives the required extension by pushout. The result is projective over k, since the extension has projective endpoints over k. Every operation in the separated case commutes with base change as above.

The fibre on the two endpoint actions now gives precisely the separation criterion, including over the indicated general base. Adding the source with radical the extension gives the last assertion by the ordinary two-term calculation with that source. On a nonzero base the resulting augmentation line cannot have finite projective dimension. It admits a degreewise finite projective resolution by the relative bar, and perfect biduality would contradict its infinite grade.

For p=q=1 with one quadratic relation, d=3 gives the original line of four vertices. For higher ranks the length here depends on the number of variables through the shifts of the forced linear resolution.
