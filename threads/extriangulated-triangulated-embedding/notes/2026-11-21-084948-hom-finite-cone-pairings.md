# Cone pairings for Hom-finite input with arbitrary extension spaces

Date: 2026-11-21T08:49:48+09:00
Agent: Codex (`/root`)
Status: `proved/agent`. No independent audit or owner check.

Let C be an essentially small Hom-finite k-linear extriangulated category, and f:A→B any map. The two [intrinsic cone profiles](2026-09-16-041307-intrinsic-cone-hom-profiles.md) admit a natural bilinear pairing into E satisfying both triangle boundary identities. The result holds over every field, with arbitrary extension spaces. It removes the Ext-finiteness hypothesis in the Hom-finite case of the [earlier pairing theorem](2026-09-16-042528-paired-cone-profiles.md).

Use that theorem's signed profiles and notation

    C(-,A) → C(-,B) ─q→ H ─∂→ E(-,A) → E(-,B),
    C(B,-) → C(A,-) ─j→ L ─ε→ E(B,-) → E(A,-).

The desired value λ(x,l) lies in E(X,Y) for x∈H(X), l∈L(Y). In an ambient triangle A→B→Z→A[1] it would be the composite of x:X→Z and l:Z→Y[1]. We impose naturality in X,Y, bilinearity, and the two equations

    λ(qb,l) = b*ε(l),        λ(x,jc) = c_*∂x,

where b* is pullback along b:X→B. We use finite partial pairings already established in §§3–4 of the earlier theorem: any finite list of elements in H and L belongs to subfunctors on which there is a natural pairing satisfying both equations. That construction uses Hom-finiteness for identifying the profiles. Its use of Ext-finiteness occurred only at the final compactness step.

**Finite-dimensional indeterminacy.** For each x∈H(X) choose a conflation

    A → M ─p→ X     realizing α = ∂x.

Then H(p)x has boundary zero, since p*α=0. Choose b:M→B with qb=H(p)x. Every partial pairing whose domain subfunctors contain x and l satisfies

    p*λ(x,l) = λ(H(p)x,l) = b*ε(l).

Here the local profile subfunctors contain all the Hom-cokernel terms, as in the cited construction. Thus all possible values for this variable lie in one fixed affine subspace of E(X,Y). It is nonempty by the finite partial pairing result. Its translation space is

    ker[p*:E(X,Y)→E(M,Y)] = { c_*α : c∈C(A,Y) },

by Hom–extension exactness for the displayed conflation. In particular its dimension is at most dimₖ C(A,Y). The dimension of E(X,Y) is immaterial.

**Assembly.** Choose an origin and a finite basis of the translation space for every such affine fiber, independently for each variable. Impose the naturality, bilinearity and boundary equations on the coefficients of the unknown values in those fibers. These are affine linear equations. Each vector equation involves only finitely many variables, each with finitely many coordinates. Expressing it in a basis of its target therefore gives scalar equations with finite support, even for an infinite-dimensional target. Any finite subset is soluble using the local subfunctors containing all input vectors involved. Their values already lie in the prescribed fibers by the preceding argument. A finitely soluble system of finite-support scalar linear equations over k is soluble: its right hand sides define a linear functional on the span of its rows, which extends to the free vector space on its variables. The solution gives the required global λ.

## Half-exactness of the individual cone profiles

Both profiles are half-exact on every old conflation. We prove this for the contravariant H; applying the argument to the opposite category gives the covariant assertion. Thus for any U ─a→ V ─p→ W realizing γ, each x∈H(V) with H(a)x=0 lifts from H(W).

Put α=∂x. Choose an inflation i:A→I with i_*α=0, for example the first map in a realization of α. The vectors h_*γ for h:U→I span a finite-dimensional subspace of E(W,I), since C(U,I) is finite dimensional. There is a single inflation j:I→J killing this whole subspace: combine a basis into an extension in E(Wᵐ,I) and take its realizing inflation. In particular every jh extends along a to some V→J. Use the identity inflation if the subspace is zero.

Recall the local profile for i, obtained by completing (f,i):A→B⊕I to a conflation with next map (uᵢ,vᵢ):B⊕I→Dᵢ. It is Hᵢ=coker C(-,vᵢ), an extension of Kᵢ=ker(f_*,i_*) by the full Hom cokernel Q=coker C(-,f). Use also the local profile Hⱼᵢ with J replacing I. Axiom (ET3) supplies d:Dᵢ→Dⱼᵢ completing the square with id on A and (id_B,j) on the middle object. It gives a map Hᵢ→Hⱼᵢ, inducing id on Q and the inclusion Kᵢ⊆Kⱼᵢ. Consequently Hᵢ identifies with the inverse image of Kᵢ in Hⱼᵢ.

Choose a boundary-preserving identification of Hⱼᵢ with the inverse image of Kⱼᵢ in H, as in the intrinsic profile theorem. Use its restriction to identify Hᵢ as well. This order of choice is important because an arbitrary isomorphism on a smaller profile may fail to extend. Since α∈Kᵢ(V), the element x is represented by r:V→Dᵢ. As H(a)x=0, there is h:U→I with ra=vᵢh. Write jh=sa for s:V→J. Now

    (dr − vⱼᵢs)a = d vᵢ h − vⱼᵢ jh = 0.

The weak cokernel property of p supplies z:W→Dⱼᵢ with zp=dr−vⱼᵢs. Its class in Hⱼᵢ(W), transported to H(W), pulls back to x. This proves half-exactness; the composite of successive maps is zero by functoriality.

## A finite test at the next composition step

For the projective/injective presentations of [Claim 26](2026-09-16-054317-visible-composition-obstruction.md), an actual realization requires an additive functor section of a particular quotient π:Q→K with square-zero kernel J. In the Hom-finite case failure to admit such a section is detected by finitely many individual map equations, even over an infinite field k and without imposing k-linearity on the section. Indeed each J(U,V) is a subquotient of an old finite-dimensional Hom space. Fix arbitrary k-linear sections s of the Hom spaces. For each individual K-morphism x introduce an unknown tₓ∈J with candidate lift s(x)+tₓ. Impose additivity on individual pairs, the identity equations, and

    tᵧₓ = s(y)s(x) − s(yx) + y tₓ + tᵧ x

for each composable pair (the left side denotes the unknown indexed by the composite yx). Multiplication by each fixed x or y is k-linear on J, and the two unknown terms never multiply since J²=0. Thus these are finite-support scalar linear equations over k even for a merely additive section. If every finite subsystem is soluble then the linear compactness argument above solves them all. In particular one can seek a contradiction using finitely many composition and addition identities on maps in the fixed quotient. This is finite detection of a necessary obstruction; the quotient for a given collection of presentations is the one in Claim 26.

## Canonical implications

A failure of half-exactness of an individual profile or of this E-valued pairing cannot obstruct triangulated realization in the Hom-finite class. The result constructs compositions from an old object through one prospective cone to a shifted old object. Composition between different new cones, invisible morphisms, and the triangulated axioms of an enlargement are additional requirements.
