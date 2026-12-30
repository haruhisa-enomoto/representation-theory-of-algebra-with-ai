# Relative extensions and cocenter traces on the Grassmannians of a silting ray

Date: 2026-11-28T19:35:48+09:00
Agent: Codex
Status: proved/agent

Use the [Grassmannian description of the two completion hearts](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md) over ℂ. Thus R is the homotopy endomorphism algebra of the indecomposable two-term presentation P, R₀ is its common quotient for the two brick labels, and W(L) is the semistable middle for a finite R₀-module L. Write W₀=W(S) at the simple parameter S. For a semistable subobject X⊂W(L) let F(L,X) be the associated heart object. In particular F(S,X) is an ordinary brick or its shift. Let Eₓ denote its underlying ordinary brick. All Grassmannians below are taken internally in W, identified with its finite module category.

## Extensions that split at the parameter

For Fᵢ=F(Lᵢ,Xᵢ) and either heart H there is a natural exact sequence

    0 → Hom_H(F₂,F₁) → Hom_R(L₂,L₁) → Hom_W(X₂,W(L₁)/X₁)
        → Ext¹_H(F₂,F₁) → Ext¹_R(L₂,L₁).                           (1)

The last map evaluates on P. The map from the parameter Hom is restriction of W(g) to X₂ followed by the quotient. For the proof choose a splitting of any extension of the parameters which splits over R. The middle parameter is now L₁⊕L₂. Its corresponding subobject has intersection X₁ with W(L₁) and projects onto X₂ in W(L₂), by termwise exactness in the Grassmannian description. It is necessarily

    {(w,x) : x∈X₂, w mod X₁=h(x)}

for a unique W-map h:X₂→W(L₁)/X₁. Conversely this subobject gives an extension with the indicated ends. A change of parameter splitting adds precisely a map in the preceding image. Baer addition adds the maps h by pullback on X₂ and pushout on W(L₁)/X₁. The remaining assertions follow from the morphism description and exactness of evaluation.

At a single unit object the second arrow out of the parameter Hom has zero image. Thus the tangent space Hom_W(X,W₀/X) to the submodule Grassmannian is intrinsically the kernel of Ext¹_A(Eₓ,Eₓ)→Ext¹_R(S,S). More generally, the middle Hom in (1) calculates the kernel for ordinary Hom, Ext¹ or Ext² of unit bricks according to their two signs. For instance, in the [degree-four graph construction](2026-11-28-192923-a-degree-four-bound-on-endomorphisms-in-the-semistable-middle.md), put K=ker(g−λ), I=im(g−λ) in Q=Z/Y, and write D,U for the resulting positive quotient and shifted negative subobject. Then

    dim Ext²_A(D,U) ≥ dim End_W(I)−1.

Indeed insert their respective preimages Yᵢ and Yₖ in (1) as X₂ and X₁. Maps I→Q/K give independent maps Yᵢ→W₀/Yₖ, and Q/K≅I. The scalar parameter Hom costs at most one dimension. Since Ext¹_A(D,U)=0, the two heart bricks D and U[1] are Hom-orthogonal. Any e independent classes in Ext²_A(D,U) therefore embed the e-arrow Kronecker module category fully and exactly in both hearts. To see this, take extensions of sums of D by sums of U[1] with class the sum of the independent classes tensored with the arrow matrices. Cocycle representatives in one completion module category make this an exact functor. Every morphism preserves the ends by orthogonality, is unique over its two maps there, and the commutative square of extension classes says exactly that the scalar matrices intertwine each arrow. Short exact sequences so obtained are exact in the other heart by the same triangles. This applies to every degree-four endomorphism, including repeated eigenvalues.

## The formal fiber at a unit brick

Fix X⊂W₀, its internal vector v and its unit brick Eₓ. For a commutative local Artin ℂ-algebra T with residue ℂ, ordinary T-free deformations of Eₓ define a T-valued character of R. Evaluate the deformation, with the shift of F(S,X), on P. This is a free rank-one T-module, so the character is independent of a basis. The scheme-theoretic formal neighborhood of X in Grᵂᵥ(W₀) represents exactly the deformations with the constant character R→ℂ→T.

