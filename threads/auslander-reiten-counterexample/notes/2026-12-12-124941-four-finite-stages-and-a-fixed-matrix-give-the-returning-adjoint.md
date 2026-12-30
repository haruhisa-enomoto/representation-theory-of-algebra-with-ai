# Four finite stages and a fixed matrix give the returning adjoint

Date: 2026-12-12T12:49:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [direct finite-field proof](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md) reduces the lift of a successor to two separate finite models. Here is an alternative for §2 of that proof. **After the separate models, only two pieces of input are needed**.

* A map between finite complexes, obtained by one left and one right approximation.
* A nullhomotopy on its cone, obtained by one more approximation on each side.

All subsequent operations are fixed. In particular there is no lift of a newly constructed cone map to find. The answer is polynomial in the supplied finite stage sizes. It still depends on how deep these four stages are.

The construction uses the degree-two arrow from the [three-cone correction](2026-12-08-172928-three-cones-and-a-two-vertex-auxiliary-construct-an-actual-compact-successor.md). We put the extra copy in degree one by shifting by **−1**. This makes the source and the target of the correction both sums of adjacent shifts, so one cone disappears. The further point is that **one** finite replacement of the right identity functor suffices for every occurrence of a section. We use it at most four times in a row. The argument uses only one variable at a time throughout.

## The finite input, without any localization hypothesis

Use left modules and derived functors over a field k. Let A,B be finite directed dg algebras. Use finite projective cell models for the A–B bimodules in the construction. Fix families of proper complexes Mᵢ over A and Nᵢ over B. Suppose we have

    f : A₀ → B₀,      C = cone(f),
    H_A(A₀,Mᵢ) ≃ Nᵢ,          B₀ ⊗_B Nᵢ ≃ Mᵢ.                        (1)

Here H with a subscript denotes derived Hom. Take the displayed isomorphisms in the module categories, retaining the other action. Let S be a finite B-bimodule with a chain map ε:S → B which is a split surjection of underlying graded bimodules. Require that tensoring ε with Nᵢ gives an isomorphism in the derived category. We assume that S and its kernel are homotopically projective on the right, as in the construction below. Take the following strict factorization on finite models, with ε_C = 1 ⊗ ε.

    C ⊗_B S  ──b──▶ P ──a──▶ C,       ab = ε_C,       H_A(P,Mᵢ) = 0.     (2)

No splitting of a in the finite category is required.

Let W be the path algebra on 0 → 1 with two arrows ℓ,z of degrees 0,2. Let Z have k at both vertices with ℓ = 1, z = 0. Write ⊠ for exterior product. We construct a finite (A ⊗ W)–(B ⊗ W) bimodule K whose tensor functor G and right adjoint F satisfy

    G(Nᵢ ⊠ Z) ≃ Mᵢ ⊠ Z,             F(Mᵢ ⊠ Z) ≃ Nᵢ ⊠ Z.               (3)

The genuine counit is invertible on Mᵢ ⊠ Z. Indeed any object in the essential image of G has split epimorphic counit by the triangle identity. By (3) its source and target here are isomorphic and have finite total cohomology. Thus the split epimorphism induces an isomorphism on cohomology. In particular we need no compatibility choice for the two isomorphisms in (3).

## Using a section up to four times

Put J = ker ε. Define S₀ = B, S₁ = S. For n > 1 let Sₙ be the subcomplex of S^⊗_B n on which the n maps applying ε to one factor have the same value. These are ordinary tensor powers of the given finite complexes. The common value belongs to Sₙ₋₁. The following formulas describe all the operations we need.

    Sₙ → Sᵣ ⊗_B Sₙ₋ᵣ,             Sₙ → Sₙ₋₁,
    Sₙ ≅ B ⊕ J ⊕ J^⊗2 ⊕ ⋯ ⊕ J^⊗n       as graded bimodules.             (4)

The first map cuts the list of factors. For the last formula choose the graded splitting. A word with j occurrences of J is indexed by their j positions. Equality of the faces says its coefficient is independent of the positions. In fact moving one occurrence past one adjacent empty position gives precisely one of the face equalities. Thus each single tensor in J^⊗j is placed once on every j-subset. No averaging is involved. The common face drops the last summand and its kernel is the dg bimodule J^⊗n. This also proves the cut formula and coassociativity directly. All these objects are homotopically projective on the right by the filtration and the right projectivity assumptions. The face maps become isomorphisms after tensor with Nᵢ because J ⊗_B Nᵢ is acyclic. In particular every Sₙ is another finite replacement of the identity on the given inputs.

Here is a rule for writing an actual matrix with these replacements. Temporarily use a formal arrow b₀:C → P with the relation a b₀ = 1. Give each occurrence of P or C in a diagram a nonnegative integer height. Require that an entry from height m to height n uses at most m−n copies of b₀ per word. Replace an object V at height m by V ⊗_B Sₘ. In a word, ordinary maps leave the height unchanged. For each b₀ lower it by one, cutting off the first S and using b. Dispose of unused height by the common face. Use the identity on all auxiliary factors, with the usual graded signs.

