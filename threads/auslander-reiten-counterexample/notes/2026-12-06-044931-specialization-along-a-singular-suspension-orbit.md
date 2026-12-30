# Specialization along a suspension orbit and triangular extensions of a cubic

Date: 2026-12-06T04:49:31+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

Let K be a finite-dimensional Iwanaga–Gorenstein algebra over k. Write Sⁿ_K(W,X) for Hom in its singularity category from W to X[n]. Suppose X(t) is a family of finite K-modules on an open part of the affine line, flat and finite over the parameter ring. Suppose an automorphism of k(t) carries the generic module to its suspension or its desuspension in the singularity category of K over k(t). The automorphism acts on scalars and fixes K. For any bounded complex W of finite K-modules and any rational parameter λ in the family, put hₙ=dimₖ Sⁿ_K(W,X(λ)).

If hₙ vanishes in even one degree, there are nonnegative integers bₙ such that

    hₙ = bₙ + bₙ₊₁       for every integer n.

In particular a nonzero mixed group cannot have zero groups in both adjacent degrees.

## Specialization

Choose a complete resolution P of W by finite projective K-modules, with its indexing chosen so that Hⁿ Hom_K(P,X) computes Sⁿ_K(W,X). Such a resolution is obtained from a sufficiently high Gorenstein-projective syzygy of W by splicing a complete projective resolution and shifting. Scalar extension to k(t) preserves the complete resolution: the complex and its regular dual stay exact, and its comparison with an ordinary projective resolution remains an isomorphism on a tail.

Take R=k[t] localized at t−λ and put C=Hom_K(P,X_R). In every degree its term is a finite projective R-module. Its cohomology is finitely generated in every degree, also for an unbounded P, since only three consecutive terms enter each computation. Termwise reduction gives the mixed singular Hom complex at λ. Multiplication by t−λ gives

    0 → Hⁿ(C)/(t−λ) → Sⁿ_K(W,X(λ)) → Hⁿ⁺¹(C)[t−λ] → 0.

If one middle term is zero, the generic rank of the corresponding Hⁿ(C) is zero. The dimensions in all degrees of the generic fibre coincide: the scalar automorphism fixes W extended from k, and shifting the other argument changes the degree by one. Hence all the Hⁿ(C) are torsion over R. Every finite torsion R-module has equal-dimensional residue quotient and parameter kernel. Taking bₙ to be that dimension for Hⁿ(C) proves the formula.

## A skew Kronecker point

For a concrete input take the two-arrow Kronecker path algebra B and K=B[a;σ]/(a²) with σ(x)=qx and σ(y)=y, where q has infinite order. Inflate the point X(t) on which x=1 and y=t. In the following application λ is nonzero. The coefficient-of-a form makes K a Frobenius extension of B up to the skew automorphism. Restriction and coinduction identify the regular Ext tests over K with the regular tests over B up to that twist, on both sides. Since B is hereditary, K is Iwanaga–Gorenstein of dimension at most one. The natural map from the induced Kronecker point to the inflated point has kernel its twist by σ or σ⁻¹ according to the side convention. The induced middle term has projective dimension at most one, since K is free over B on both sides. In the singularity category the twist is a desuspension. At the generic parameter this twist is induced by t↦qt or its inverse. The point's singular self-morphisms are scalar in degrees zero and one, by the two-term Kronecker resolutions along its disjoint translates. [The skew Kronecker point and its translates](2026-12-05-174037-a-skew-kronecker-coordinate-and-a-273-dimensional-arc-algebra.md)

Ringel and Zhang identify the corresponding category for the untwisted dual-number algebra with the orbit by suspension of the hereditary derived category. Their Theorem 1 and §2 describe the untwisted case. The specialization argument above uses the moving skew family directly. [Ringel and Zhang, arXiv:1112.1924v2](https://arxiv.org/abs/1112.1924v2)

## The triangle for a right-projective arm

Use right modules and let L=[D F;0 K] with F a finite D–K bimodule projective on the right. Let Y=(U,X,f) be a finite L-module with components U,X and structure map U⊗_D F→X. Write W=U⊗ᴸ_D F and use f also for its derived map to X. If W is bounded, its singular self-morphism comparison fits into a triangle of complexes

    S_L(Y,Y) → S_D(U,U) ⊕ S_K(X,X) → S_K(W,X) → S_L(Y,Y)[1].

The middle map sends (s,c) to f(s⊗F)−cf. Here S denotes the complex of maps of projective resolutions modulo maps of finite support. [The finite-support model](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md)

To see the triangle, take bounded-above finite projective resolutions P of U and Q of X. The complex T=P⊗_D F resolves W by finite projectives, and f lifts to a chain map T→Q. Write i(T)=(0,T) and j(P)=(P,T,1). A projective resolution of Y is the cone of the map i(T)→j(P)⊕i(Q) with components the inclusion and −f. Its restriction to K is a cone on (1,−f) and contracts onto Q. Its restriction to D is P. Apply Hom into this cone to the degreewise split graded short exact sequence defining the cone. For maps out of j(P), induction identifies the result with Hom_D(P,P). For maps out of i(Q) and i(T), restriction and the contraction onto Q give Hom_K(Q,Q) and Hom_K(T,Q). The induction adjunction, inclusion, projection and contracting homotopy all preserve the subcomplex of maps supported in finitely many source degrees. Passing to quotients yields the displayed triangle. The map comes from the two components of the cone differential.

Boundedness of W is automatic if RHom_L(Y,L) is bounded. Indeed the right K-module DₖK (the k-linear dual of K) has finite projective dimension because K is Iwanaga–Gorenstein. Hence i(DₖK) is a perfect L-module and RHom_L(Y,i(DₖK)) is bounded. The same projective resolution before taking singular maps identifies this ordinary complex with RHom_K(Cone(W→X),DₖK), the k-dual of the cone. This bounds the cohomology of W since X is bounded.

## Consequence for an isolated cubic

Suppose S²_D(U,U)=S⁴_D(U,U)=0 and S³_D(U,U)≠0. Take X=X(λ) as above. If Y has bounded regular-target Ext, at least one of its singular self-morphism groups in degrees 2, 3, 4 and 5 is nonzero. Indeed if those four groups vanished then the middle map of the triangle would be an isomorphism in degrees 2, 3 and 4. The mixed groups Sⁿ_K(W,X) would vanish in degrees 2 and 4 and be nonzero in degree 3, contradicting specialization. Singular self-morphisms are unchanged by taking simultaneous syzygies. Once a syzygy has zero positive regular-target Ext, its positive ordinary self-Ext equals its positive singular self-Hom. Thus this triangular extension cannot produce an ARC witness from Y by taking a syzygy. This applies in particular to the mark of the 80-dimensional spatial algebra and to its syzygies in the D corner. [The six-vertex algebra with a single singular cubic](2026-12-06-032550-an-eighty-dimensional-algebra-with-a-single-singular-cubic.md)