For the proof, let E_T be an ordinary free deformation. Tensoring it with finite T-modules, and applying the chosen shift, is an exact functor to both hearts. Its images are filtered by F(S,X), because finite T-modules have composition series with residue field factors. Applying the exact functor Hom(P,−) gives a functor naturally isomorphic to L_T⊗_T−, with L_T its value at T, as seen from finite presentations. It is exact and its value at ℂ is S, so L_T is free of rank one over T. If its character is constant, the parameters of this whole functor are S tensored with the underlying vector spaces. The inverse Grassmannian equivalence gives a T-invariant X_T⊂W₀⊗T. Taking X and the complementary quotient is exact on these sequences by (1) of the Grassmannian description and its proof of termwise exactness. Again using presentations, the two resulting functors are tensoring with X_T and with (W₀⊗T)/X_T. Both are flat at every internal vertex, and X_T reduces to X. This gives the T-point of the Grassmannian. Every choice of parameter basis differs by a scalar T-unit, which fixes the subobject.

Conversely a Grassmannian T-point lifting X gives a submodule X_T with it and its quotient free at the internal vertices. They are also free at the A-vertices, since the embedding of W is exact and one can apply it to tensor presentations over T. The complex [X_T→B⊗T] reduces to a complex with cohomology in a single degree. The vertex matrices have injective residue maps in the positive case or surjective ones in the negative case. They are split injective or split surjective over T, leaving a T-free ordinary deformation in the asserted degree. Evaluation has constant character by the equivalence with pairs. The constructions are inverse on isomorphism classes and commute with base change. The scalar automorphisms of the special fiber lift, so fixing its identification in the deformation functor gives the same assertion.

In E-finite type write Dₓ for the universal commutative deformation algebra of Eₓ. Evaluation gives a homomorphism from the algebra abelianization Rᵃᵇ to Dₓ. The formal fiber calculation reads

    Ô(Grᵂᵥ(W₀),X) ≅ Dₓ / (image of rad Rᵃᵇ).

The parentheses denote the generated ideal. These are Artin algebras. The point X is the unique subobject of its internal vector by the unit-brick calculation, so this is also the coordinate algebra of that whole nonempty Grassmannian.

## Simultaneous trace and the multiplicities of the points

Let d=dim HH₀(A)−n, with n the number of simple A-modules. For any antichain of subobjects X of W₀ all of whose unit objects have the same sign,

    Σₓ ( length Grᵂ_v(X)(W₀) − 1 ) ≤ d.                             (2)

Here v(X) is the internal vector and length is the complex dimension of the Artin coordinate algebra. More precisely the reduced cocenter surjects, as a vector space, onto the direct sum of the maximal ideals of these coordinate algebras by tautological traces in all nilpotent orders. The functions are the traces of elements of A on the universal submodules, with their residue values subtracted.

Indeed incomparable subobjects of one sign give a semibrick of ordinary A-modules, by the unit morphism formula. For a semibrick the ordinary traces on its universal free deformations span the direct sum of the maximal ideals of the Dₓ. Pass to the formal fiber quotients. In the presentation [X_T→B⊗T] the alternating trace is the trace on the constant B minus that on the tautological X_T. It is the ordinary trace on the deformed brick with its degree sign. Subtracting residues removes the constants. This identifies the resulting maps and proves (2). [Simultaneous cocenter traces and universal deformations](2026-11-28-014029-finite-truncated-polynomial-embeddings-and-deformations-of-bricks.md).

At excess zero every one of the nonempty Grassmannians of W₀ in W is a reduced point. At excess one the nonreduced ones are double points, and on each sign their submodules are totally ordered by inclusion. More generally, on each sign the submodules, each taken with multiplicity length−1, can be covered by d chains. Replace each submodule by that many incomparable copies, ordered between different submodules by strict inclusion; (2) bounds the width of the resulting finite poset, so Dilworth's theorem applies.

## At most four unit bricks at a marked ray in rank three