This rule preserves addition, composites and the relation a b₀ = 1, where an identity across different heights means the face map. Indeed a b consumes a factor by ε. It has the same effect as consuming any unused factor later by the equal-face condition. This proves compatibility with composition even when two expressions spend their unused height at different steps. Cuts, faces and the actual a,b are chain maps. Thus a triangular differential or a map of cones written by the rule satisfies its identities strictly. This is why there will be no higher homotopies to choose. After applying − ⊗_B Nᵢ, at the level of the individual terms the face identifications turn b into a section of a. Below we use triangles to compare the total complexes, so no assertion about computing a twisted complex from its entries in the derived category is needed.

## The fixed matrix

Put Pⱼ = W eⱼ and Qⱼ = eⱼ W. The following two maps on vertex pairs have degrees zero with the displayed shifts.

    X = P₁ ⊠ Q₀,                   Y = P₀ ⊠ Q₁,
    s : X → Y,                     s = ℓ ⊠ ℓ,
    t : X[−2] → Y,                 t = z ⊠ ℓ − ℓ ⊠ z.

Set H = cone(t), and D = cone(ℓ:P₁ → P₀) ⊠ Q₀. There is a map D → cone(s) using identity on X and 1 ⊠ ℓ on the target. Its tensor with Z on the right is an isomorphism. The three useful identities are

    H ⊗_W Z ≃ Z,          H_W(H,Z) ≃ Z,          H_W(D,Z) = 0.          (5)

The first tensor gives the cone of z:P₁[−2] → P₀, whose cokernel is Z with zero kernel. For the second identity dualize on the other side. More explicitly Dₖ H_W(H,Z) ≃ (Dₖ Z) ⊗_W H, the cone of −z:Q₀[−2] → Q₁, with cokernel Dₖ Z. Here Dₖ is k-duality. The last identity uses invertibility of ℓ on Z. Thus H suffices for both tests on the mark.

We now write the formal matrix, before applying the height rule. Let

    T = cone(1−b₀a : P → P).

The target and shifted source give a projection p:T → C ⊕ C[1] by a and a[1], and an inclusion i in the other direction by b₀ and b₀[1]. These are chain maps since a(1−b₀a) = (1−b₀a)b₀ = 0. Their composite pi is the identity. Form

    V_X = T[−2] ⊠ X,                   V_Y = T[−1] ⊠ Y.

Use the projection p and section i with the following orders, reversing the order on Y.

    V_X ⇄ C ⊠ (X[−2] ⊕ X[−1]),        V_Y ⇄ C ⊠ (Y ⊕ Y[−1]).

Denote these maps by p_X,i_X and p_Y,i_Y. Take the cone

    V = cone( V_X ──i_Y diag(t,s[−1]) p_X──▶ V_Y ).

Here identities on C are understood. Projection gives V → C ⊠ (H ⊕ cone(s)[−1]). The inclusions give a map in the reverse direction. They are maps of cones by pi = 1. Use the usual signed identification of the cone of a shifted map with the shifted cone. Include C ⊠ D[−1] by the map to the second summand followed by the map back to V. Define

    U = cone(C ⊠ D[−1] → V),           q : U → C ⊠ H                     (6)

using the first projection on V and zero on the added source. The composite to that first summand is strictly zero.

Apply the height rule as follows.

    pieces of (6)                                          height
    C ⊠ D[−1]                                                4
    shifted source P in V_X                                  3
    target P in V_X                                          2
    shifted source P in V_Y                                  1
    target P in V_Y                                          0
    C ⊠ H in the target of q                                 0

Heights refer to the named pieces before any outer cone shifts. To check the rule, the two internal arrows 1−b₀a cost one each. The t entry goes from height 2 to 1, the s entry from 3 to 0. Each uses b₀a once. The inclusion from height 4 uses b₀ once into heights 3 and 0. The projection q uses a only. For the comparison projection also put C ⊠ cone(s)[−1] at height zero. The actual inclusion is the indicated composite from height 4 into V, so it has the necessary height for b₀. This specifies every block using (2), (4) and the two arrows of W.

**Why it works.** Each P term, even with Sₙ on the right, gives zero on applying derived Hom on the left into Mᵢ by (2). To see this, use tensor–Hom adjunction in the B-variable. The other source term of U gives zero against Mᵢ ⊠ Z by the last equality in (5). Therefore H_(A ⊗ W)(U,Mᵢ ⊠ Z) = 0.

On tensoring on the right with Nᵢ, each projection of a T block to the indicated two C terms of height zero is an equivalence. Indeed the square of its differential with the zero differential between the C terms is strictly commutative by the rule. After the face identifications on its two terms, that differential is 1−b₀a with a b₀ = 1 in the derived category. Its kernel and cokernel on cohomology are carried isomorphically by a to the two C groups. The exact sequence of the cone proves the projection assertion. It follows by the triangle of V that its projection onto both summands is an equivalence on this input. The map from height 4 then projects to zero on H and to the common face followed by D[−1] → cone(s)[−1] on the other term. After additionally tensoring with Z that second component is an equivalence. Thus q becomes an isomorphism on Nᵢ ⊠ Z.