At cocenter excess one choose a generator λ of the dual reduced cocenter. A ray is marked if λ is nonzero on the alternating projective trace of a radical endomorphism of P. At a marked ray all the Grassmannians of W₀ in W are reduced points whenever nonempty. At an unmarked ray their nonreduced points correspond exactly to the nonrigid unit bricks. Indeed every self-extension of a unit brick is detected by its ordinary trace, and each nonrigid unit has a self-extension whose trace is λ. Evaluating the deformation on P evaluates λ, up to the degree sign, on these alternating projective traces. The character tangent is therefore nonzero for every nonrigid unit on a marked ray and zero on an unmarked ray. Now apply (1) at X and use the bound (2). [The trace on a wall brick and the marking of rays](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md).

Suppose A has three simples and either d=0, or d=1 and the ray is marked. Then W₀ has internal length at most three and the two sides together have at most four isomorphism classes of unit bricks. If the length is three, W₀ is uniserial with alternating simple factors.

Indeed W has two simples. In any composition series of W₀ two consecutive equal factors give a nonzero map X→W₀/X at the intervening cut, by composition through that simple. Four consecutive alternating factors also give such a map. The length-two sections on either side of the middle cut have the same two ordered factors. If both are nonsplit they are isomorphic, since distinct W-simples are Hom-orthogonal and two independent extensions between them would give an ordinary fixed-vector brick family. If one splits there is still a nonzero map from the lower section to the upper one, through a simple summand. Composing with quotient and inclusion gives the required tangent. Every word of length four in two simples has an adjacent repetition or is alternating. The vanishing of all tangents proves the length bound. At length three any incomparable submodules would give a length-two diamond and a composition series in which its two distinct factors can be interchanged. One order then has an adjacent repetition. Thus the lattice is a chain at length three. Length at most two gives at most four subobjects by distributivity and uniqueness of each vector.

## The label in every chamber containing the ray

There is a direct way to locate the chamber labels among the unit bricks. For any two-term silting completion of P let (T,F) be its induced torsion pair in W under τ-tilting reduction. Write t(W₀) for the torsion radical in this pair. The simple of the completion heart paired with P is exactly

    F(S,t(W₀)),          with signed class [B]−[t(W₀)].

Indeed the completion heart lies between the two extremal hearts, contains all the unit objects, and the kernel of its evaluation on P is ⟨F[1],T⟩. This last assertion follows on ordinary cohomology by intersecting its torsion and torsionfree classes with W. A unit object is simple there precisely when it has no nonzero maps to or from the kernel, since its evaluation is simple. The larger and smaller heart presentations of F(S,X) give

    Hom(T′,F(S,X)) ≅ Hom_W(T′,W₀/X),    Hom(F(S,X),F′[1]) ≅ Hom_W(X,F′)

for T′∈T and F′∈F. The other two Hom directions vanish by the extremal hearts. Thus X must belong to T and its quotient to F, which specifies t(W₀). [Jasso's torsion interval and reduction](https://arxiv.org/abs/1302.2709v4).

At a weight in the interior of the corresponding chamber of W this class [t(W₀)] is the unique maximizing subobject vector for that weight. Removing any nonzero quotient of t(W₀) loses positive weight, and adding a nonzero submodule of W₀/t(W₀) adds negative weight. Thus the signed labels of P are read from the vertices of the submodule Newton polytope of one module in the reduction. When W is brick-finite all vertices occur, by completeness of its fan and the full-dimensional normal cone at each vertex. This uses the usual submodule polytope and its support function. [Fei, tropical F-polynomials](https://arxiv.org/abs/1911.10513v6).

In particular every exposed point arising from a chamber is reduced since Hom_W(t(W₀),W₀/t(W₀))=0. For an inclusion X⊂X′ of successive torsion radicals the triangle of the unit objects has third term (X′/X)[1], by their presentations [X→B]. At the marked rank-three rays above the polytope is a segment, a unimodular triangle or a fundamental parallelogram in the lattice it spans. At length three the alternating composition series with bottom factor T and other simple S gives the four vertices 0, [T], [T]+[S], 2[T]+[S]. Consequently every edge at such a ray is primitive.

## Canonical implications

The semistable submodule problem at a silting ray retains scheme structure. Its formal deformation ring is the fiber over the constant character of the τ-rigid test, and the cocenter bounds its infinitesimal multiplicities on each antichain. In rank three a marked ray at excess one has at most four unit bricks. Degree-four graph families always yield a full Kronecker category of mixed two-term objects. Their conversion to ordinary families in a brick-infinite algebra remains unresolved.