Finally take

    K = fib( U → C ⊠ H → A₀[1] ⊠ H ),

where the second map uses the connecting map for f. On tensoring with Nᵢ ⊠ Z this is the fiber of the original connecting map times H, hence gives B₀ ⊗_B Nᵢ times Z. Testing into Mᵢ ⊠ Z on the left kills U and gives H_A(A₀,Mᵢ) times Z. Equations (1) and (5) prove (3).

## Where the four finite stages enter

We recall how to obtain (1) and (2) from the two separate models in [the fieldwise proof](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md). Use the first localization on the left variable and the second on the right, denoting the extensions by L,R. Suppose A₁ and B₁ are finite models before localization with L A₁ the desired left side and R B₁ the desired right side, and a specified equivalence on applying LR. In the application Mᵢ and Nᵢ are the two restrictions of the same chart module. Thus applying Hom into Mᵢ sees only the L-image and tensor with Nᵢ sees only the R-image. The prescribed sides give (1) on these tests.

For a single variable with finite perfect tests Kⱼ, let the target tower iterate the cone of evaluation from Σ Kⱼ ⊗ₖ H(Kⱼ,Y) into Y. The colimit is the localization with restriction understood. The source tower on finite objects is the perfect dual of the target tower on the opposite side, using dual tests. Equivalently its first step is the fiber of

    Y → ⊕ⱼ Dₖ H(Y,Kⱼ) ⊗ₖ Kⱼ

in the variable in question. For right B-modules it acts by tensor with the bimodule

    fib( B → ⊕ⱼ Dₖ Kⱼ ⊗ₖ Kⱼ ),

using the right action on each Kⱼ as the map to its endomorphism complex. Indeed Dₖ H(Y,Kⱼ) ≃ Y ⊗_B Dₖ Kⱼ on finite projective models. The projection from this fiber is split on graded bimodules. The kernel is homotopically projective on the right and vanishes on tensor with the corresponding local left modules. The same statements hold for the composite projection at any finite stage since its filtration has only such added terms. All stages take finite projective cell models to finite projective cell models up to the usual total complexes. They act only in the displayed variable.

Write S_Lⁱ and T_Rʲ for source and target stages on opposite variables. For arbitrary finite global U,V we have

    colim_(i,j) Hom(S_Lⁱ U,T_Rʲ V) ≅ Hom(LR U,LR V).                    (7)

For fixed i this follows in the target variable from compactness and the target tower. In the source variable it is the same argument after perfect duality on an external projective, with the remaining factor as coefficients. More explicitly, on an exterior product of projectives the Hom complexes split, the two separate colimits compute the two localized Hom complexes and filtered colimits commute with tensor over the field. Finite cones give (7) in all degrees. The same proof interchanges L and R.

Apply (7) first to the overlap equivalence. Choose finite i,j and represent it by a map

    f : A₀ = S_Lⁱ A₁ → B₀ = T_Rʲ B₁.

Its cone C satisfies LR C = 0. Apply (7) with the roles interchanged to the identity of C. Its image in the colimit is zero. Therefore for some finite r,s the composite

    S_Rʳ C → C → T_Lˢ C

is nullhomotopic. Use for S the bimodule of the source stage r, for P the fiber of C → T_Lˢ C and for a the fiber projection. The nullhomotopy gives b with ab exactly the source projection by the formula for the fiber. Since LP = 0 this gives (2). These are all the stages. In particular this argument uses neither a category of compatible pairs nor a simultaneous lifting theorem.

For the orbit of the fieldwise proof, A = B, Mᵢ is the original marked object and Nᵢ is the next one. The separate models there are obtained by resolving the still finite side of each graph and lifting its cells in just the other variable. Their overlap equivalence is given by the two counits on the chart diagonal. The fixed matrix replaces the remainder of §2. The extra mark Z has the required self-maps because applying H_W(−,Z) to the cone of z:P₁[−2] → P₀ gives the fiber of the zero map k → k[2]. Equations (3) and the split epimorphism argument supply the return test. Section 1 of that proof gives the ordinary one-dimensional ARC witness.

## A size estimate

Use total dimensions of the displayed complexes, before removing acyclic summands. Suppose tensoring with the chosen S increases dimension by a factor at most d ≥ 1. One can always take d = dimₖ S, or use the vertex dimensions. For a source stage of length r the bound (1 + Σⱼ (dimₖ Kⱼ)²)ʳ also works by iterating the displayed fiber. Formula (4) gives the bound dⁿ for Sₙ, since its inclusion in the tensor power splits in graded bimodules. The dimensions of X,Y,D,H are respectively 1,9,4,10. Reading the height table gives

    dimₖ K ≤ 10 dimₖ A₀ + 4d⁴ dimₖ C + (d³ + d² + 9d + 9) dimₖ P.

This is a bound on the lift of the **returning** functor given the indicated finite inputs. It does not bound the four stage depths, the initial one-sided models or the final ordinary algebra numerically. In particular the small integral presentation requested by ARC-Q08 remains open.
